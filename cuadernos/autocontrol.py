"""Comprobaciones locales y opcionales para los cuadernos de práctica.

La referencia es la misma que usa INICIO.html. No ejecuta JavaScript,
no modifica los datos y no registra el progreso en el navegador.
"""

import json
import unicodedata
from decimal import Decimal, InvalidOperation
from functools import lru_cache
from pathlib import Path


@lru_cache(maxsize=1)
def _controles():
    ruta = Path(__file__).resolve().parents[1] / "INICIO.html"
    texto = ruta.read_text(encoding="utf-8")
    contenido, _ = json.JSONDecoder().raw_decode(texto.split("const D=", 1)[1].lstrip())
    return {
        ficha["id"]: (ficha["test"], ficha.get("csvCheck"))
        for ficha in contenido["cards"]
        if ficha.get("cuaderno")
    }


def _normalizar(texto):
    cadena = unicodedata.normalize("NFD", str(texto).strip().casefold())
    return "".join(letra for letra in cadena if not unicodedata.combining(letra))


def _numero(valor):
    try:
        n = Decimal(str(valor).strip().replace(",", "."))
        if n.is_finite():
            return n
    except (InvalidOperation, ValueError):
        pass
    return None


def _comparar_tabla(tabla, modelo):
    """Devuelve el primer problema. Solo se recoge un resumen pequeño de Spark."""
    if not modelo:
        return "Para esta práctica solo hay comprobación numérica."
    columnas = modelo["headers"]
    if not hasattr(tabla, "columns"):
        return "Usa un DataFrame de pandas o PySpark."
    if list(map(_normalizar, tabla.columns)) != list(map(_normalizar, columnas)):
        return (
            "Revisa los nombres y el orden de las columnas. Usa "
            + ", ".join(columnas)
            + "."
        )
    esperado = {_normalizar(fila[0]): fila[1:] for fila in modelo["rows"]}
    limite = len(esperado) + 1
    if hasattr(tabla, "itertuples"):
        filas = tabla.head(limite).itertuples(index=False, name=None)
    elif hasattr(tabla, "limit") and hasattr(tabla, "collect"):
        filas = tabla.limit(limite).collect()
    else:
        return "Usa un DataFrame de pandas o PySpark."
    claves_enteras = isinstance(modelo["rows"][0][0], int)
    vistas = set()
    for fila in filas:
        clave = _normalizar(fila[0])
        if claves_enteras:
            n = _numero(fila[0])
            if n is None or n != n.to_integral_value():
                return f"Revisa la clave {fila[0]!s}. Debe ser entera."
            clave = str(int(n))
        if clave in vistas:
            return f"Se repite la clave {fila[0]!s}. Revisa la agrupación."
        if clave not in esperado:
            return f"La clave {fila[0]!s} queda fuera del resumen pedido."
        vistas.add(clave)
        for columna, dato, referencia in zip(columnas[1:], fila[1:], esperado[clave]):
            if _numero(dato) != referencia:
                return f"Revisa {columna} para la clave {fila[0]!s} y comprueba las unidades."
    if vistas != esperado.keys():
        return "Faltan claves. Revisa los filtros, los cruces y los grupos sin observaciones."
    return None


def comprobar(actividad, respuesta=None, resultado=None):
    """Evalúa la cifra y la tabla por separado. None deja la parte pendiente."""
    prueba, modelo = _controles()[actividad]
    cifra_ok = tabla_ok = None
    if respuesta is None:
        print("Cifra pendiente. Sustituye None por tu cálculo cuando lo tengas.")
    else:
        n = _numero(respuesta)
        referencia, margen = map(_numero, prueba[1:3])
        cifra_ok = n is not None and abs(n - referencia) <= margen
        if n is None:
            print(
                "Escribe una cifra sin símbolo de moneda, porcentaje ni separador de miles."
            )
        elif cifra_ok:
            print("✓ La cifra coincide con el control.")
        else:
            print("Revisa la cifra, las unidades y la población que elegiste.")
    if resultado is not None:
        problema = _comparar_tabla(resultado, modelo)
        tabla_ok = problema is None
        print(problema or "✓ Coinciden las claves y los valores de la tabla.")
    elif modelo:
        print(
            "Tabla opcional pendiente. Asigna el resumen final a resultado para comprobarlo."
        )
    return cifra_ok, tabla_ok

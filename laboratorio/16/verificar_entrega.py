"""Valida uno o más CSV del cierre sin modificar los archivos ni ejecutar tu código."""

import argparse
import csv
import hashlib
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "datos" / "csv_16"
PARTE = [
    "orden",
    "dia_serv",
    "semana",
    "id_sucursal",
    "id_servicio",
    "id_tarifa",
    "minutos",
    "bruto_cent",
    "coste_cent",
    "en_plazo",
]
SEMANA = ["semana", "filas", "bruto_cent", "coste_cent", "margen", "en_plazo"]
CAUSAS = ["orden", "evento", "motivo", "fallos"]
# Controles por orden para que el diagnóstico no revele la solución completa.
HUELLAS = Path(__file__).with_name("control_excluidas.txt")


def leer(archivo, columnas):
    with archivo.open(encoding="utf-8-sig", newline="") as f:
        lector = csv.DictReader(f)
        campos = lector.fieldnames
        if not campos or len(campos) != len(columnas) or set(campos) != set(columnas):
            raise ValueError("Revisa la cabecera. Se esperan " + ", ".join(columnas))
        registros = {}
        for linea, fila in enumerate(lector, 2):
            if None in fila:
                raise ValueError(f"Fila {linea} con columnas adicionales")
            valores = {}
            for k in columnas:
                valor = fila[k]
                if valor is None or not valor.strip():
                    raise ValueError(f"Fila {linea}, campo {k} vacío")
                if k == "motivo":
                    valores[k] = valor.strip()
                elif re.fullmatch(r"-?[0-9]+", valor.strip()):
                    valores[k] = int(valor)
                else:
                    raise ValueError(f"Fila {linea}, revisa el formato entero de {k}")
            clave = valores[columnas[0]]
            if clave in registros:
                raise ValueError(f"Clave repetida {clave} en la fila {linea}")
            registros[clave] = valores
        return registros


def referencias():
    partes = leer(BASE / "partes_rp.csv", PARTE)
    semanas = {i: dict.fromkeys(SEMANA, 0) for i in range(1, 5)}
    for fila in partes.values():
        w = fila["semana"]
        s = semanas[w]
        s["semana"] = w
        s["filas"] += 1
        for k in ("bruto_cent", "coste_cent", "en_plazo"):
            s[k] += fila[k]
        s["margen"] += fila["bruto_cent"] - fila["coste_cent"]
    exclusiones = {}
    for linea in HUELLAS.read_text(encoding="ascii").splitlines():
        orden, *huellas = linea.split()
        exclusiones[int(orden)] = dict(zip(CAUSAS[1:], huellas))
    return {
        "partes": (PARTE, partes),
        "semanal": (SEMANA, semanas),
        "excluidas": (CAUSAS, exclusiones),
    }


def comparar(nombre, datos, ref, campos):
    faltan = sorted(ref.keys() - datos.keys())
    sobran = sorted(datos.keys() - ref.keys())
    fallos = []
    for k in sorted(ref.keys() & datos.keys()):
        for c in campos[1:]:
            valor = datos[k][c]
            if nombre == "excluidas":
                valor = hashlib.sha256(f"{k}|{c}|{valor}".encode()).hexdigest()
            if valor != ref[k][c]:
                fallos.append((k, c))
    if faltan:
        print(f"  Faltan {len(faltan)} claves. Primeras", faltan[:5])
    if sobran:
        print(f"  Sobran {len(sobran)} claves. Primeras", sobran[:5])
    if fallos:
        print(
            f"  {len(fallos)} campos distintos. Primeros pares de clave y campo",
            fallos[:5],
        )
    return not (faltan or sobran or fallos)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("carpeta", type=Path)
    parser.add_argument("--solo", choices=["partes", "semanal", "excluidas"])
    args = parser.parse_args()
    ok = True
    for nombre, (campos, ref) in referencias().items():
        if args.solo and args.solo != nombre:
            continue
        ruta = args.carpeta / (
            "partes_rp.csv" if nombre == "partes" else nombre + ".csv"
        )
        print(ruta.name)
        try:
            datos = leer(ruta, campos)
            if comparar(nombre, datos, ref, campos):
                print(f"  OK · {len(datos)} filas")
            else:
                ok = False
        except (OSError, ValueError, csv.Error) as error:
            print("  Revisa el archivo.", error)
            ok = False
    if not ok:
        parser.exit(1, "Hay diferencias. Corrige el origen y vuelve a ejecutar.\n")
    print("Los archivos elegidos coinciden con el corte de práctica.")


if __name__ == "__main__":
    main()

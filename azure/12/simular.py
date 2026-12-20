"""Ensayo local de las particiones de Solana. No requiere cuenta de Azure."""

import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
BASE = AQUI.parents[1] / "datos" / "csv_12"


def leer(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return [
            {k: int(v) if v and v.isdecimal() else v for k, v in row.items()}
            for row in csv.DictReader(f)
        ]


class Publicacion:
    def __init__(self):
        self.catalogo = {f["lote"]: f for f in leer(BASE / "catalogo_sol.csv")}
        self.plantas = {p["id_planta"]: p for p in leer(BASE / "plantas.csv")}
        self.historial = {}
        self.marca = 0

    def procesar(self, lote, filas, interrumpir=False):
        control = self.catalogo[lote]
        claves = Counter(f["id_evento"] for f in filas)
        necesarias = Counter(range(control["desde_id"], control["hasta_id"] + 1))
        if (
            claves != necesarias
            or sum(f["kwh"] for f in filas) != control["suma_kwh"]
            or len(filas) != control["filas"]
        ):
            raise ValueError(
                "El archivo no coincide con el catálogo de identificadores y energía."
            )
        for f in filas:
            if (
                f["id_planta"] not in self.plantas
                or f["lote"] != lote
                or f["estado"] not in ("Valida", "Anulada")
                or not 1 <= f["dia"] <= 28
                or f["kwh"] < 0
                or (f["estado"] == "Anulada" and f["kwh"] != 0)
            ):
                raise ValueError("Dato fuera del contrato.")
        if control["hasta_id"] <= self.marca:
            if any(self.historial[f["id_evento"]] != f for f in filas):
                raise ValueError("El contenido de un identificador confirmado cambió.")
            return "repetición idéntica"
        if control["desde_id"] != self.marca + 1:
            raise ValueError("Falta un lote anterior.")
        proximo = {**self.historial, **{f["id_evento"]: f.copy() for f in filas}}
        if interrumpir:
            raise ValueError("Interrupción antes de confirmar.")
        self.historial, self.marca = proximo, control["hasta_id"]
        return "confirmado"

    def resumen(self):
        ultimo = {}
        for k in sorted(self.historial):
            f = self.historial[k]
            ultimo[f["id_planta"], f["dia"]] = f
        zonas = defaultdict(lambda: [0, 0, 0])
        for f in ultimo.values():
            p = self.plantas[f["id_planta"]]
            valores = zonas[p["zona"]]
            valores[0] += 1
            valores[1] += f["estado"] == "Valida"
            valores[2] += min(f["kwh"], p["cupo"]) * p["tarifa_cent"]
        return dict(sorted(zonas.items()))


def archivo(lote):
    return leer(AQUI / "entrada" / f"lote={lote:02d}" / "registro_sol.csv")


def ensayo_turno():
    """Reproduce los cinco estados que pide SE-022 sin alterar los archivos."""
    pub = Publicacion()

    def imprimir(etiqueta):
        resumen = pub.resumen()
        print(
            etiqueta,
            pub.marca,
            sum(x[0] for x in resumen.values()),
            sum(x[2] for x in resumen.values()),
            sep=",",
        )

    for lote in range(1, 5):
        pub.procesar(lote, archivo(lote))
    print("estado,marca,claves,importe")
    imprimir("Inicial")
    inicial = (pub.marca, pub.resumen())
    correcto = archivo(5)
    copia = next(x for x in correcto if x["id_evento"] == 743)
    cambio = [copia.copy() if x["id_evento"] == 750 else x for x in correcto]
    for nombre, datos, interrumpir in [
        ("Sustituido", cambio, False),
        ("Interrumpido", correcto, True),
    ]:
        try:
            pub.procesar(5, datos, interrumpir=interrumpir)
        except ValueError:
            if (pub.marca, pub.resumen()) != inicial:
                raise RuntimeError("El fallo no conservó el cierre anterior.")
            imprimir(nombre)
        else:
            raise RuntimeError("Se aceptó un intento fallido.")
    pub.procesar(5, correcto)
    imprimir("Confirmado")
    pub.procesar(5, correcto)
    imprimir("Repetido")


def ejecutar(caso):
    if caso == "turno":
        ensayo_turno()
        return
    pub = Publicacion()
    for lote in range(1, 6):
        f = archivo(lote)
        if caso != "normal" and lote == 5:
            prueba = [t.copy() for t in f]
            if caso == "sustitucion":
                copia = next(x for x in prueba if x["id_evento"] == 743)
                prueba = [copia.copy() if x["id_evento"] == 750 else x for x in prueba]
            if caso == "corto":
                prueba.pop()
            foto = (pub.marca, pub.resumen())
            try:
                pub.procesar(lote, prueba, interrumpir=caso == "interrupcion")
            except ValueError as exc:
                print("Se conserva el cierre anterior.", exc)
            else:
                raise RuntimeError("El ensayo debía impedir la publicación.")
            assert foto == (pub.marca, pub.resumen())
        estado = pub.procesar(lote, f)
        total = sum(t[2] for t in pub.resumen().values())
        print(f"Lote {lote} · {estado} · marca {pub.marca} · importe {total} céntimos")
    foto = pub.resumen()
    print("Reintento del quinto lote ·", pub.procesar(5, archivo(5)))
    assert foto == pub.resumen()
    print("Zona · claves · vigentes · importe en céntimos")
    for zona, valores in foto.items():
        print(zona, *valores)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--caso",
        choices=["normal", "corto", "sustitucion", "interrupcion", "turno"],
        default="normal",
    )
    ejecutar(p.parse_args().caso)

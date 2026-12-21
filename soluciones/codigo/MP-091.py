"""Genera un archivo nuevo tras validar cobertura y contenido. Requiere pandas y openpyxl."""

import argparse
import tempfile
from pathlib import Path

import pandas as pd
from soporte19 import leer


def generar(fuente, destino):
    destino = Path(destino)
    if destino.suffix.lower() != ".xlsx":
        raise ValueError("Usa la extensión .xlsx.")
    x = fuente[fuente.dia.between(22, 28)].copy()
    claves = ["dia", "local_ba", "plato"]
    previstas = pd.MultiIndex.from_product(
        [range(22, 29), range(1, 6), range(1, 5)], names=claves
    )
    reales = pd.MultiIndex.from_frame(x[claves])
    if len(reales) != len(previstas) or len(previstas.difference(reales)):
        raise ValueError("Faltan claves o hay filas repetidas. No se publicó.")
    if (
        x.isna().any().any()
        or (x.devueltas > x[["demanda", "hechas"]].min(axis=1)).any()
    ):
        raise ValueError("Hay valores ausentes o devoluciones imposibles.")
    x = x.merge(leer("platos_ba"), on="plato", how="left", validate="m:1")
    x["servidas"] = x[["demanda", "hechas"]].min(axis=1)
    x["sobran"] = x.hechas - x.servidas
    x["faltan"] = x.demanda - x.servidas
    x["aporte"] = (
        (x.servidas - x.devueltas) * (x.precio - 2 * x.oferta)
        + x.sobran * x.rescate
        - x.hechas * x.coste
    )
    t = (
        x.groupby(["dia", "local_ba"], as_index=False)[
            ["hechas", "servidas", "faltan", "sobran", "aporte"]
        ]
        .sum()
        .merge(leer("locales_ba"), on="local_ba", how="left", validate="m:1")
    )
    if x.isna().any().any() or t.isna().any().any():
        raise ValueError("Faltan datos de catálogo.")
    t["resultado"] = t.aporte - t.fijo
    r = t.groupby("dia", as_index=False)[
        ["hechas", "servidas", "faltan", "sobran", "resultado"]
    ].sum()
    hojas = {
        "Resumen": r,
        "Excepciones": t[t.resultado < 0].reset_index(drop=True),
        "Control": pd.DataFrame(
            [{"inicio": 22, "corte": 28, "filas": len(x), "jornadas": len(t)}]
        ),
    }
    with tempfile.TemporaryDirectory(dir=destino.parent) as temp:
        ruta = Path(temp) / "cierre.xlsx"
        with pd.ExcelWriter(ruta, engine="openpyxl") as libro:
            for nombre, datos in hojas.items():
                datos.to_excel(libro, sheet_name=nombre, index=False)
                hoja = libro.sheets[nombre]
                hoja.freeze_panes = "B2"
                hoja.auto_filter.ref = hoja.dimensions
                for columna in hoja.columns:
                    hoja.column_dimensions[columna[0].column_letter].width = 16
        for nombre, datos in hojas.items():
            pd.testing.assert_frame_equal(
                datos, pd.read_excel(ruta, sheet_name=nombre), check_dtype=False
            )
        # El enlace local publica el archivo completo y nunca sustituye otro existente.
        destino.hardlink_to(ruta)
    return r


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--salida", default="Cierre_28.xlsx")
    args = parser.parse_args()
    print(generar(leer("cocina_ba"), args.salida).to_csv(index=False), end="")

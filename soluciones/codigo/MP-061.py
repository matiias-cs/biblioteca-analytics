import argparse
from decimal import Decimal
from pathlib import Path

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_15"


def leer(tabla):
    return pd.read_csv(datos / (tabla + ".csv"), dtype={"lectura": "string"})


def imprimir(tabla):
    print(tabla.to_csv(index=False), end="")


b = leer("bandejas_ra")
e = leer("envios_ra")
t = leer("tarifas_ra")
x = b.merge(e, on="id_envio", validate="many_to_one").merge(
    t, on="variedad", validate="many_to_one"
)
assert len(x) == len(b)
x["nulos"] = x[b.columns].isna().any(axis=1)
# Interpretar el decimal original evita perder gramos al convertir a entero.
unidades = {"kg": 1000, "g": 1}
x["bruto"] = pd.array(
    [
        int(Decimal(v) * unidades[u]) if u in unidades else None
        for v, u in zip(x.lectura, x.unidad)
    ],
    dtype="Int64",
)
x["neto_g"] = x.bruto - x.tara_g.astype("Int64")
fallos = pd.DataFrame(
    {
        "Duplicada": x.duplicated(["id_envio", "codigo"], keep=False),
        "Unidad": ~x.unidad.isin(unidades),
        "SinTara": x.tara_g.isna(),
        "Peso": x.neto_g.le(0).fillna(False).astype(bool),
    }
)
x["rechazos"] = fallos.any(axis=1)
x["multiples"] = fallos.sum(axis=1) > 1
x["motivo"] = fallos.idxmax(axis=1).where(x.rechazos, "Aceptada")

ok = x.loc[~x.rechazos].copy()
ok["neto_g"] = ok.neto_g.astype("int64")
ok["producto"] = ok.neto_g * ok.precio_cent_kg


def liquidar(numerador):
    entero, resto = divmod(numerador, 1000)
    return entero + int(resto >= 500)


assert [liquidar(z) for z in (1499, 1500, 1501)] == [1, 2, 2]
ok["truncado"] = ok.producto // 1000
ok["pago_cent"] = (ok.producto + 500) // 1000
assert (ok.pago_cent == ok.producto.map(liquidar)).all()
resumen = ok.groupby("id_finca", as_index=False).agg(
    filas=("codigo", "size"),
    truncado=("truncado", "sum"),
    pago_cent=("pago_cent", "sum"),
)
resumen["ajuste"] = resumen.pago_cent - resumen.truncado
print(
    "Mayor ajuste",
    resumen[resumen.ajuste == resumen.ajuste.max()].to_string(index=False),
)
imprimir(resumen)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--salida", type=Path, help="Carpeta nueva para los CSV de análisis"
    )
    carpeta = parser.parse_args().salida
    if carpeta is not None:
        carpeta.mkdir(parents=True, exist_ok=False)
        ok[
            [
                "id_finca",
                "id_envio",
                "posicion",
                "neto_g",
                "precio_cent_kg",
                "truncado",
                "pago_cent",
            ]
        ].to_csv(carpeta / "detalle.csv", index=False)
        resumen.to_csv(carpeta / "por_finca.csv", index=False)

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

peso = ok.neto_g
grupos = ok.groupby("variedad").neto_g
q1 = grupos.transform("quantile", q=0.25, interpolation="linear")
q3 = grupos.transform("quantile", q=0.75, interpolation="linear")
margen = 1.5 * (q3 - q1)
inf, sup = q1 - margen, q3 + margen
ok["bajas"] = peso < inf
ok["altas"] = peso > sup
alerta = ok.bajas | ok.altas
ok["en_revision"] = ((ok.producto + 500) // 1000).where(alerta, 0)
ok["sin_alertas"] = peso.mask(alerta)
ok["con_limites"] = peso.clip(inf, sup)
print(ok.groupby("variedad")[["neto_g", "sin_alertas", "con_limites"]].mean().round(2))
imprimir(
    ok.groupby("variedad", as_index=False)[["bajas", "altas", "en_revision"]].sum()
)
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--grafico", action="store_true", help="Mostrar el gráfico con Matplotlib"
    )
    if parser.parse_args().grafico:
        import matplotlib.pyplot as plt

        ax = ok.boxplot(
            column="neto_g", by="variedad", grid=False, figsize=(8, 5), color="#12645c"
        )
        ax.figure.suptitle("")
        ax.set(
            title="Peso neto de bandejas aceptadas", xlabel="Variedad", ylabel="Gramos"
        )
        plt.tight_layout()
        plt.show()

from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_04"

c = pd.read_csv(datos / "compras.csv")
i = pd.read_csv(datos / "impactos.csv")
medios = pd.read_csv(datos / "medios.csv").set_index("canal", verify_integrity=True)
assert c.id_compra.is_unique and i.id_impacto.is_unique
assert i.canal.isin(medios.index).all()
v = c.loc[c.estado == "Valida"].copy()
def asignar(horas):
    ordenadas = v.sort_values("hora_compra")
    eventos = i.sort_values(["hora_impacto", "id_impacto"])
    res = pd.merge_asof(ordenadas, eventos, by="persona",
                        left_on="hora_compra", right_on="hora_impacto",
                        direction="backward", tolerance=horas, allow_exact_matches=True)
    res["canal"] = res.canal.fillna("SinAtribuir")
    assert res.id_compra.is_unique and len(res) == len(v)
    return res.set_index("id_compra").sort_index()


corta, larga = asignar(24), asignar(72)
ambas = corta.canal.ne("SinAtribuir")
assert corta.loc[ambas, "canal"].equals(larga.loc[ambas, "canal"])
out = pd.DataFrame({"ventas24": corta.groupby("canal").importe.sum(),
                    "ventas72": larga.groupby("canal").importe.sum()})
out = out.reindex(sorted([*medios.index, "SinAtribuir"])).fillna(0).astype(int)
out["cambio"] = out.ventas72 - out.ventas24
assert out.cambio.sum() == 0
print(out.to_csv(), end="")

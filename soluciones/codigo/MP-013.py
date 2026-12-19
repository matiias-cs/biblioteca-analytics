from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_04"

c = pd.read_csv(datos / "compras.csv")
i = pd.read_csv(datos / "impactos.csv")
medios = pd.read_csv(datos / "medios.csv").set_index("canal", verify_integrity=True)
assert c.id_compra.is_unique and i.id_impacto.is_unique
assert i.canal.isin(medios.index).all()
v = c.loc[c.estado == "Valida"].copy()
pares = v.merge(i, on="persona", how="inner")
disp = pares[(pares.hora_compra-pares.hora_impacto).between(0,72)]
disp = disp.sort_values(["hora_impacto", "id_impacto"])
detalle = v.set_index("id_compra")[["importe"]].copy()
for nombre, lado in [("primero", "first"), ("ultimo", "last")]:
    unicos = disp.drop_duplicates("id_compra", keep=lado).set_index("id_compra")
    detalle[nombre] = unicos.canal.reindex(detalle.index).fillna("SinAtribuir")
assert (detalle.primero.eq("SinAtribuir") == detalle.ultimo.eq("SinAtribuir")).all()
matriz = detalle.pivot_table(values="importe", index="primero", columns="ultimo",
                            aggfunc="sum", fill_value=0)
assert matriz.to_numpy().sum() == v.importe.sum()
print(matriz)
salida = pd.DataFrame(index=sorted([*medios.index, "SinAtribuir"]))
salida.index.name = "canal"
for campo in ["primero","ultimo"]:
    ventas = detalle.groupby(campo).importe.sum()
    salida[campo] = ventas.reindex(salida.index, fill_value=0)
salida["cambio"] = salida.ultimo - salida.primero
assert salida.cambio.sum() == 0
print(salida.to_csv(), end="")

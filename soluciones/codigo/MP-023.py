from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_06"

p = pd.read_csv(datos / "pulseras.csv")
m = pd.read_csv(datos / "movimientos.csv")
assert p.id_pulsera.is_unique and m.id_mov.is_unique
assert m.id_pulsera.isin(p.id_pulsera).all()
assert set(m.tipo) == {"Recarga","Compra","Reembolso","Envia","Recibe"}
m["cambio"] = m.soles.where(~m.tipo.isin(["Envia","Compra"]), -m.soles)
m["venta"] = (-m.cambio).where(m.tipo.isin(["Compra","Reembolso"]), 0)

def avanzar(previo, confirmado, superior, validacion=True):
    # En producción, el límite superior lo garantiza el origen.
    tramo = m.loc[(m.lote > confirmado) & (m.lote <= superior)]
    if not validacion:
        return previo, confirmado
    copia = pd.concat([previo,tramo],ignore_index=True).drop_duplicates()
    assert copia.id_mov.is_unique
    return copia, superior


actual = m.iloc[0:0].copy()
marca, controles = 0,[]
for limite in range(1,7):
    if limite == 5:
        antiguo = actual.copy()
        actual,marca = avanzar(actual,marca,limite,False)
        pd.testing.assert_frame_equal(actual,antiguo)
        assert marca==4
    actual,marca = avanzar(actual,marca,limite)
    control = m.loc[m.lote.le(limite)]
    pd.testing.assert_frame_equal(actual.sort_values("id_mov").reset_index(drop=True),
                                  control.sort_values("id_mov").reset_index(drop=True))
    controles.append((limite,len(actual),int(p.inicial.sum()+actual.cambio.sum()),int(actual.venta.sum())))
repetido,fin = avanzar(actual,marca,6)
assert fin==6
pd.testing.assert_frame_equal(repetido,actual)
print(pd.DataFrame(controles,columns=["lote","filas","saldo","neto"]).to_csv(index=False),end="")

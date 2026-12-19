import pandas as pd
from comun_10 import indicadores, leer, simular

obs = leer("pedidos_flor").sort_values(["flor", "dia"]).reset_index(drop=True)
a = simular()
b = simular("FIFO")
pd.testing.assert_frame_equal(obs, a)
entradas = leer("partidas_flor").groupby("flor").unidades.sum()
for df in (a, b):
    t = indicadores(df)
    assert (t.vendidos + t.merma + t.cierre == entradas).all()
    assert df.vendidos.between(0, df.solicitados).all()


def resumen(df, modo):
    return indicadores(df)[["vendidos", "merma", "aporte"]].add_suffix("_" + modo)


print(resumen(a, "fefo").join(resumen(b, "fifo")).to_csv(), end="")

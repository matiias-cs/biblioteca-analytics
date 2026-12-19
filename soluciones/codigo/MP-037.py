import pandas as pd
from comun_10 import indicadores, leer, simular

base = simular()
pd.testing.assert_frame_equal(
    base, leer("pedidos_flor").sort_values(["flor", "dia"]).reset_index(drop=True)
)
actual = indicadores(base)
nuevo = indicadores(simular(ampliar=1))
cambio = nuevo - actual
assert (cambio.vendidos + cambio.merma + cambio.cierre == 0).all()
tope = cambio.aporte.sum()
riesgo = (cambio.cierre.clip(lower=0) * leer("ramos").set_index("flor").costo).sum()
assert (tope - 1250, tope - riesgo - 1250) == (122, -38)
print(nuevo.to_csv(), end="")

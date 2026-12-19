import pandas as pd
from comun_10 import adaptar, leer

x = leer("agenda_v2")
ref = adaptar(x, 2)
for compatible in [x.iloc[:, ::-1], x.assign(campaña="Lima")]:
    pd.testing.assert_frame_equal(adaptar(compatible, 2), ref)
for caso in [
    x.drop(columns=["oficina"]),
    x.assign(centimos=x.centimos.astype(str)),
    pd.concat([x, x.iloc[:1]]),
]:
    try:
        adaptar(caso, 2)
    except ValueError:
        continue
    raise AssertionError("Se aceptó una estructura incompatible")
otro = x.copy()
otro.loc[otro.index[0], "situacion"] = "Z"
assert adaptar(otro, 2).iloc[0].estado == "Desconocido"
print("Seis pruebas superadas")

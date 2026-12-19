import pandas as pd
from comun_10 import adaptar, leer

origen = [adaptar(leer(f"agenda_v{i}"), i) for i in (1, 2)]
t = pd.concat(origen, ignore_index=True)
assert not t.duplicated(["formato", "folio"]).any()
assert t.folio.duplicated().sum() == 2818
print(
    t.groupby("formato").agg(filas=("folio", "size"), total=("centimos", "sum")).to_csv(),
    end="",
)

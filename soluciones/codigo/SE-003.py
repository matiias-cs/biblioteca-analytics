from pathlib import Path
import pandas as pd
datos=Path(__file__).resolve().parents[2]/'datos'/'csv_02'

d=pd.read_csv(datos/'lecturas.csv').drop_duplicates()
s=pd.read_csv(datos/'estaciones.csv')
k=['id_estacion','fecha','hora']
assert not d.duplicated(k+['revision']).any()
df=d.merge(s,on='id_estacion',validate='many_to_one').sort_values(k+['revision'])
def validar(x):
    return x[x.bicis.between(0,x.capacidad)]
correcta=validar(df.drop_duplicates(k,keep='last'))
antigua=validar(df).drop_duplicates(k,keep='last')
dif=antigua.merge(correcta[k],on=k,how='left',indicator=True)
dif=dif.loc[dif._merge.eq('left_only'),k]
print(dif.to_string(index=False))
assert len(dif)==12 and len(correcta)==1259 and len(antigua)==1271
# Revisión final inválida para cada una de las discrepancias.
ultimas=dif.merge(df.drop_duplicates(k,keep='last'),on=k,validate='one_to_one')
assert validar(ultimas).empty

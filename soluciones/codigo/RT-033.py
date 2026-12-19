from pathlib import Path
import pandas as pd
datos=Path(__file__).resolve().parents[2]/'datos'/'csv'

base=pd.read_csv(datos/'inventario.csv',parse_dates=['fecha'])
claves=['sede','sku','fecha']
def revisar(df):
    esperadas=pd.MultiIndex.from_product([['Lima','Cusco','Ica'],list('ABCD'),
            pd.date_range('2026-01-01','2026-03-31')],names=claves)
    vistas=pd.MultiIndex.from_frame(df[claves])
    return {'repetidas':int(df.duplicated(claves).sum()),
            'ausentes':len(esperadas.difference(vistas)),
            'fuera':len(vistas.difference(esperadas)),
            'descuadres':int((df.inicial+df.recibidas-df.vendidas!=df.final).sum())}
assert not any(revisar(base).values())
copia=pd.concat([base.iloc[1:],base.iloc[[1]]],ignore_index=True)
copia.loc[1,'final']+=1
assert len(copia)==len(base)
print(revisar(copia))
assert revisar(copia)=={'repetidas':1,'ausentes':1,'fuera':0,'descuadres':1}

from pathlib import Path
import pandas as pd

datos=Path(__file__).resolve().parents[2]/'datos'/'csv'
i=pd.read_csv(datos/'inventario.csv',parse_dates=['fecha']).sort_values(['sede','sku','fecha'])
k=['sede','sku']
assert not i.duplicated(k+['fecha']).any()
assert i.groupby(k).size().eq(90).all() and len(i)==1080
assert (i.inicial+i.recibidas-i.vendidas==i.final).all()
prev=i.groupby(k).final.shift()
assert (prev.isna() | prev.eq(i.inicial)).all()
i['agotado']=i.final.eq(0)
i['dia_disponible']=i.vendidas.where(~i.agotado)
res=i.groupby(k).agg(dias_cero=('agotado','sum'),unidades=('vendidas','sum'),
                     media_con_saldo=('dia_disponible','mean'))
print(res.sort_values('dias_cero',ascending=False).round(2))
print('Dias con saldo cero:',res.dias_cero.sum())

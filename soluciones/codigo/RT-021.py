from pathlib import Path
import pandas as pd
datos=Path(__file__).resolve().parents[2]/'datos'/'csv_02'

t=pd.read_csv(datos/'trabajos.csv',parse_dates=['fecha'])
p=pd.read_csv(datos/'tarifas.csv',parse_dates=['desde','hasta'])
assert t.id_trabajo.is_unique and p.id_tarifa.is_unique
m=t.merge(p,on='servicio',how='inner')
m=m.loc[m.fecha.ge(m.desde)&(m.hasta.isna()|m.fecha.lt(m.hasta))].copy()
n=m.groupby('id_trabajo').size().reindex(t.id_trabajo,fill_value=0)
print('Trabajos por cantidad de tarifas:',n.value_counts().to_dict())
v=m.loc[m.id_trabajo.isin(n[n.eq(1)].index)].copy()
d=v.cobrado_cent-v.minutos*v.centimos_min
v['exceso']=d.clip(lower=0)
v['defecto']=(-d).clip(lower=0)
v['neto']=d
v['absoluto']=d.abs()
print(v.groupby('servicio')[['exceso','defecto','neto','absoluto']].sum())
print('Diferencias y total absoluto en céntimos:',d.ne(0).sum(),d.abs().sum())
assert len(v)==1307 and d.abs().sum()==117800 and d.sum()==10700
assert len(v)+n.ne(1).sum()==len(t)

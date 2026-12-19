from pathlib import Path
import pandas as pd
datos=Path(__file__).resolve().parents[2]/'datos'/'csv_02'

# Revisa el calendario con reglas independientes del motor SQL.
t=pd.read_csv(datos/'trabajos.csv',parse_dates=['fecha'])
tar=pd.read_csv(datos/'tarifas.csv',parse_dates=['desde','hasta'])
assert t.id_trabajo.is_unique and tar.id_tarifa.is_unique
def vigentes(servicio,dia):
    dia=pd.Timestamp(dia)
    return tar.loc[tar.servicio.eq(servicio) & tar.desde.le(dia) &
                   (tar.hasta.isna() | tar.hasta.gt(dia)),'centimos_min'].tolist()
for servicio,dia,esperado in [('Red','2026-04-30',[180]),('Red','2026-05-01',[200]),
                              ('Audio','2026-05-31',[105]),('Equipo','2026-04-24',[]),
                              ('Datos','2026-05-04',[220,235])]:
    assert sorted(vigentes(servicio,dia))==esperado
# El calendario evita evaluar todas las reglas una vez por cada trabajo.
cal=[]
for servicio,dia in t[['servicio','fecha']].drop_duplicates().itertuples(index=False,name=None):
    candidatas=vigentes(servicio,dia)
    cal.append([servicio,dia,len(candidatas),candidatas[0] if len(candidatas)==1 else None])
c=pd.DataFrame(cal,columns=['servicio','fecha','candidatas','tarifa'])
r=t.merge(c,on=['servicio','fecha'],how='left',validate='many_to_one')
r['esperado_cent']=r.tarifa.astype('Int64')*r.minutos
r['delta']=r.cobrado_cent-r.esperado_cent
r['estado']='Coincide'
r.loc[r.candidatas.eq(0),'estado']='Sin tarifa'
r.loc[r.candidatas.gt(1),'estado']='Ambiguo'
r.loc[r.delta.gt(0).fillna(False),'estado']='Exceso'
r.loc[r.delta.lt(0).fillna(False),'estado']='Defecto'
casos=r[r.estado.ne('Coincide')]
assert len(r)==1350 and len(casos)==241 and r.delta.abs().sum()==117800
print(r.estado.value_counts())
# No se sobreescriben resultados anteriores.
salida=Path.cwd()/'auditoria_vector'
salida.mkdir(exist_ok=False)
r.to_csv(salida/'detalle.csv',index=False)
casos.to_csv(salida/'excepciones.csv',index=False)

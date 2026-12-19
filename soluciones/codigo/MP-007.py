from pathlib import Path
import pandas as pd
datos=Path(__file__).resolve().parents[2]/'datos'/'csv_02'

tabla=pd.read_csv(datos/'trabajos.csv',parse_dates=['fecha'])
original=tabla[tabla.fecha.dt.month==5].sort_values('id_trabajo').reset_index(drop=True)
alterada=original.copy()
alterada.loc[0,'cobrado_cent']+=100
alterada.loc[1,'cobrado_cent']-=100
assert len(original)==len(alterada)==697
assert original.cobrado_cent.sum()==alterada.cobrado_cent.sum()==9643325
unidas=original.merge(alterada,how='outer',on='id_trabajo',validate='one_to_one',
                      indicator=True,suffixes=('_origen','_copia'))
assert unidas['_merge'].eq('both').all()
delta=unidas.cobrado_cent_copia-unidas.cobrado_cent_origen
diff=unidas.loc[delta.ne(0),['id_trabajo','cobrado_cent_origen','cobrado_cent_copia']]
assert diff.id_trabajo.tolist()==[2,3] and delta.abs().sum()==200
salida=Path.cwd()/'prueba_mayo'
salida.mkdir(exist_ok=False)
for nombre,contenido in [('original',original),('alterada',alterada),('diferencias',diff)]:
    contenido.to_csv(salida/(nombre+'.csv'),index=False)
print(diff.to_string(index=False))

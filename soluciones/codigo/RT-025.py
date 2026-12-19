from pathlib import Path
import pandas as pd
datos=Path(__file__).resolve().parents[2]/'datos'/'csv_02'

f=pd.read_csv(datos/'funciones.csv',parse_dates=['fecha'])
r=pd.read_csv(datos/'reservas.csv')
visitas=(r[r.estado.eq('Asistio')].merge(f[f.estado.eq('Realizada')],on='id_funcion',
          validate='many_to_one')[['cliente','fecha']].drop_duplicates().sort_values(['cliente','fecha']))
visitas['orden']=visitas.groupby('cliente').cumcount()+1
visitas['espera']=visitas.groupby('cliente').fecha.diff().dt.days
visitas['primera']=visitas.groupby('cliente').fecha.transform('min')
segunda=visitas[visitas.orden==2]
print(segunda[['cliente','primera','fecha','espera']].head())
print(len(visitas),'visitas en días distintos,',visitas.cliente.nunique(),'clientes')
print(len(segunda),'con retorno. Mediana en días:',segunda.espera.median())
assert segunda.espera.gt(0).all() and len(segunda)==2277 and segunda.espera.median()==10

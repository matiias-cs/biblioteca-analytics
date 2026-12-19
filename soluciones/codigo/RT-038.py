from pathlib import Path
import pandas as pd
datos=Path(__file__).resolve().parents[2]/'datos'/'csv_02'

# Desde la raíz de la biblioteca, ejecuta este script una vez en una carpeta sin 'lotes_vector'.
salida=Path.cwd()/'lotes_vector'
salida.mkdir(exist_ok=False)
t=pd.read_csv(datos/'trabajos.csv',parse_dates=['fecha'])
assert t.id_trabajo.is_unique
for mes,g in t.groupby(t.fecha.dt.strftime('%Y-%m')):
    destino=salida/mes
    destino.mkdir()
    g.to_csv(destino/'trabajos.csv',index=False,date_format='%Y-%m-%d')
    print(mes,len(g),g.cobrado_cent.sum())
recuperada=pd.concat([pd.read_csv(f,parse_dates=['fecha']) for f in salida.glob('*/trabajos.csv')])
def ordenar(q):
    return q.sort_values('id_trabajo').reset_index(drop=True)
pd.testing.assert_frame_equal(ordenar(t),ordenar(recuperada))

from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / 'datos' / 'csv'
e = pd.read_csv(datos / 'eventos.csv')
unicos = e.drop_duplicates()
if unicos.id_evento.duplicated().any():
    raise ValueError('Hay versiones incompatibles de un mismo evento')
pagos = unicos.loc[unicos.tipo.eq('Pago')]
assert len(e)-len(unicos)==172 and pagos.importe.sum()==23544
print('Reintentos, pagos, clientes, soles:',len(e)-len(unicos),len(pagos),pagos.id_usuario.nunique(),pagos.importe.sum())

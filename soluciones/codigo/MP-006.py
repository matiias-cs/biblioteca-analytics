from pathlib import Path
import pandas as pd
datos=Path(__file__).resolve().parents[2]/'datos'/'csv'

eventos=pd.read_csv(datos/'eventos.csv',parse_dates=['fecha']).drop_duplicates()
assert eventos.id_evento.is_unique
pagos=eventos[eventos.tipo=='Pago'].sort_values(['id_usuario','fecha','id_evento']).copy()
pagos['posterior']=pagos.importe.where(pagos.duplicated('id_usuario'),0)
res=pagos.groupby('id_usuario').agg(pagos=('importe','size'),primero=('importe','first'),
                                   posteriores=('posterior','sum'),total=('importe','sum'))
assert (res.primero+res.posteriores==res.total).all()
print('Pagadores, recurrentes, gasto de recurrentes, pagos posteriores, ingresos:',
      len(res),res.pagos.gt(1).sum(),res.loc[res.pagos>1,'total'].sum(),
      res.posteriores.sum(),res.total.sum())
assert res.total.sum()==23544 and res.posteriores.sum()==4914
# Ejecuta desde tu carpeta de respuestas. El modo x evita reemplazar un resultado previo.
res.to_csv('pagadores.csv',mode='x')

from pathlib import Path
import pandas as pd
datos=Path(__file__).resolve().parents[2]/'datos'/'csv_02'

K=['id_estacion','fecha','hora']
raw=pd.read_csv(datos/'lecturas.csv')
est=pd.read_csv(datos/'estaciones.csv')
lect=raw.drop_duplicates()
if lect.duplicated(K+['revision']).any():
    raise ValueError('Dos cifras distintas para la misma revisión')
ultimas=(lect.sort_values(K+['revision']).drop_duplicates(K,keep='last')
         .merge(est,on='id_estacion',how='left',validate='many_to_one'))
assert ultimas.capacidad.notna().all()
valida=ultimas.bicis.between(0,ultimas.capacidad)
ok=ultimas.loc[valida]
rechazos=ultimas.loc[~valida]
print('Reintentos, sustituidas, inválidas y válidas:',
      len(raw)-len(lect),len(lect)-len(ultimas),len(rechazos),len(ok))
print(rechazos.groupby('nombre').size())
assert len(raw)==1438 and len(rechazos)==44 and len(ok)==1259
assert len(ok)+len(rechazos)+97+38==len(raw)

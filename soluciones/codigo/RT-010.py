from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / 'datos' / 'csv'
t = pd.read_csv(datos / 'tickets.csv',parse_dates=['carga','apertura'])
def actualizar(anterior,lote):
    datos = pd.concat([anterior,lote],ignore_index=True).drop_duplicates()
    if datos.duplicated(['id_ticket','version']).any():
        raise ValueError('Conflicto en una version de ticket')
    return (datos.sort_values(['id_ticket','version'])
            .drop_duplicates('id_ticket',keep='last').reset_index(drop=True))

feb = t.loc[t.carga<'2026-03-01']
mar = t.loc[t.carga>='2026-03-01']
corte = actualizar(feb.iloc[:0],feb)
cierre = actualizar(corte,mar)
pd.testing.assert_frame_equal(cierre,actualizar(cierre,mar))
pd.testing.assert_frame_equal(cierre,actualizar(t.iloc[:0],t))
assert len(corte)==898 and cierre.id_ticket.is_unique and len(cierre)==1400
print('Hasta febrero:',len(corte))
print(cierre.estado.value_counts())
print('Pendientes de prioridad alta:',((cierre.prioridad=='Alta') & (cierre.estado!='Cerrado')).sum())

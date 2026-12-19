from pathlib import Path
import pandas as pd
datos=Path(__file__).resolve().parents[2]/'datos'/'csv'

from timeit import repeat
from statistics import median
archivo=datos/'envios.csv'
def calcular(tamano):
    origen=pd.read_csv(archivo,chunksize=tamano)
    bloques=[origen] if tamano is None else origen
    totales={}
    memoria_max=0
    for bloque in bloques:
        memoria_max=max(memoria_max,bloque.memory_usage(index=True,deep=True).sum())
        bien=bloque.loc[bloque.estado.eq('Entregado')]
        for op,grupo in bien.groupby('operador'):
            n,c=totales.get(op,(0,0))
            totales[op]=(n+len(grupo),c+int(grupo.costo.sum()))
    return totales,memoria_max
base=calcular(None)[0]
for tam in (None,300,1000):
    tot,mem=calcular(tam)
    assert tot==base
    tiempos=repeat(lambda: calcular(tam),number=1,repeat=3)
    print('Filas por bloque, bytes del mayor bloque y mediana en ms:',tam,mem,round(median(tiempos)*1000,2))
print('Entregas y costo total por operador:',base)
assert sum(x[1] for x in base.values())==65855

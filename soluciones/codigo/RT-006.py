from pathlib import Path
from statistics import median
from timeit import repeat
import pandas as pd

datos = Path(__file__).resolve().parents[2] / 'datos' / 'csv'
original = pd.read_csv(datos / 'lineas.csv')
df = pd.concat([original]*10,ignore_index=True)

def fila():
    return df.apply(lambda x: (x.unidades-x.devueltas)*(x.precio-x.descuento-x.costo), axis=1)

def vector():
    return (df.unidades-df.devueltas)*(df.precio-df.descuento-df.costo)

pd.testing.assert_series_equal(fila(),vector(),check_names=False)
assert vector().sum()==1348310
for f in (fila,vector):
    print(f.__name__, 'mediana de 5 ejecuciones (ms)', round(1000*median(repeat(f,number=1,repeat=5)),3))
print('Filas y margen de prueba:',len(df),vector().sum())

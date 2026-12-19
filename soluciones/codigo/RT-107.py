from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_05"

def acumular(tamano):
    parciales = {}
    for bloque in pd.read_csv(datos / "conteos.csv", usecols=["id_viaje","sin_plaza"], chunksize=tamano):
        for viaje, cantidad in bloque.groupby("id_viaje").sin_plaza.sum().items():
            parciales[viaje] = parciales.get(viaje,0) + cantidad
    return pd.Series(parciales, name="rechazos").rename_axis("id_viaje").sort_index()


# La lectura completa solo sirve como control sobre esta muestra pequeña.
referencia = pd.read_csv(datos / "conteos.csv").groupby("id_viaje").sin_plaza.sum().rename("rechazos")
for tamano in (37,503):
    resultado = acumular(tamano)
    pd.testing.assert_series_equal(resultado,referencia)
print(resultado.sum(), resultado.gt(0).sum(), resultado.max())

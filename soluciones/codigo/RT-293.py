from collections import Counter
from pathlib import Path
from time import perf_counter

import pandas as pd

archivo = Path(__file__).resolve().parents[2] / "datos" / "csv_13" / "bultos.csv"
columnas = ["cuenta_mu", "kg", "flete_cent"]


def resumir(t):
    return t.groupby("cuenta_mu").agg(
        bultos=("kg", "size"), kg=("kg", "sum"), flete_cent=("flete_cent", "sum")
    )


def por_bloques(n):
    conteo, kilos, fletes = Counter(), Counter(), Counter()
    pico = 0
    with pd.read_csv(archivo, usecols=columnas, chunksize=n) as bloques:
        for t in bloques:
            pico = max(pico, t.memory_usage(deep=True).sum())
            z = resumir(t)
            for acc, col in [(conteo, "bultos"), (kilos, "kg"), (fletes, "flete_cent")]:
                acc.update(z[col].to_dict())
    salida = (
        pd.DataFrame({"bultos": conteo, "kg": kilos, "flete_cent": fletes})
        .sort_index()
        .rename_axis("cuenta_mu")
    )
    return salida, pico, len(t)


if __name__ == "__main__":
    for tam in [17, 128, 500]:
        inicio = perf_counter()
        resultado, pico, ultimo = por_bloques(tam)
        print(
            "Tamaño, último, máximo de bytes por bloque, segundos:",
            tam,
            ultimo,
            pico,
            round(perf_counter() - inicio, 4),
        )
    # La lectura completa solo se usa como patrón con el archivo de práctica.
    inicio = perf_counter()
    total = pd.read_csv(archivo, usecols=columnas)
    esperado = resumir(total)
    print(
        "Lectura completa, bytes y segundos:",
        total.memory_usage(deep=True).sum(),
        round(perf_counter() - inicio, 4),
    )
    for tam in [17, 128, 500]:
        pd.testing.assert_frame_equal(por_bloques(tam)[0], esperado)
    print(resultado.to_csv(), end="")

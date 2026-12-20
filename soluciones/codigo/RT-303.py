import csv
import sys
from math import comb
from pathlib import Path
from random import Random

import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_13"
t = pd.read_csv(datos / "unidades.csv")
grupos = t[t.riesgo.eq("Bajo")].groupby(["id_taller", "semana"]).size()
azar = Random(13)
m = 20000
filas = []
for N in sorted(map(int, grupos.unique())):
    assert N % 10 == 0
    n = N // 10
    pares, invisibles = comb(N, 2), comb(N - n, 2)
    # Las primeras n posiciones se revisan. Sorteamos dos defectuosas sin reemplazo.
    ignorados = sum(min(azar.sample(range(N), 2)) >= n for _ in range(m))
    print(f"N={N}, exacta {invisibles / pares:.4%}, simulada {ignorados / m:.4%}")
    filas.append((N, n, pares, invisibles))
out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(["poblacion", "revisadas", "pares", "invisibles"])
out.writerows(filas)

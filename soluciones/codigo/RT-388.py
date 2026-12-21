from pathlib import Path

import pandas as pd

base = Path(__file__).resolve().parents[2] / "datos" / "csv_17"


def leer(tabla):
    return pd.read_csv(base / (tabla + ".csv"))


turnos = leer("turnos_ta")
reservas = (
    leer("reservas_ta")
    .query("vigente==1")
    .merge(turnos, on=["sala_id", "dia"], validate="m:1")
)
reservas["a"] = reservas[["inicio_ta", "abre"]].max(axis=1)
reservas["b"] = reservas[["fin_ta", "cierra"]].min(axis=1)
validas = reservas.query("a<b")


def recorrer():
    for s, d, a, b in turnos.itertuples(index=False, name=None):
        yield s, d, a, b, validas.loc[(validas.sala_id == s) & (validas.dia == d)]


from collections import Counter


def barrer(pares):
    cambios = Counter()
    for a, b in pares:
        cambios[a] += 1
        cambios[b] -= 1
    nivel = ocupados = conflicto = pico = anterior = 0
    for minuto in sorted(cambios):
        tramo = minuto - anterior
        ocupados += tramo * (nivel > 0)
        conflicto += tramo * (nivel > 1)
        nivel += cambios[minuto]
        assert nivel >= 0
        pico = max(pico, nivel)
        anterior = minuto
    assert nivel == 0
    return ocupados, conflicto, pico, cambios


assert barrer([(1, 5), (5, 9)])[:3] == (8, 0, 1)
filas = []
for s, d, a, b, g in recorrer():
    pares = list(zip(g.a, g.b))
    oc, co, pico, cambios = barrer(pares)
    assert barrer(reversed(pares))[:3] == (oc, co, pico)
    filas.append([100 * s + d, oc, co, pico])
resultado = pd.DataFrame(filas, columns=["id_ta", "ocupados", "conflicto", "pico"])
print(resultado.sort_values("id_ta").to_csv(index=False), end="")
# Para trazar el pico en Jupyter con matplotlib:
# g=validas.query("sala_id==6 and dia==12")
# serie=pd.Series(barrer(zip(g.a,g.b))[3]).sort_index().cumsum()
# serie.plot(drawstyle="steps-post",xlabel="Minuto",ylabel="Reservas")

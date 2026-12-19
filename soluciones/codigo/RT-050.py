from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_03"

t = pd.read_csv(datos / "turnos.csv").set_index("id_turno", verify_integrity=True)
p = pd.read_csv(datos / "paradas.csv")
assert p.id_turno.isin(t.index).all()


def duracion(pares):
    fin = total = 0
    for a, z in sorted(pares):
        a, z = max(a, 0), min(z, 480)
        if z > max(a, fin):
            total += z - max(a, fin)
            fin = z
    return total


def tiempos(avisos):
    valores = {k: duracion(zip(g.inicio_min, g.fin_min))
               for k, g in avisos.groupby("id_turno")}
    return pd.Series(valores, dtype=int).reindex(t.index, fill_value=0)


assert duracion([(-5, 5), (0, 20), (2, 7), (20, 25), (479, 510)]) == 26
assert duracion([]) == duracion([(-20, -2)]) == 0
t["minutos"] = tiempos(p)
t["disp"] = 480 - t.minutos
t["sin"] = t.minutos.eq(0).astype(int)
assert t.minutos.between(0, 480).all()
print(t.groupby("maquina")[["minutos", "disp", "sin"]].sum().to_csv(), end="")

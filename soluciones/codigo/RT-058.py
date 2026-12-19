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


original = tiempos(p)
resultado = []
for motivo in sorted(p.motivo.unique()):
    solo = tiempos(p[p.motivo == motivo])
    sin = tiempos(p[p.motivo != motivo])
    exclusivos = original - sin
    assert (exclusivos.between(0, solo)).all()
    resultado.append((motivo, solo.sum(), exclusivos.sum()))
print(pd.DataFrame(resultado, columns=["motivo", "cubiertos", "exclusivos"]).to_csv(index=False), end="")

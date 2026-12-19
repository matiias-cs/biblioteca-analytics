from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_04"

m = pd.read_csv(datos / "matriculas.csv")
i = pd.read_csv(datos / "intentos.csv")
assert m.id_matricula.is_unique and i.id_intento.is_unique
assert i.id_matricula.isin(m.id_matricula).all()
v = i.loc[(i.valido == 1) & i.minuto.between(0, 40319)].copy()
clave = ["id_matricula", "modulo"]
def lista(f, metodo):
    orden = f.sort_values(["minuto", "id_intento"])
    notas = orden.groupby(clave).nota.agg(metodo)
    aprobados = notas.ge(70).groupby(level=0).sum()
    return set(aprobados[aprobados == 4].index)


oficial = lista(v, "max")
for nombre, alternativa in [("Sin plazo", lista(i[i.valido == 1], "max")),
                            ("Ultima nota", lista(v, "last"))]:
    print(nombre, len(alternativa))
    print("Entran", sorted(alternativa-oficial))
    print("Salen", sorted(oficial-alternativa))
print("Oficial", len(oficial))

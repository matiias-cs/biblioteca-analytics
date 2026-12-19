from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_04"

m = pd.read_csv(datos / "matriculas.csv")
i = pd.read_csv(datos / "intentos.csv")
assert m.id_matricula.is_unique and i.id_intento.is_unique
assert i.id_matricula.isin(m.id_matricula).all()
v = i.loc[(i.valido == 1) & i.minuto.between(0, 40319)].copy()
clave = ["id_matricula", "modulo"]
def control(f):
    fuera = ~f.minuto.between(0, 40319)
    invalido = f.valido.ne(1)
    categoria = pd.Series("Admitido", index=f.index)
    categoria.loc[fuera] = "Tarde"
    categoria.loc[invalido] = "Invalido"
    return categoria


assert control(pd.DataFrame({"minuto": [0,40319,40320,40320], "valido": [1,1,1,0]})).tolist() == [
    "Admitido", "Admitido", "Tarde", "Invalido"]
assert i.minuto.ge(0).all() and i.valido.isin([0,1]).all()
etiquetas = control(i)
assert (etiquetas == "Admitido").equals((i.valido == 1) & (i.minuto < 40320))
print(etiquetas.value_counts().sort_index().rename_axis("estado").to_frame("filas").to_csv(), end="")

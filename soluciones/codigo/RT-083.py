from pathlib import Path
import pandas as pd

datos = Path(__file__).resolve().parents[2] / "datos" / "csv_04"

i = pd.read_csv(datos / "impactos.csv")
unicos = i[["persona", "canal"]].drop_duplicates()
cantidad = unicos.groupby("persona").size()
hist = cantidad.value_counts().sort_index().rename_axis("canales").to_frame("personas")
assert hist.personas.sum() == i.persona.nunique()
assert (hist.index * hist.personas).sum() == len(unicos)
redes = set(unicos.loc[unicos.canal == "Redes", "persona"])
video = set(unicos.loc[unicos.canal == "Video", "persona"])
print(hist.to_csv(), end="")
print("Solo se agrega al pasar de Redes a la unión:", len(video - redes))

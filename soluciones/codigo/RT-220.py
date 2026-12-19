import pandas as pd
from comun_10 import portico

_, v, sedes = portico()


u = v[v.estado == "Usada"].copy()
u["bloque"] = [range(i, i + d) for i, d in zip(u.inicio, u.duracion)]
conteos = (
    u.explode("bloque").groupby(["id_sede", "dia", "bloque"]).size().reset_index(name="n")
)


def episodios(tabla):
    x = tabla[tabla.n > tabla.aforo].sort_values(["id_sede", "dia", "bloque"]).copy()
    x["isla"] = x.bloque - x.groupby(["id_sede", "dia"]).cumcount()
    return x.groupby(["id_sede", "dia", "isla"]).size().reset_index(name="largo")


test = pd.DataFrame(
    {"id_sede": 4, "dia": 1, "bloque": [3, 4, 5], "n": [13, 12, 13], "aforo": 12}
)
assert len(episodios(test)) == 2
eventos = episodios(conteos.merge(sedes, on="id_sede", validate="many_to_one"))
res = eventos.groupby("id_sede").largo.agg(episodios="size", maximo="max", bloques="sum")
print(res.to_csv(), end="")

from comun_10 import portico

t, _, _ = portico()
d = t[t.dia == 16].copy()
copia = d.copy()
copia.loc[copia.folio == 357] = d[d.folio == 379].values
cambio = d.copy()
for actual, otro in [(357, 379), (379, 357)]:
    cambio.loc[cambio.folio == actual, "estado"] = d.loc[d.folio == otro, "estado"].item()
assert set(cambio.loc[cambio.estado != d.estado, "folio"]) == {357, 379}
print("version,filas,tarifa,claves,cobro,bloques")
for nombre, df in [("Original", d), ("Duplicada", copia), ("Intercambio", cambio)]:
    a = df[df.reglas == 0]
    cobro = (a.centimos * a.estado.map({"Usada": 2, "Ausente": 1, "Anulada": 0}) // 2).sum()
    bloques = a.loc[a.estado == "Usada", "duracion"].sum()
    print(nombre, len(df), df.centimos.sum(), df.folio.nunique(), cobro, bloques, sep=",")

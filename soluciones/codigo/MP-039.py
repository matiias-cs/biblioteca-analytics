from comun_10 import indicadores, simular

base = indicadores(simular())
opciones = {"Sin viaje": 0}
print("flor,vendidos,merma,cierre,aporte,neto")
for flor in base.index:
    delta = indicadores(simular(extra=(flor, 20))) - base
    assert delta.drop(flor).eq(0).all().all()
    r = delta.loc[flor]
    assert r.vendidos + r.merma + r.cierre == 12
    opciones[flor] = r.aporte - 65
    print(flor, *r.tolist(), opciones[flor], sep=",")
assert max(opciones, key=opciones.get) == "Lirio"

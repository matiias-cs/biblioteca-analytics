"""Genera los CSV simulados de la entrega 06 en una carpeta nueva. Python 3.10+."""
import csv
import sys
from pathlib import Path
from random import Random


def exportar(destino, nombre, columnas, filas):
    with (destino / (nombre + ".csv")).open("x", encoding="utf-8", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(columnas.split())
        out.writerows(filas)
    print(nombre, len(filas))


def festival(destino):
    r = Random(6066)
    padron, acciones, movimientos = [], [], []
    saldos = {}
    for i in range(1, 481):
        inicial = r.choice([0, 15, 25, 40, 60, 80])
        padron.append((i, ["General", "General", "General", "Preferente", "PaseDia"][i % 5], inicial))
        saldos[i] = inicial
        if i > 464:
            continue
        for _ in range(r.randint(2, 9)):
            acciones.append((r.randrange(0, 585), "compra", i))
    for _ in range(115):
        acciones.append((r.randrange(0, 590), "envio", r.randrange(1, 465)))

    def registrar(i, minuto, tipo, rubro, soles, ref=0):
        n = len(movimientos) + 1
        lote = 1 + minuto // 120 + int(r.random() < .17)
        movimientos.append((n, i, minuto, tipo, rubro, soles, ref, lote))
        saldos[i] += soles if tipo in ("Recarga", "Recibe", "Reembolso") else -soles
        assert saldos[i] >= 0
        return n

    for minuto, evento, i in sorted(acciones):
        if evento == "envio":
            otro = r.randrange(1, 465)
            if otro == i:
                otro = i % 464 + 1
            valor = r.choice([5, 10, 15, 20])
            if saldos[i] < valor:
                registrar(i, minuto, "Recarga", "Caja", 30)
            clave = registrar(i, minuto, "Envia", "Interno", valor)
            registrar(otro, minuto, "Recibe", "Interno", valor, clave)
        else:
            rubro = r.choice(["Comida", "Comida", "Bebida", "Bebida", "Recuerdo"])
            precio = r.choice({"Comida": [14, 22, 28], "Bebida": [6, 8, 12], "Recuerdo": [20, 35, 55]}[rubro])
            if saldos[i] < precio or r.random() < .09:
                registrar(i, minuto, "Recarga", "Caja", r.choice([60, 70, 80]))
            compra = registrar(i, minuto, "Compra", rubro, precio)
            if r.random() < {"Comida": .055, "Bebida": .026, "Recuerdo": .15}[rubro]:
                # La demora cambia la fecha del movimiento, sin afectar la validez del saldo.
                registrar(i, minuto+r.randint(1, 15), "Reembolso", rubro, precio, compra)
    # Una devolución futura no puede financiar antes de tiempo una compra.
    # Se reconstruye el saldo en orden contable y se añade una recarga de S/ 60 si hace falta.
    corregidos, claves = [], {}
    saldos = {p[0]: p[2] for p in padron}
    for n, i, minuto, tipo, rubro, soles, ref, lote in sorted(movimientos, key=lambda m: (m[2], m[0])):
        if tipo in ("Compra", "Envia") and saldos[i] < soles:
            corregidos.append((len(corregidos)+1, i, minuto, "Recarga", "Caja", 60, 0, 1+minuto//120))
            saldos[i] += 60
        saldos[i] += soles if tipo in ("Recarga", "Recibe", "Reembolso") else -soles
        assert saldos[i] >= 0
        claves[n] = len(corregidos) + 1
        corregidos.append((claves[n], i, minuto, tipo, rubro, soles, claves.get(ref, 0), lote))
    r.shuffle(corregidos)
    exportar(destino, "pulseras", "id_pulsera pase inicial", padron)
    exportar(destino, "movimientos", "id_mov id_pulsera minuto tipo rubro soles referencia lote", corregidos)


def alquiler(destino):
    r = Random(202606)
    equipos, reservas, planes = [], [], []
    for i in range(1, 13):
        familia = ["Camara", "Luz", "Audio"][(i-1)//4]
        falta, sobra = {"Camara": (22, 3), "Luz": (5, 8), "Audio": (11, 5)}[familia]
        equipos.append((i, familia, falta, sobra))
        for sede in ["Norte", "Centro", "Sur"]:
            base = r.randint(6, 26) + {"Norte": 4, "Centro": 12, "Sur": 0}[sede]
            for semana in range(1, 21):
                especial = int(semana in (4, 9, 13, 18))
                promedio = base + (13 if especial else 0) + semana//5
                real = max(0, round(promedio+r.gauss(0, 4)))
                if (semana+i*3+(0 if sede=="Sur" else 6)) % 37 == 0:
                    real = 0
                reservas.append((i, sede, semana, especial, real))
                for metodo in ["Eco", "Cima"]:
                    ajuste = (1 if familia=="Audio" else 0) if metodo=="Eco" else 4
                    if especial and metodo=="Eco":
                        ajuste -= 6
                    error = r.gauss(0, 3 if metodo=="Eco" else 4)
                    plan = max(0, round(promedio + ajuste + error))
                    planes.append((i, sede, semana, metodo, -7, max(0,plan+r.randint(-5, 5))))
                    if r.random() < .76:
                        planes.append((i, sede, semana, metodo, -1, plan))
                    if r.random() < (.23 if metodo=="Eco" else .72):
                        planes.append((i, sede, semana, metodo, 7, max(0,real+r.choice([-1, 0, 1]))))
    r.shuffle(planes)
    exportar(destino, "equipos", "id_equipo familia costo_falta costo_sobra", equipos)
    exportar(destino, "solicitudes", "id_equipo sede semana especial demanda", reservas)
    exportar(destino, "pronosticos", "id_equipo sede semana metodo desfase previsto", planes)


if __name__ == "__main__":
    carpeta = Path(sys.argv[1] if len(sys.argv) > 1 else "datos_nuevos_06")
    carpeta.mkdir(parents=True, exist_ok=False)
    festival(carpeta)
    alquiler(carpeta)

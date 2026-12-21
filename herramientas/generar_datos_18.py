"""Datos simulados para Ronda y Trazo. El generador usa solo la biblioteca estándar."""

import csv
import random
import sys
from pathlib import Path


def generar(base):
    rng = random.Random(1821)
    if base.exists() and any(base.iterdir()):
        raise FileExistsError("Elige una carpeta vacía para generar los CSV.")
    base.mkdir(parents=True, exist_ok=True)

    def guardar(nombre, campos, filas):
        copia = list(filas)
        rng.shuffle(copia)
        with (base / (nombre + ".csv")).open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(campos.split())
            w.writerows(copia)

    centros = [
        (1, "Surco", 235, 170),
        (2, "Rimac", 265, 200),
        (3, "Lince", 250, 150),
        (4, "Barranco", 245, 145),
        (5, "SanMiguel", 155, 140),
        (6, "Reserva", 50, 40),
    ]
    guardar("bases_ro", "base_id sede_ro inicial minimo", centros)
    guardar("cal_ro", "dia semana", [(d, 1 + (d - 1) // 7) for d in range(1, 22)])
    viajes = []
    recibos = []
    for dia in range(1, 22):
        if dia in (7, 14):
            continue
        for j in range(5 + dia % 4):
            orig, dest = rng.sample(range(1, 6), 2)
            n = len(viajes) + 1
            u = rng.randint(5, 20)
            if n == 1:
                orig, dest, u = 1, 2, 12
            viajes.append((n, dia, orig, dest, u, 240 + 35 * abs(dest - orig) + u * 8))
            partes = [(1, 7), (3, 5)] if n == 1 else [(dia + rng.randint(0, 3), u)]
            if n != 1 and n % 4 == 0:
                primero = rng.randint(1, u - 1)
                partes = [(dia + 1, primero), (dia + 3, u - primero)]
            for fecha, q in partes:
                recibos.append((len(recibos) + 1, n, fecha, q))
    guardar("viajes_ro", "viaje sale origen_ro destino_ro enviadas flete_cent", viajes)
    guardar("recibos_ro", "recibo viaje llega recibidas", recibos)
    conteos = []
    for d in [7, 14, 21]:
        for b, _, ini, _ in centros:
            teorico = ini - sum(q for _, f, o, _, q, _ in viajes if f <= d and o == b)
            teorico += sum(
                q for _, n, f, q in recibos if f <= d and viajes[n - 1][3] == b
            )
            ajuste = {
                (7, 2): -3,
                (7, 3): 3,
                (14, 4): -8,
                (21, 1): -2,
                (21, 4): -6,
                (21, 5): 4,
            }.get((d, b), 0)
            assert teorico >= 0
            conteos.append((b, d, teorico + ajuste))
    guardar("conteos_ro", "base_id dia fisico", conteos)
    # Se sortea la variante dentro del canal. Los pedidos se observan durante 14 días por persona.
    rng = random.Random(1817)
    personas = []
    pedidos = []
    canales = [("Web", 25), ("App", 40), ("Tienda", 15)]
    guardar("canales_tr", "canal_tr contacto_cent", canales)
    for j, (canal, _) in enumerate(canales):
        grupos = ["Control", "Cupon"] * 200
        rng.shuffle(grupos)
        for brazo in grupos:
            i = len(personas) + 1
            aplica = brazo == "Cupon"
            recibido = int(aplica and rng.random() < 0.88)
            personas.append((i, canal, brazo, recibido))
            prob = [0.30, 0.39, 0.20][j] + recibido * [0.18, 0.02, 0.12][j]
            if rng.random() >= prob:
                continue
            k = 1 + int(rng.random() < 0.28) + int(rng.random() < 0.06)
            dias = sorted(rng.sample(range(1, 15), k))
            for pos, d in enumerate(dias):
                bruto = rng.choice([2400, 3200, 4800, 6000, 7600, 9800])
                costo = bruto * rng.choice([40, 50, 55, 60, 65]) // 100
                canje = 600 if pos == 0 and recibido and rng.random() < 0.83 else 0
                pedidos.append((len(pedidos) + 1, i, d, bruto, costo, canje))
    guardar("personas_tr", "persona canal_tr brazo recibido", personas)
    guardar(
        "pedidos_tr", "pedido_tr persona dia bruto_cent costo_cent canje_cent", pedidos
    )


if __name__ == "__main__":
    generar(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("datos_nuevos_18"))

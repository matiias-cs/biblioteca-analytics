"""Tres negocios ficticios. Ejecútalo en un directorio nuevo para reproducir los CSV."""

import csv
import random
import sys
from pathlib import Path


def generar(base):
    base.mkdir(parents=True, exist_ok=True)
    rng = random.Random(1703)

    def guarda(nombre, campos, filas):
        filas = list(filas)
        rng.shuffle(filas)
        with (base / (nombre + ".csv")).open("w", newline="", encoding="utf8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(campos.split())
            w.writerows(filas)

    activos = [
        ("Pedidos", "Lago", "Comercial", 5),
        ("Costos", "Lago", "Compras", 12),
        ("Stock", "Lago", "Almacen", 6),
        ("Ventas", "SQL", "Comercial", 9),
        ("CostoDia", "SQL", "Compras", 4),
        ("Saldos", "SQL", "Almacen", 7),
        ("Margen", "SQL", "Finanzas", 8),
        ("Rotacion", "SQL", "Almacen", 3),
        ("TabVentas", "BI", "Comercial", 5),
        ("TabMargen", "BI", "Finanzas", 6),
        ("TabStock", "BI", "Almacen", 3),
        ("Resumen", "BI", "Direccion", 4),
    ]
    arcos = [
        (1, 4),
        (2, 5),
        (3, 6),
        (4, 7),
        (5, 7),
        (4, 8),
        (6, 8),
        (4, 9),
        (4, 10),
        (7, 10),
        (8, 11),
        (6, 11),
        (7, 12),
        (8, 12),
        (4, 12),
    ]
    guarda(
        "activos_am",
        "nodo activo capa equipo demora",
        ((i, *a) for i, a in enumerate(activos, 1)),
    )
    guarda("arcos_am", "padre_am hijo_am", arcos)
    fallos = {
        2: [2],
        3: [4, 6],
        5: [1, 2],
        6: [8],
        8: [3, 10],
        9: [5],
        10: [2, 3],
        12: [4],
        13: [7, 8],
        14: [2, 6],
    }
    guarda(
        "pruebas_am",
        "dia nodo falla",
        (
            (d, i, int(i in fallos.get(d, [])))
            for d in range(1, 15)
            for i in range(1, 13)
        ),
    )
    ventas = []
    for d in range(1, 15):
        for j in range(165 + d * 7):
            zona = rng.choice(["Norte", "Centro", "Sur"])
            prod = rng.randint(1, 5)
            cant = rng.randint(2, 25)
            precio = [120, 185, 300, 420, 540][prod - 1]
            costo = [62, 121, 183, 272, 382][prod - 1] + d % 4 * 4
            descuento = rng.choice([0, 0, 10, 20, 35, 50]) * cant
            ventas.append(
                (len(ventas) + 1, d, zona, prod, cant, precio * cant, descuento, costo)
            )
    guarda(
        "ventas_am",
        "linea_am dia zona_am producto_am unidades bruto_cent dto_cent unit_cent",
        ventas,
    )
    tarifas = [60, 72, 90, 96, 102, 120]
    guarda(
        "salas_ta",
        "sala_id nombre_ta soles_hora",
        [
            (i, n, tarifas[i - 1])
            for i, n in enumerate(
                ["Bajo", "Bongo", "Flauta", "Piano", "Canto", "Bateria"], 1
            )
        ],
    )
    turnos = []
    reservas = []
    for s in range(1, 7):
        for d in range(1, 15):
            ap = 480 + 30 * ((d + s) % 3)
            cierre = ap + 480 + 60 * (d % 7 in [6, 0])
            if (s, d) in [(2, 5), (3, 11), (6, 13), (4, 14)]:
                cierre = ap
            turnos.append((s, d, ap, cierre))
            if ap == cierre or (s, d) in [(5, 4), (1, 10)]:
                continue
            for j in range(rng.randint(4, 10)):
                t = ap + rng.randrange(-2, (cierre - ap) // 10) * 10
                fin = t + rng.choice([30, 40, 60, 60, 80, 90, 120])
                reservas.append(
                    (len(reservas) + 1, s, d, t, fin, int(rng.random() >= 0.16))
                )
    # Casos de contención, extremos adyacentes, local cerrado y fuera de horario.
    for s, d, a, b in [
        (1, 10, 540, 730),
        (1, 10, 560, 590),
        (1, 10, 610, 680),
        (1, 10, 730, 750),
        (2, 5, 600, 690),
        (4, 4, 300, 380),
        (4, 4, 1160, 1180),
    ]:
        reservas.append((len(reservas) + 1, s, d, a, b, 1))
    guarda("turnos_ta", "sala_id dia abre cierra", turnos)
    guarda("reservas_ta", "reserva_id sala_id dia inicio_ta fin_ta vigente", reservas)
    guarda("idiomas_li", "idioma omision", [("ES", 18), ("PT", 30), ("EN", 12)])
    clips = []
    for d in range(1, 21):
        for _ in range(100):
            idioma = rng.choice(
                ["ES", "ES", "PT", "EN"] if d <= 10 else ["ES", "PT", "PT", "EN"]
            )
            puntaje = rng.choices(
                range(0, 101, 5), weights=[24 - i for i in range(21)]
            )[0]
            prob = (
                (puntaje / 100) ** 3 * 0.86
                + 0.014
                + (0.18 if idioma == "PT" and d > 10 else 0)
            )
            clips.append((len(clips) + 1, d, idioma, puntaje, int(rng.random() < prob)))
    guarda("clips_li", "clip_id dia idioma puntaje defecto", clips)


if __name__ == "__main__":
    generar(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("datos_nuevos_17"))

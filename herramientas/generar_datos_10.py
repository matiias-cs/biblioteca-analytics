"""Fixtures reproducibles del grupo 10. Ejecutar en una carpeta nueva o vacía."""

import csv
import random
import sys
from pathlib import Path


def guardar(destino, nombre, columnas, filas, rng):
    copia = list(filas)
    rng.shuffle(copia)
    with (destino / (nombre + ".csv")).open("w", encoding="utf8", newline="") as salida:
        writer = csv.writer(salida, lineterminator="\n")
        writer.writerow(columnas.split())
        writer.writerows(copia)


def portico(destino):
    rng = random.Random(100501)
    sedes = [(1, "Olivo", 15), (2, "Nube", 13), (3, "Piedra", 19), (4, "Viento", 12)]
    guardar(destino, "espacios", "id_sede nombre aforo", sedes, rng)
    a, b, control = [], [], []
    for dia in range(1, 29):
        version = 1 if dia <= 14 else 2
        base = a if version == 1 else b
        inicio = len(base)
        total = 0
        for sede, _, _ in sedes:
            n = rng.randint(48, 68) + (6 if dia > 14 else 0)
            if dia % 7 in (0, 6):
                n = n // 2
            for _ in range(n):
                k = len(base) + 1
                dur = rng.choice([1, 1, 2, 2, 2, 3, 4, 5])
                t = rng.randrange(17 - dur)
                if rng.random() < 0.27:
                    t = rng.randint(5, 8)
                estado = rng.choices(["Usada", "Anulada", "Ausente"], weights=[78, 12, 10])[0]
                cents = (3 + sede) * dur * 100 + (rng.choice([0, 50]) if version == 2 else 0)
                # Las anomalías se mantienen en el archivo para el ejercicio de calidad.
                if k % 79 == 0:
                    sede_real = 99
                else:
                    sede_real = sede
                if k % 113 == 0:
                    estado = "Pendiente"
                if k % 151 == 0:
                    dur = 0
                if k % 181 == 0:
                    t, dur = 15, 3
                if k % 223 == 0:
                    cents = -100
                if k % 307 == 0:
                    sede_real, estado = 99, "Pendiente"
                total += cents
                if version == 1:
                    a.append((k, dia, sede_real, 30 * t, 30 * dur, cents // 100, estado))
                else:
                    cod = {
                        "Usada": "OK",
                        "Anulada": "X",
                        "Ausente": "F",
                        "Pendiente": "P",
                    }[estado]
                    b.append(
                        (
                            k,
                            dia,
                            sede_real,
                            t,
                            dur,
                            cents,
                            cod,
                            rng.choice(["App", "Web", "Web", "Mostrador"]),
                        )
                    )
        control.append((dia, version, len(base) - inicio, total))
    guardar(destino, "agenda_v1", "folio dia id_sede desde_min minutos soles estado", a, rng)
    guardar(
        destino,
        "agenda_v2",
        "codigo dia oficina inicio_bloque bloques centimos situacion canal",
        b,
        rng,
    )
    guardar(destino, "remesas", "dia formato filas total_cent", control, rng)


def brote(destino):
    rng = random.Random(100502)
    catalogo = [("Rosa", 11, 6), ("Lirio", 17, 9), ("Clavel", 7, 3), ("Iris", 15, 8)]
    guardar(destino, "ramos", "flor precio costo", catalogo, rng)
    lotes = []
    demanda = []
    for i, (flor, _, _) in enumerate(catalogo):
        stock = []
        for dia in range(1, 29):
            for _ in range(rng.choice([0, 1, 1, 1, 1, 2])):
                uds = rng.randint(10, 26)
                vence = dia + rng.choice([0, 1, 2, 2, 3, 4])
                lote = len(lotes) + 1
                lotes.append((lote, flor, dia, vence, uds))
                stock.append([vence, lote, uds])
            pedidos = rng.randint(8, 19) + i + (7 if dia % 7 in (6, 0) else 0)
            faltan = pedidos
            stock.sort()
            for item in stock:
                atender = min(faltan, item[2])
                faltan -= atender
                item[2] -= atender
            merma = sum(t[2] for t in stock if t[0] == dia)
            stock = [t for t in stock if t[0] > dia and t[2]]
            saldo = sum(t[2] for t in stock)
            demanda.append((flor, dia, pedidos, pedidos - faltan, merma, saldo))
    guardar(
        destino,
        "partidas_flor",
        "lote_flor flor llegada_dia vence unidades",
        lotes,
        rng,
    )
    guardar(
        destino,
        "pedidos_flor",
        "flor dia solicitados vendidos merma saldo",
        demanda,
        rng,
    )


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Indica una carpeta nueva o vacía.")
    destino = Path(sys.argv[1])
    destino.mkdir(parents=True, exist_ok=True)
    if any(destino.iterdir()):
        sys.exit("Esta carpeta ya contiene archivos. Elige otra para protegerlos.")
    portico(destino)
    brote(destino)
    print("Siete archivos de práctica generados.")

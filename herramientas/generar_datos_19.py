"""Crea los nueve CSV de la entrega final. Solo requiere Python 3.10 o posterior."""

import csv
from pathlib import Path
from random import Random
from sys import argv


def generar(carpeta):
    if carpeta.exists() and any(carpeta.iterdir()):
        raise FileExistsError("Elige un directorio vacío.")
    carpeta.mkdir(parents=True, exist_ok=True)
    gen = Random(1907)

    def tabla(nombre, columnas, filas):
        gen.shuffle(filas)
        with (carpeta / (nombre + ".csv")).open("w", encoding="utf-8", newline="") as f:
            escritor = csv.writer(f, lineterminator="\n")
            escritor.writerow(columnas.split())
            escritor.writerows(filas)

    clientes = [
        (
            i,
            1 + (i - 1) % 4,
            1 + ((i - 1) // 4) % 3,
            gen.choice([1800, 2500, 3400, 4500]),
        )
        for i in range(1, 97)
    ]
    facturas, abonos = [], []
    pago = 0
    for doc in range(1, 541):
        socio = gen.randint(1, 92)
        emision = gen.randint(1, 90)
        vence = emision + gen.choice([7, 15, 30])
        importe = 10 * gen.randint(15, 220)
        disputa = int(gen.random() < 0.08)
        facturas.append((doc, socio, emision, vence, importe, disputa))
        if gen.random() < 0.15 + 0.11 * (socio % 4 == 0):
            continue
        piezas = (
            [importe] if gen.random() < 0.52 else [importe // 2, importe - importe // 2]
        )
        for j, monto in enumerate(piezas):
            if j and gen.random() < 0.21:
                continue
            dia = emision + gen.randint(0, 28) + j * gen.randint(3, 15)
            pago += 1
            if pago % 13 == 0:
                abonos.append((pago, 1, doc, dia, monto + 70, 1))
                abonos.append((pago, 2, doc, dia, monto, 1))
            elif pago % 19 == 0:
                abonos.extend(
                    [(pago, 1, doc, dia, monto, 1), (pago, 2, doc, dia, monto, 0)]
                )
            else:
                abonos.append((pago, 1, doc, dia, monto, 1))
            if pago % 17 == 0:
                abonos.append(abonos[-1])
    for i in range(1, 10):
        abonos.append(
            (pago + i, 1, 800 + i if i < 5 else i, 10 + i, 100 if i < 5 else -50, 1)
        )
    # Algunas segundas revisiones llegan uno o más lotes después.
    for a, b in [(14, 228), (22, 386), (450, 687)]:
        abonos[a - 1], abonos[b - 1] = abonos[b - 1], abonos[a - 1]
    filas = [(i, *fila) for i, fila in enumerate(abonos, 1)]
    tabla("socios_da", "socio zona_da clase_da limite", clientes)
    tabla("facturas_da", "doc socio emision vence importe disputa", facturas)
    tabla("remesas_da", "fila_da abono revision_da doc dia monto vigente", filas)

    ultima = {}
    for abono, rev, doc, dia, monto, vigente in abonos:
        if abono not in ultima or ultima[abono][0] < rev:
            ultima[abono] = (rev, doc, dia, monto, vigente)
    limpios = [
        (a, d, t, m)
        for a, (_, d, t, m, v) in ultima.items()
        if d <= 540 and v and m > 0
    ]
    tabla("pagos_da", "abono doc dia monto", limpios)

    cuentas, meses = [], []
    for i in range(1, 241):
        canal = 1 + (i - 1) % 3
        alta = gen.choice([1, 1, 1, 2, 2, 3, 4, 5, 6, 7, 8])
        cac = gen.randint(3, 12) * 10 + canal * 35
        cuentas.append((i, canal, alta, cac))
        asientos = gen.randint(1, 6)
        for m in range(alta, 9):
            if m != alta:
                p = gen.random()
                if asientos == 0:
                    asientos = gen.randint(1, 4) if p < 0.16 else 0
                elif p < 0.03 + 0.028 * canal:
                    asientos = 0
                elif p < 0.28:
                    asientos += gen.randint(1, 3)
                elif p < 0.44:
                    asientos = max(asientos - 2, 1)
            casos = gen.randint(0, 3) + int(canal == 3) if asientos else 0
            activos = gen.randint(0, asientos) if asientos else 0
            meses.append((i, m, asientos, activos, casos))
    tabla("cuentas_co", "cuenta canal_co alta cac", cuentas)
    tabla("meses_co", "cuenta mes plazas activas consultas", meses)

    locales = [(1, 90, 320), (2, 120, 450), (3, 100, 365), (4, 135, 470), (5, 105, 410)]
    platos = [(1, 12, 6, 3), (2, 18, 10, 4), (3, 22, 14, 5), (4, 16, 7, 2)]
    cocina = []
    for dia in range(1, 29):
        for local, cupo, fijo in locales:
            for plato, precio, coste, rescate in platos:
                oferta = int(gen.random() < 0.19)
                demanda = max(
                    2,
                    gen.randint(8, 27)
                    + plato
                    + local
                    + 6 * oferta
                    + 7 * (dia % 7 in [0, 6])
                    - 4 * (local == 1),
                )
                hechas = max(
                    2,
                    round(cupo / 4)
                    + gen.randint(-9, 5)
                    + 3 * (plato == 3)
                    - 5 * (plato == 4),
                )
                devueltas = gen.choices([0, 1, 2, 3], [70, 20, 8, 2])[0]
                devueltas = min(devueltas, min(hechas, demanda))
                cocina.append((dia, local, plato, oferta, demanda, hechas, devueltas))
    tabla("locales_ba", "local_ba cupo fijo", locales)
    tabla("platos_ba", "plato precio coste rescate", platos)
    tabla("cocina_ba", "dia local_ba plato oferta demanda hechas devueltas", cocina)


if __name__ == "__main__":
    generar(Path(argv[1]) if len(argv) > 1 else Path("datos_nuevos_19"))

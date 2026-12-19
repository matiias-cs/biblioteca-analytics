"""Regenera el grupo 11 en un directorio nuevo o vacío con la biblioteca estándar."""

import csv
import random
import sys
from pathlib import Path


def guardar(base, nombre, campos, filas):
    with (base / (nombre + ".csv")).open("w", encoding="utf8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(campos.split())
        w.writerows(filas)


def relevo(base):
    rng = random.Random(112035)
    destinos = [
        (1, "Feria", "Norte", 4, 12),
        (2, "Jardin", "Norte", 6, 14),
        (3, "Puente", "Centro", 3, 10),
        (4, "Alameda", "Centro", 4, 15),
        (5, "Mercado", "Sur", 5, 9),
        (6, "Puerto", "Sur", 7, 18),
    ]
    guardar(base, "destinos", "id_destino nombre zona plazo garantia", destinos)
    giros = []
    ret = []
    for dia in range(1, 29):
        for dest, _, _, plazo, _ in destinos:
            for j in range(rng.randint(5, 11)):
                giro = len(giros) + 1
                unidades = rng.randint(5, 36)
                giros.append((giro, dest, dia, unidades))
                if rng.random() < 0.045:
                    continue
                total = unidades if rng.random() > 0.15 else rng.randint(1, unidades - 1)
                primero = total
                if total > 1 and rng.random() < 0.39:
                    primero = rng.randint(1, total - 1)
                demora = rng.choice([-3, -2, -1, -1, 0, 0, 1, 2, 3, 4])
                if dest == 3:
                    demora += 1
                f = dia + max(1, plazo + demora)
                for fecha, u in [(f, primero), (f + rng.randint(1, 4), total - primero)]:
                    if u and fecha <= 28:
                        rotas = sum(
                            rng.random() < (0.09 if dest == 5 else 0.035) for _ in range(u)
                        )
                        ret.append((len(ret) + 1, giro, fecha, u - rotas, rotas))
    rng.shuffle(giros)
    rng.shuffle(ret)
    guardar(base, "giros", "id_giro id_destino dia_salida enviadas", giros)
    guardar(base, "retornos", "id_retorno id_giro dia_regreso aptas rotas", ret)
    controles = []
    for sem in range(1, 5):
        grupo = [x for x in ret if (x[2] - 1) // 7 + 1 == sem]
        controles.append(
            (
                sem,
                f"semana={sem:02}",
                len(grupo),
                sum(x[3] for x in grupo),
                sum(x[4] for x in grupo),
            )
        )
    guardar(base, "control_lago", "semana carpeta filas aptas rotas", controles)
    registros = []
    for corrida, durs in [
        ("A", [12, 34, 27, 30]),
        ("B", [11, 23, 33, 32]),
        ("C", [10, 25, 26, 27]),
    ]:
        for (w, _, num, _, _), seg in zip(controles, durs):
            leidas = copiadas = num
            estado = "Correcta"
            if corrida == "A" and w == 2:
                copiadas = num - 7
                estado = "Fallo"
            if corrida == "B" and w == 3:
                leidas = copiadas = num - 1
            registros.append((corrida, w, leidas, copiadas, seg, estado))
    guardar(base, "copias", "corrida semana leidas copiadas segundos estado", registros)


def trama(base):
    rng = random.Random(110601)
    lineas = [
        (1, "Afiche", 2, 9, 64, 41),
        (2, "Libro", 5, 25, 185, 114),
        (3, "Postal", 1, 6, 45, 29),
        (4, "Lienzo", 4, 15, 123, 70),
    ]
    guardar(base, "impresos", "linea nombre plazo penalidad", [t[:4] for t in lineas])
    cot = []
    ventas = []
    for dia in range(1, 43):
        for n in range(rng.randint(43, 71)):
            ident = len(cot) + 1
            cod, _, plazo, _, precio, costo = rng.choice(lineas)
            canal = rng.choice(["Web", "Web", "Tienda", "Correo"])
            grupo = rng.choice(["Base", "Vale"])
            precio += rng.randint(-3, 11)
            costo += rng.randint(-4, 4)
            cot.append((ident, dia, canal, cod, precio, costo, grupo))
            tasa = [0.56, 0.40, 0.50, 0.36][cod - 1] + (0.1 if canal == "Tienda" else 0)
            if grupo == "Vale":
                tasa += [0.11, 0.14, 0.18, 0.17][cod - 1]
            if rng.random() < tasa:
                acepta = dia + rng.choice([0, 0, 1, 1, 1, 2, 2, 3, 4, 5])
                despacho = acepta + max(0, plazo + rng.choice([-2, -1, -1, 0, 0, 0, 1, 2, 3]))
                if acepta <= 42:
                    ventas.append((ident, acepta, despacho if despacho <= 42 else 0))
    rng.shuffle(cot)
    rng.shuffle(ventas)
    guardar(base, "cotiza", "id_cot dia canal linea lista costo grupo", cot)
    guardar(base, "confirmadas", "id_cot acepta despacho", ventas)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Indica una carpeta de salida nueva o vacía.")
    destino = Path(sys.argv[1])
    destino.mkdir(parents=True, exist_ok=True)
    if any(destino.iterdir()):
        sys.exit("Utiliza una carpeta vacía para proteger el trabajo anterior.")
    relevo(destino)
    trama(destino)

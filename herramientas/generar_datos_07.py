"""Construye los seis CSV ficticios de la entrega 07 en una carpeta nueva."""

import csv
import random
import sys
from pathlib import Path


def guardar(carpeta, nombre, campos, filas):
    with (carpeta / (nombre + ".csv")).open("w", encoding="utf8", newline="") as destino:
        salida = csv.writer(destino, lineterminator="\n")
        salida.writerow(campos.split())
        salida.writerows(filas)


def voltio(carpeta):
    rng = random.Random(71213)
    precios = {"Ruta": (120, 96), "Plus": (60, 82), "Club": (0, 74)}
    guardar(
        carpeta, "planes", "nivel fijo_cent kwh_cent", [(k, *v) for k, v in precios.items()]
    )
    historial, cargas = [], []
    for socio in range(1, 301):
        dias = sorted(rng.sample(range(5, 58), rng.choice([0, 0, 1, 1, 1, 2, 3])))
        nivel = rng.choice(list(precios))
        for inicio, fin in zip([1] + dias, dias + [61]):
            anterior = nivel
            if inicio != 1:
                nivel = rng.choice([n for n in precios if n != nivel])
            historial.append((socio, inicio, fin, nivel))
            for dia in range(inicio, fin):
                if rng.random() > (0.62 if dia == inicio and dia > 1 else 0.20):
                    continue
                for _ in range(1 + int(rng.random() < 0.06)):
                    lugar = rng.choice(["Oeste", "Oeste", "Centro", "Sur", "Norte"])
                    kwh = rng.randint(4, 48)
                    aplicado = anterior if dia == inicio and rng.random() < 0.36 else nivel
                    fijo, variable = precios[aplicado]
                    factura = fijo + kwh * variable
                    if dia != inicio and rng.random() < (0.12 if lugar == "Sur" else 0.022):
                        factura += rng.choice([-80, -30, 30, 80, 120])
                    cargas.append((len(cargas) + 1, socio, dia, lugar, kwh, factura))
    rng.shuffle(cargas)
    rng.shuffle(historial)
    guardar(carpeta, "vigencias", "id_socio dia_inicio dia_fin nivel", historial)
    guardar(carpeta, "recargas", "id_sesion id_socio dia punto kwh cobrado_cent", cargas)


def lomos(carpeta):
    rng = random.Random(71214)
    catalogo = [
        (1, "Faro", 42, 29),
        (2, "Mareas", 36, 24),
        (3, "Delta", 53, 30),
        (4, "Selva", 40, 28),
        (5, "Lluvia", 27, 19),
        (6, "Tejado", 35, 29),
        (7, "Niebla", 47, 22),
        (8, "Bambu", 24, 18),
        (9, "Hielo", 30, 23),
        (10, "Sol", 48, 30),
        (11, "Mapa", 46, 25),
        (12, "Arena", 52, 42),
    ]
    guardar(carpeta, "libros", "id_libro titulo precio costo", catalogo)
    cestas, detalle = [], []
    for cesta in range(1, 2401):
        semana = (cesta - 1) // 200 + 1
        canal = rng.choice(["Web", "Tienda", "Tienda"])
        cestas.append((cesta, semana, canal))
        titulos = [
            rng.choices(range(1, 13), [30, 6, 12, 18, 4, 6, 8, 3, 4, 8, 1, 1])[0]
            for _ in range(rng.choice([1, 1, 1, 2, 2, 3, 4]))
        ]
        if 1 in titulos and rng.random() < 0.37:
            titulos.append(2)
        if 4 in titulos and rng.random() < (0.56 if canal == "Web" else 0.16):
            titulos.append(5)
        if 11 in titulos and rng.random() < 0.72:
            titulos.append(12)
        if 7 in titulos and semana <= 8 and rng.random() < 0.50:
            titulos.append(8)
        for pos, libro in enumerate(titulos, 1):
            unidades = rng.choice([1, 1, 1, 1, 1, 2, 3])
            devueltas = sum(
                rng.random() < (0.27 if libro == 2 else 0.095) for _ in range(unidades)
            )
            detalle.append((cesta, pos, libro, unidades, devueltas))
    rng.shuffle(detalle)
    guardar(carpeta, "cestas", "id_cesta semana canal", cestas)
    guardar(carpeta, "detalle", "id_cesta posicion id_libro unidades devueltas", detalle)


if __name__ == "__main__":
    raiz = Path(sys.argv[1] if len(sys.argv) > 1 else "datos_nuevos_07")
    raiz.mkdir(parents=True, exist_ok=False)
    voltio(raiz)
    lomos(raiz)

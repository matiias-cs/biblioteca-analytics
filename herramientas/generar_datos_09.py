"""Crea datos sintéticos para practicar cargas de cambios y experimentos por grupos."""

import csv
import random
import sys
from itertools import pairwise
from pathlib import Path


def escribir(raiz, nombre, columnas, filas, rng):
    filas = list(filas)
    rng.shuffle(filas)
    with (raiz / (nombre + ".csv")).open("w", encoding="utf-8", newline="") as salida:
        csvout = csv.writer(salida, lineterminator="\n")
        csvout.writerow(columnas.split())
        csvout.writerows(filas)


def espuma(raiz):
    rng = random.Random(9041)
    historial = []
    zonas = ["Centro", "Sur", "Norte"]
    for local in range(1, 10):
        cortes = {1: [16], 2: [11, 23], 4: [18], 5: [15], 8: [26]}.get(local, [])
        limites = [1] + cortes + [31]
        for i, (abre, cierra) in enumerate(pairwise(limites)):
            historial.append(
                (len(historial) + 1, local, abre, cierra, zonas[(local - 1 + i) % 3])
            )
    escribir(raiz, "zonas", "id_version id_local inicia fin_excl zona", historial, rng)

    def servicio():
        costo = rng.randint(9, 38)
        canal = rng.choice(["App", "Tienda", "Tienda"])
        return (
            rng.randint(1, 30),
            rng.randint(1, 9),
            costo + rng.randint(-3, 24),
            costo,
            canal,
        )

    campos = "id_ticket dia_servicio id_local importe costo canal"
    activos = {i: servicio() for i in range(1, 1201)}
    activos[1] = (16, 1, 39, 20, "App")
    escribir(raiz, "lavados", campos, [(i, *v) for i, v in activos.items()], rng)
    filas = []
    bitacora = []

    def emitir(lote, op, clave, v):
        evento = (len(bitacora) + 1, op, clave, *v)
        bitacora.append(evento)
        filas.append((len(filas) + 1, lote, *evento))
        if op == "D":
            del activos[clave]
        else:
            activos[clave] = v

    for lote in range(1, 5):
        primero = 1201 + (lote - 1) * 180
        for clave in range(primero, primero + 180):
            emitir(lote, "I", clave, servicio())
        cambios = rng.sample([i for i in activos if i != 1], 84)
        for i in cambios + ([1] if lote in [1, 3] else []) + cambios[:6]:
            dia, local, imp, costo, canal = activos[i]
            emitir(
                lote,
                "U",
                i,
                (dia, local, max(1, imp + rng.choice([-6, -3, 4, 7])), costo, canal),
            )
        for i in rng.sample([j for j in activos if j != 1], 15):
            emitir(lote, "D", i, activos[i])
        for evento in rng.sample(bitacora, 8 + 4 * lote):
            filas.append((len(filas) + 1, lote, *evento))
    escribir(raiz, "cambios", "id_fila lote secuencia op " + campos, filas, rng)


def candado(raiz):
    rng = random.Random(92341)
    partidas = []
    regresos = []

    def regreso(grupo, dia, estado):
        margen = rng.randint(32, 66) if estado == "Usada" else 0
        regresos.append((len(regresos) + 1, grupo, dia, estado, margen))

    for sala, exito, retorno, mejora in [
        ("Faro", 57, 20, 16),
        ("Templo", 36, 26, 3),
        ("Tren", 68, 31, -5),
    ]:
        for semana in range(1, 5):
            brazos = ["Base"] * 50 + ["Pista"] * 50
            rng.shuffle(brazos)
            for oferta in brazos:
                grupo = len(partidas) + 1
                tam = rng.randint(2, 6)
                habilidad = rng.randint(-25, 25)
                uso = int(oferta == "Pista" and rng.randrange(100) < 61 - habilidad)
                salio = int(rng.randrange(100) < exito + habilidad + uso * 24)
                mins = (
                    max(24, min(59, rng.randint(39, 61) - habilidad // 4 - uso * 4))
                    if salio
                    else 60
                )
                partidas.append((grupo, semana, sala, oferta, tam, uso, salio, mins))

                if (
                    rng.randrange(100)
                    < retorno + (mejora if oferta == "Pista" else 0) + habilidad // 3
                ):
                    regreso(grupo, rng.randint(1, 14), "Usada")
                    if rng.randrange(8) == 0:
                        regreso(grupo, rng.randint(1, 14), "Usada")
                if rng.randrange(4) == 0:
                    regreso(grupo, rng.randint(15, 28), "Usada")
                if rng.randrange(5) == 0:
                    regreso(grupo, rng.randint(1, 28), "Anulada")
    escribir(
        raiz,
        "partidas",
        "id_grupo semana sala oferta tamano uso salio minutos",
        partidas,
        rng,
    )
    escribir(
        raiz,
        "regresos",
        "id_reserva id_grupo dia_relativo estado margen",
        regresos,
        rng,
    )


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python herramientas/generar_datos_09.py carpeta_nueva")
    destino = Path(sys.argv[1])
    destino.mkdir(parents=True, exist_ok=True)
    if any(destino.iterdir()):
        sys.exit("Usa una carpeta vacía para conservar los datos previos.")
    espuma(destino)
    candado(destino)
    print("Se crearon cinco CSV en", destino)

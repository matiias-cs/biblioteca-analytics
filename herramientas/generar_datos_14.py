"""Datos simulados de Butaca y Estela. Se puede regenerar el conjunto sin red."""

import csv
import sys
from pathlib import Path
from random import Random


def generar(destino):
    destino.mkdir(exist_ok=True, parents=True)
    rng = Random(141007)

    def guardar(nombre, nombres, registros):
        filas = list(registros)
        rng.shuffle(filas)
        with (destino / f"{nombre}.csv").open(
            "w", newline="", encoding="utf-8"
        ) as archivo:
            salida = csv.writer(archivo, lineterminator="\n")
            salida.writerow(nombres.split())
            salida.writerows(filas)

    salas = [
        (1, "Coral", 48, 40500),
        (2, "Ambar", 72, 52500),
        (3, "Olivo", 96, 67400),
        (4, "Indigo", 120, 76600),
    ]
    guardar("salas_bu", "id_sala sala aforo fijo_cent", salas)
    funciones, movs = [], []
    for dia in range(1, 29):
        for s, _, aforo, _ in salas:
            for n, turno in enumerate(["Tarde", "Noche"]):
                pelicula = ["Arena", "Bruma", "Cobre"][(dia + s + n) % 3]
                f = len(funciones) + 1
                funciones.append((f, dia, s, turno, pelicula))
                # Algunas funciones programadas no vendieron ninguna entrada.
                if f in (16, 60, 141, 199):
                    continue
                ocupacion = (
                    0.33
                    + 0.17 * n
                    + 0.21 * (dia % 7 in (0, 6))
                    + 0.07 * (s == 1)
                    + 0.12 * (pelicula == "Arena")
                    - 0.07 * (pelicula == "Cobre")
                    + rng.uniform(-0.22, 0.25)
                )
                cantidad = max(1, min(aforo, round(ocupacion * aforo)))
                reparto = [0, 0, 0]
                for _ in range(cantidad):
                    reparto[rng.choices(range(3), weights=[35, 40, 25])[0]] += 1
                for (canal, precio, prob), boletos in zip(
                    [
                        ("App", 1350, 0.14),
                        ("Web", 1500, 0.08),
                        ("Taquilla", 1700, 0.02),
                    ],
                    reparto,
                ):
                    if not boletos:
                        continue
                    retraso = rng.choices([0, 1, 2], weights=[86, 10, 4])[0]
                    movs.append(
                        (
                            len(movs) + 1,
                            f,
                            dia + retraso,
                            canal,
                            "Venta",
                            boletos,
                            boletos * precio,
                        )
                    )
                    anuladas = sum(rng.random() < prob for _ in range(boletos))
                    if anuladas:
                        demora = max(
                            retraso,
                            rng.choices(
                                [0, 1, 2, 3, 4, 5, 6], weights=[18, 34, 24, 10, 7, 4, 3]
                            )[0],
                        )
                        movs.append(
                            (
                                len(movs) + 1,
                                f,
                                dia + demora,
                                canal,
                                "Reversa",
                                -anuladas,
                                -anuladas * precio,
                            )
                        )
    guardar("funciones_bu", "id_funcion dia id_sala turno pelicula", funciones)
    guardar(
        "mov_bu", "id_mov id_funcion dia_carga canal clase entradas importe_cent", movs
    )
    tiempos = []
    for pagina, visuales, peso in [
        ("Portada", 4, 80),
        ("Canales", 6, 125),
        ("Detalle", 9, 180),
    ]:
        for rep in range(1, 21):
            for modo in ("Import", "DirectQuery"):
                consultas = 0 if modo == "Import" else visuales + rng.randint(-1, 1)
                origen = (
                    0
                    if modo == "Import"
                    else consultas * rng.randint(65, 130)
                    + (1100 if rep in (7, 16) else 0)
                )
                dibujo = peso + rng.randrange(40, 175)
                edad = (rep * 13) % 90 if modo == "Import" else 0
                tiempos.append(
                    (
                        len(tiempos) + 1,
                        pagina,
                        modo,
                        rep,
                        dibujo,
                        origen,
                        consultas,
                        edad,
                    )
                )
    guardar(
        "medicion_bu",
        "id_prueba pagina modo repeticion visual_ms origen_ms consultas edad_min",
        tiempos,
    )

    planes = [("Base", 36, 13), ("Plus", 58, 19)]
    canales = [("Alianza", 42), ("Directo", 32), ("Redes", 64)]
    guardar("planes_es", "plan_es cuota_sol costo_sol", planes)
    guardar("canales_es", "origen cac_sol", canales)
    socios, bajas, uso = [], [], []
    for cohorte in range(1, 13):
        for origen, _ in canales:
            grupos = ["Guia"] * 20 + ["Control"] * 20
            rng.shuffle(grupos)
            for grupo in grupos:
                socio = len(socios) + 1
                plan = (
                    "Plus"
                    if rng.random() < 0.36 + 0.18 * (origen == "Alianza")
                    else "Base"
                )
                motivado = rng.random() < 0.47
                asistio = int(
                    grupo == "Guia" and rng.random() < (0.85 if motivado else 0.34)
                )
                socios.append((socio, cohorte, origen, plan, grupo, asistio))
                for mes in range(cohorte, 13):
                    edad = mes - cohorte + 1
                    sesiones = max(
                        0,
                        rng.randrange(-4, 9)
                        + 4 * motivado
                        + 2 * (plan == "Plus")
                        + asistio * (edad <= 3),
                    )
                    if sesiones:
                        uso.append((socio, mes, sesiones))
                    tasa = (
                        0.124
                        + 0.075 * (edad == 1)
                        + 0.055 * (origen == "Redes")
                        - 0.035 * (plan == "Plus")
                        - 0.067 * motivado
                        - 0.057 * asistio * (edad <= 3)
                    )
                    if rng.random() < tasa:
                        bajas.append(
                            (socio, mes, rng.choice(["Precio", "Tiempo", "Contenido"]))
                        )
                        break
    guardar("socios_es", "id_socio cohorte origen plan_es grupo asistio", socios)
    guardar("bajas_es", "id_socio mes_baja motivo", bajas)
    guardar("uso_es", "id_socio mes sesiones", uso)


if __name__ == "__main__":
    generar(Path(sys.argv[1] if len(sys.argv) > 1 else "datos_nuevos_14"))

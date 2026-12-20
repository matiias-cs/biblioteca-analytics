"""Genera los CSV de Muelle y Torno con una semilla fija y sin servicios externos."""

import csv
import sys
from pathlib import Path
from random import Random


def generar(destino):
    destino.mkdir(exist_ok=True, parents=True)
    azar = Random(130314)

    def guardar(nombre, campos, filas):
        copia = list(filas)
        azar.shuffle(copia)
        with (destino / (nombre + ".csv")).open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(campos.split())
            w.writerows(copia)

    rutas, bultos, peajes, contrato, intentos = [], [], [], [], []
    for dia in range(1, 29):
        lotes = {"Rutas": [], "Bultos": [], "Peajes": []}
        for j in range(12):
            viaje = len(rutas) + 1
            tramo = ["Norte", "Centro", "Sur"][j % 3]
            fijo = azar.randrange(5500, 12500)
            if viaje == 1:
                fijo = 7001
            rutas.append((viaje, dia, tramo, fijo))
            lotes["Rutas"].append(fijo)
            n = 0 if viaje % 29 == 0 else azar.randrange(2, 9)
            if viaje == 1:
                n = 3
            for k in range(n):
                kg = azar.randrange(1, 41) if viaje != 1 else 10
                importe = azar.randrange(1200, 4200)
                bultos.append(
                    (
                        len(bultos) + 1,
                        viaje,
                        azar.choice(["Azul", "Ocre", "Verde", "Rojo"]),
                        kg,
                        importe,
                    )
                )
                lotes["Bultos"].append(importe)
            for k in range(azar.randrange(4) if viaje != 1 else 0):
                importe = azar.choice([210, 300, 420, 550, 625])
                peajes.append((len(peajes) + 1, viaje, importe))
                lotes["Peajes"].append(importe)
        for num, (fuente, ls) in enumerate(lotes.items()):
            filas, total = len(ls), sum(ls)
            contrato.append((dia, fuente, filas, total))
            if (dia, fuente) in [(8, "Peajes"), (23, "Rutas")]:
                continue
            ini = azar.randint(1, 17) + num * 4
            fin = ini + azar.randint(8, 33)

            def ejecutar(i, t0, t1, estado, n, v, dia=dia, fuente=fuente):
                intentos.append((dia, fuente, i, t0, t1, estado, n, v))

            if (dia, fuente) in [
                (4, "Rutas"),
                (12, "Bultos"),
                (15, "Peajes"),
                (24, "Bultos"),
            ]:
                ejecutar(1, ini, fin, "OK", filas, total + 100)
                if dia != 15:
                    ejecutar(2, fin + 3, fin + 24, "OK", filas, total)
            elif (dia, fuente) in [
                (3, "Peajes"),
                (9, "Bultos"),
                (17, "Rutas"),
                (22, "Rutas"),
                (25, "Peajes"),
            ]:
                ejecutar(1, ini, fin, "Error", 0, 0)
                ejecutar(2, fin + 5, fin + 38, "OK", filas, total)
            elif (dia, fuente) in [(10, "Bultos"), (20, "Rutas"), (26, "Rutas")]:
                ejecutar(1, ini, fin, "OK", filas - 1, total - ls[-1])
                if dia != 26:
                    ejecutar(2, fin + 8, fin + 40, "OK", filas, total)
            elif (dia, fuente) in [(2, "Peajes"), (6, "Bultos"), (28, "Rutas")]:
                ejecutar(1, ini, fin, "OK", filas, total)
                ejecutar(2, fin + 6, fin + 21, "Error", 0, 0)
            else:
                if dia in (7, 14, 21) and num == 1:
                    fin = {7: 60, 14: 61, 21: 84}[dia]
                ejecutar(1, ini, fin, "OK", filas, total)
    guardar("recorridos", "id_ruta dia tramo fijo_cent", rutas)
    guardar("bultos", "id_bulto id_ruta cuenta_mu kg flete_cent", bultos)
    guardar("peajes", "id_peaje id_ruta peaje_cent", peajes)
    guardar("contrato_mu", "dia fuente filas total_cent", contrato)
    guardar(
        "intentos_mu",
        "dia fuente intento inicio_min fin_min estado leidas suma_cent",
        intentos,
    )
    talleres = [
        (1, "Lima", 260, 10),
        (2, "Piura", 220, 8),
        (3, "Cusco", 300, 12),
        (4, "Tacna", 240, 9),
    ]
    guardar("talleres", "id_taller ciudad perdida_sol prueba_sol", talleres)
    equipos, pruebas = [], []
    for semana in range(1, 7):
        for t, _, _, _ in talleres:
            altos = 20 * (1 + (semana + 2 * t) % 4)
            for riesgo, N, paso in [("Alto", altos, 2), ("Bajo", 200 - altos, 10)]:
                grupo = []
                for _ in range(N):
                    unidad = len(equipos) + 1
                    equipos.append(
                        (
                            unidad,
                            semana,
                            t,
                            riesgo,
                            azar.choice(["M1", "M1", "M2", "M3"]),
                        )
                    )
                    grupo.append(unidad)
                for unidad in azar.sample(grupo, N // paso):
                    prob = (0.23 if riesgo == "Alto" else 0.025) + [
                        0.0,
                        0.03,
                        0.09,
                        0.05,
                    ][t - 1]
                    falla = int(azar.random() < prob)
                    pruebas.append((unidad, falla, azar.randint(4, 14) + 7 * falla))
    guardar("unidades", "id_unidad semana id_taller riesgo modelo", equipos)
    guardar("inspecciones", "id_unidad falla duracion_min", pruebas)


if __name__ == "__main__":
    generar(Path(sys.argv[1] if len(sys.argv) > 1 else "datos_nuevos_13"))

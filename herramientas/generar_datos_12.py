"""Reproduce los siete CSV de Solana y EcoVoz usando solo la biblioteca estándar."""

import csv
import sys
from pathlib import Path
from random import Random


def generar(salida):
    salida.mkdir(exist_ok=True, parents=True)
    azar = Random(120612)

    def guardar(nombre, columnas, filas, mezclar=False):
        if mezclar:
            azar.shuffle(filas)
        with (salida / (nombre + ".csv")).open(
            "w", encoding="utf-8", newline=""
        ) as archivo:
            writer = csv.writer(archivo, lineterminator="\n")
            writer.writerow(columnas.split())
            writer.writerows(filas)

    plantas = [
        (
            p,
            ["Costa", "Sierra", "Selva"][(p - 1) % 3],
            52 + 5 * (p % 7),
            20 + 3 * (p % 5),
        )
        for p in range(1, 25)
    ]
    guardar("plantas", "id_planta zona cupo tarifa_cent", plantas)
    historial, catalogo = [], []

    def agregar(planta, dia, energia):
        n = len(historial) + 1
        historial.append(
            (
                n,
                lote,
                1 + (n - 1) // 7,
                planta,
                dia,
                "Valida" if energia else "Anulada",
                energia,
            )
        )

    for lote in range(1, 6):
        inf = len(historial)
        if lote < 5:
            for dia in range(7 * lote - 6, 7 * lote + 1):
                for p, _, cupo, _ in plantas:
                    kwh = azar.randint(12, 110)
                    if p == 3 and dia in range(9, 13):
                        kwh = 13
                    agregar(p, dia, kwh)
        if lote > 1:
            previas = azar.sample(
                [(p, d) for p in range(1, 25) for d in range(1, 7 * (lote - 1) + 1)],
                13 + 2 * lote,
            )
            for j, (p, d) in enumerate(previas):
                agregar(p, d, 0 if j % 4 == 0 else azar.randint(10, 106))
                if j in (0, 7, 12):
                    agregar(p, d, azar.randint(14, 90))
        if lote == 5:
            agregar(1, 1, 0)
            agregar(2, 1, 19)
            agregar(3, 1, 99)
            agregar(4, 1, 113)
        catalogo.append(
            (
                lote,
                inf + 1,
                len(historial),
                len(historial) - inf,
                sum(f[-1] for f in historial[inf:]),
            )
        )
    guardar(
        "registro_sol",
        "id_evento lote instante id_planta dia estado kwh",
        historial,
        True,
    )
    guardar("catalogo_sol", "lote desde_id hasta_id filas suma_kwh", catalogo)
    guardar(
        "accesos_sol",
        "perfil objeto accion requerido efectivo",
        [
            (rol, obj, accion, int(j in req), int(j in efect))
            for rol, req, efect in [
                ("Copia", [0, 1], [0, 2]),
                ("Proceso", [2, 3, 4], [2, 3, 4, 5]),
                ("Informe", [5], [2, 5]),
                ("Audita", [5, 6], [5]),
            ]
            for j, (obj, accion) in enumerate(
                [
                    ("Lago", "Leer"),
                    ("Entrada", "Insertar"),
                    ("Entrada", "Leer"),
                    ("Diario", "Escribir"),
                    ("Control", "Escribir"),
                    ("Resumen", "Leer"),
                    ("Control", "Leer"),
                ]
            )
        ],
    )
    solicitudes, contactos = [], []
    tipos = [("Simple", 6, 3), ("Compleja", 16, 9)]
    guardar("motivos", "motivo minutos_extra costo_sol", tipos)

    def evento(id_caso, minuto, actor):
        if minuto < 42 * 1440:
            contactos.append((len(contactos) + 1, id_caso, minuto, actor))

    for d in range(42):
        despues = d >= 21
        simples = 75 if despues else 25
        for j in range(100):
            id_caso = d * 100 + j + 1
            simple = j < simples
            minuto = d * 1440 + azar.randrange(1440)
            if id_caso == 4200:
                minuto = 60470
            canal = azar.choice(["Web", "App", "App", "Chat"])
            solicitudes.append(
                (id_caso, minuto, canal, "Simple" if simple else "Compleja")
            )
            if azar.random() < (0.025 if simple else 0.065) or id_caso == 4200:
                continue
            limite = (
                (0.85 if despues else 0.94) if simple else (0.44 if despues else 0.57)
            )
            espera = (
                azar.randint(1, 30) if azar.random() < limite else azar.randint(31, 178)
            )
            if id_caso == 1:
                espera = 30
            t = minuto + espera
            evento(id_caso, t, "Agente")
            if azar.random() < 0.19:
                evento(id_caso, t + azar.randint(1, 9), "Agente")
            if azar.random() < (0.19 if simple else 0.46):
                t += azar.choice(
                    [1440, azar.randrange(5, 2200), azar.randrange(5, 1500)]
                )
                evento(id_caso, t, "Cliente")
                if azar.random() < 0.25:
                    evento(id_caso, t + 3, "Cliente")
                evento(id_caso, t + azar.randrange(1, 235), "Agente")
    guardar("consultas", "id_caso inicio canal motivo", solicitudes, True)
    guardar("contactos", "id_contacto id_caso minuto actor", contactos, True)


if __name__ == "__main__":
    generar(Path(sys.argv[1] if len(sys.argv) > 1 else "datos_nuevos_12"))

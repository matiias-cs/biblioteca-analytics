"""Repara. Genera las dos fuentes operativas y el parte independiente de control."""

import csv
import random
import sys
from datetime import date
from pathlib import Path


def generar(carpeta):
    carpeta.mkdir(parents=True, exist_ok=True)
    rng = random.Random(16401)

    def guardar(nombre, columnas, filas):
        copia = list(filas)
        rng.shuffle(copia)
        with (carpeta / (nombre + "_rp.csv")).open(
            "w", newline="", encoding="utf-8"
        ) as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(columnas.split())
            writer.writerows(copia)

    sedes = [
        (i, f"T{i:02}", ciudad)
        for i, ciudad in enumerate(
            ["Lima", "Callao", "Cusco", "Trujillo", "Piura", "Arequipa", "Tacna"], 1
        )
    ]
    tipos = [
        ("DIAG", "DX"),
        ("PANTALLA", "LCD"),
        ("BATERIA", "BAT"),
        ("CONECTOR", "USB"),
    ]
    precios = []
    for servicio, (cent, minutos) in enumerate(
        [(4200, 45), (23800, 110), (12400, 75), (9500, 85)], 1
    ):
        for tramo in (0, 1):
            precios.append(
                (
                    2 * servicio - 1 + tramo,
                    servicio,
                    1 + 14 * tramo,
                    14 + 14 * tramo,
                    cent + tramo * servicio * 200,
                    minutos - 5 * tramo,
                )
            )
    guardar("sedes", "id_sucursal local_rp ciudad", sedes)
    guardar(
        "alias",
        "clave_rp id_servicio",
        [(a, i) for i, t in enumerate(tipos, 1) for a in t],
    )
    guardar(
        "precios",
        "id_tarifa id_servicio desde_dia hasta_dia tarifa_cent meta_min",
        precios,
    )
    guardar(
        "metas",
        "id_sucursal semana meta_ordenes",
        [
            (s, w, 17 + (s + w) % 6 if s < 7 else 5)
            for s in range(1, 8)
            for w in range(1, 5)
        ],
    )
    entradas = []
    vigentes = {}

    def crear(orden, rev, lote):
        dia = 7 * ((orden - 1) // 120) + rng.randint(1, 7)
        sede = rng.randint(1, 6)
        servicio = rng.randint(1, 4)
        estado = "ANULADA" if rng.random() < 0.07 else "OK"
        mins = rng.randint(18, 145)
        lugar = f"T{sede:02}"
        tipo = rng.choice(tipos[servicio - 1])
        fecha = date(2026, 5, dia).strftime(rng.choice(["%d/%m/%Y", "%Y-%m-%d"]))
        cantidad = str(mins)
        if rng.random() < 0.046:
            lugar = "T88"
            sede = None
        if rng.random() < 0.055:
            tipo = "OTROS"
            servicio = None
        if rng.random() < 0.05:
            fecha = rng.choice(["31/04/2026", "2026-05-29", "17/13/2026", ""])
            dia = None
        if rng.random() < 0.06:
            cantidad = rng.choice(["0", "-7", "NA", "", "601"])
            mins = None

        def ensuciar(x):
            return rng.choice([x, x.lower(), " " + x.lower() + " ", x + "  "])

        fila = (
            lote,
            orden,
            rev,
            ensuciar(lugar),
            ensuciar(tipo),
            fecha,
            cantidad,
            estado,
        )
        entradas.append(fila)
        vigentes[orden] = (dia, sede, servicio, mins, estado)
        return fila

    corregidas = set()
    for lote in range(1, 5):
        inicio = (lote - 1) * 120 + 1
        nuevas = list(range(inicio, inicio + 120))
        originales = [crear(i, 1, lote) for i in nuevas]
        revisadas = rng.sample(nuevas, 24 if lote == 1 else 12)
        if lote > 1:
            candidatas = [i for i in range(inicio - 120, inicio) if i not in corregidas]
            revisadas.extend(rng.sample(candidatas, 12))
        corregidas.update(revisadas)
        for i in revisadas:
            crear(i, 2, lote)
        # Se vuelven a entregar seis versiones originales al final de cada lote.
        # Algunas llegan después de su corrección.
        repetidas = [originales[i - inicio] for i in revisadas[:3]]
        repetidas.extend(
            rng.sample([x for x in originales if x[1] not in revisadas], 3)
        )
        entradas.extend(repetidas)
    guardar(
        "capturas",
        "evento lote orden rev sede_txt tipo_txt dia_txt min_txt estado_rp",
        [(i, *fila) for i, fila in enumerate(entradas, 1)],
    )
    partes, piezas, depositos = [], [], []
    for orden, (dia, sede, tipo, mins, estado) in vigentes.items():
        coste = 0
        for _ in range(rng.choice([0, 0, 1, 1, 1, 2, 2, 3])):
            valor = rng.randint(500, 3900)
            piezas.append((len(piezas) + 1, orden, valor))
            coste += valor
        if None in (dia, sede, tipo, mins) or estado != "OK":
            continue
        tarifa = precios[(tipo - 1) * 2 + int(dia > 14)]
        bruto = tarifa[4]
        partes.append(
            (
                orden,
                dia,
                (dia - 1) // 7 + 1,
                sede,
                tipo,
                tarifa[0],
                mins,
                bruto,
                coste,
                int(mins <= tarifa[5]),
            )
        )

        def abonar(monto, orden=orden):
            depositos.append((len(depositos) + 1, orden, monto))

        caso = orden % 13
        if caso == 0:
            continue
        if caso == 1:
            abonar(bruto // 2)
        elif caso == 2:
            abonar(bruto)
            abonar(-1000)
        elif caso == 3:
            abonar(bruto + 300)
        elif caso in (4, 5, 6):
            abonar(1500)
            abonar(bruto - 1500)
        else:
            abonar(bruto)
    guardar("piezas", "id_pieza orden pieza_cent", piezas)
    guardar("depositos", "id_abono orden abono_cent", depositos)
    guardar(
        "partes",
        "orden dia_serv semana id_sucursal id_servicio id_tarifa minutos bruto_cent coste_cent en_plazo",
        partes,
    )


if __name__ == "__main__":
    generar(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("datos_nuevos_16"))

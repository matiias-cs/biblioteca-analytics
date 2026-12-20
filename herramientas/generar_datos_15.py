"""Genera los siete CSV de Racimo y Pista y, si se indica, los lotes JSONL de Racimo."""

import csv
import json
import sys
from pathlib import Path
from random import Random


def generar(destino, entrada=None):
    destino.mkdir(parents=True, exist_ok=True)
    rng = Random(15032)

    def guardar(nombre, columnas, filas):
        copia = filas.copy()
        rng.shuffle(copia)
        with (destino / f"{nombre}.csv").open("w", newline="", encoding="utf8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(columnas.split())
            w.writerows(copia)

    fincas = [
        (i, ["Costa", "Valle", "Sierra"][(i - 1) // 4], 180 + 25 * (i % 4))
        for i in range(1, 13)
    ]
    tarifas = [("Italia", 410, 3200), ("RedGlobe", 335, 4500), ("Moscatel", 525, 2800)]
    envios, bandejas = [], []
    campos = "codigo variedad unidad lectura tara_g"
    lotes = {l: [] for l in range(1, 5)}
    for dia in range(1, 29):
        lote = (dia - 1) // 7 + 1
        for finca, zona, cargo in fincas:
            ident = (dia - 1) * 12 + finca
            envio = {"id_envio": ident, "dia": dia, "id_finca": finca, "lote": lote}
            envios.append(tuple(envio.values()))
            detalle = []
            n = 0 if ident in [19, 69, 105, 196, 231, 255, 328] else rng.randint(4, 10)
            for pos in range(1, n + 1):
                variedad, _precio, objetivo = rng.choice(tarifas)
                tara = rng.choice([90, 100, 110, 120])
                peso = objetivo + rng.randint(-280, 280) + (finca % 4 - 1) * 32
                if rng.random() < 0.037:
                    peso += rng.choice([-1600, 1800, 2600])
                if rng.random() < 0.014:
                    peso = -rng.choice([0, 10, 30])
                bruto = peso + tara
                unidad = rng.choice(["kg", "g", "g"])
                if rng.random() < 0.015:
                    unidad = "lb"
                lectura = (
                    str(bruto)
                    if unidad == "g"
                    else f"{bruto / (1000 if unidad == 'kg' else 454):.3f}"
                )
                if rng.random() < (0.18 if finca == 9 and lote == 3 else 0.022):
                    tara = None
                codigo = f"B{pos:02}"
                if pos > 1 and rng.random() < 0.023:
                    codigo = detalle[-1]["codigo"]
                fila = (codigo, variedad, unidad, lectura, tara)
                bandejas.append((ident, pos, *fila))
                detalle.append(dict(zip(campos.split(), fila)))
            lotes[lote].append(dict(**envio, bandejas=detalle))
    guardar("fincas_ra", "id_finca zona cargo_cent", fincas)
    guardar("tarifas_ra", "variedad precio_cent_kg objetivo_g", tarifas)
    guardar("envios_ra", "id_envio dia id_finca lote", envios)
    guardar("bandejas_ra", "id_envio posicion " + campos, bandejas)
    if entrada:
        for k, filas in lotes.items():
            carpeta = entrada / f"lote={k:02}"
            carpeta.mkdir(parents=True, exist_ok=True)
            with (carpeta / "envios.jsonl").open(
                "w", encoding="utf8", newline="\n"
            ) as f:
                for fila in filas:
                    print(json.dumps(fila, separators=(",", ":")), file=f)
    clubes, jornadas, avisos = [], [], []
    for par in range(1, 9):
        for piloto in (0, 1):
            club = 2 * par - piloto
            clubes.append(
                (club, par, "Piloto" if piloto else "Comparacion", 1400 + par * 125)
            )
            for dia in range(1, 85):
                semana = 1 + (dia - 1) // 7
                despues = semana >= 7
                promo = int(club == 15 and despues)
                capacidad = (
                    (18 + 5 * par + 8 * int(dia % 7 in (0, 6)))
                    if rng.random() > 0.024
                    else 0
                )
                reservas = (
                    round(capacidad * rng.uniform(0.51, 0.97))
                    if rng.random() > 0.017
                    else 0
                )
                riesgo = (
                    0.115 + par * 0.009 + 0.012 * piloto + 0.025 * (dia % 7 in (0, 6))
                )
                if despues:
                    riesgo -= 0.025
                    if piloto:
                        riesgo += [
                            -0.035,
                            -0.045,
                            0.018,
                            -0.024,
                            -0.03,
                            0.008,
                            -0.011,
                            -0.09,
                        ][par - 1]
                faltas = sum(rng.random() < riesgo for _ in range(reservas))
                jornadas.append((club, dia, capacidad, reservas, faltas, promo))
                if despues and piloto and reservas:
                    enviados = round(reservas * rng.uniform(0.83, 1))
                    entregados = round(
                        enviados * rng.uniform(0.62 if par == 3 else 0.85, 1)
                    )
                    avisos.append((club, dia, enviados, entregados))
    guardar("clubes_pi", "id_club par_id grupo margen_cent", clubes)
    guardar("jornadas_pi", "id_club dia cupos reservas ausencias promo", jornadas)
    guardar("avisos_pi", "id_club dia enviados entregados", avisos)


if __name__ == "__main__":
    generar(
        Path(sys.argv[1]) if len(sys.argv) > 1 else Path("datos_nuevos_15"),
        Path(sys.argv[2]) if len(sys.argv) > 2 else None,
    )

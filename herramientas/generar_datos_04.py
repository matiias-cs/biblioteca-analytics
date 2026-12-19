"""Crea los siete archivos de la entrega 04 en una carpeta nueva. Python 3.10+."""
import csv
import sys
from datetime import date, timedelta
from pathlib import Path
from random import Random


def generar(destino):
    r = Random(40726)

    def tabla(nombre, campos, filas):
        with (destino / (nombre + ".csv")).open("x", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(campos.split())
            w.writerows(filas)
        print(nombre, len(filas))

    inicio = date(2026, 11, 1)

    def fecha(dia):
        return inicio + timedelta(days=dia)

    oferta, estancias = [], []
    for sede, n, base, demanda in [("Costa", 50, 160, .74), ("Valle", 42, 120, .68), ("Sierra", 28, 220, .56)]:
        libres = {}
        for d in range(30):
            cierre = (sede, d) in {("Valle", 10), ("Sierra", 17)}
            bloqueos = n if cierre else r.randrange(0, 5)
            oferta.append((sede, fecha(d), n, bloqueos))
            libres[d] = n - bloqueos
        for d in range(-4, 30):
            if (sede, d) == ("Sierra", 18):
                continue
            festivo = fecha(d).weekday() >= 4
            objetivo = int(n * min(1, demanda + (.28 if festivo else -.09) + r.uniform(-.13, .14)))
            if (sede, d) in {("Valle", 5), ("Costa", 20)}:
                objetivo = n
            nuevas = max(0, objetivo - (n - libres[d])) if d >= 0 else int(n * .18)
            for posicion in range(nuevas + r.randint(1, 5)):
                canal = r.choices(["Directo", "Agencia", "Convenio"], [4, 4, 2])[0]
                hasta = d + r.choices([1, 2, 3, 4, 5], [3, 4, 2, 2, 1])[0]
                dias = range(max(0, d), min(30, hasta))
                if not dias:
                    continue
                estado = "Alojada"
                if r.random() < .12 or any(libres[j] == 0 for j in dias) or (d >= 0 and posicion >= nuevas):
                    estado = "Cancelada"
                if estado == "Alojada":
                    for j in dias:
                        libres[j] -= 1
                tarifa = base + (40 if festivo else 0) + r.choice([0, 20, 40]) - (20 if canal == "Convenio" else 0)
                estancias.append((len(estancias)+1, sede, fecha(d), fecha(hasta), canal, tarifa, estado))
    tabla("cupos", "sede fecha habitaciones bloqueadas", oferta)
    tabla("estancias", "id_estancia sede llegada salida canal tarifa estado", estancias)

    medios = [("Busqueda", 8800), ("Video", 6200), ("Redes", 7400), ("Audio", 900)]
    impactos, compras = [], []
    for persona in range(1, 1801):
        for _ in range(r.randrange(1, 7)):
            hora = r.randrange(0, 720)
            canal = r.choices(["Busqueda", "Video", "Redes"], [34, 30, 36])[0]
            impactos.append((len(impactos)+1, persona, hora, canal))
        for _ in range(r.choices([0, 1, 2, 3], [39, 38, 18, 5])[0]):
            h = r.randrange(72, 720)
            if r.random() < .57:
                lag = r.choice([0, 1, 3, 12, 24, 29, 48, 72, 73])
                # Si una impresión previa quedaría fuera del mes, simula una posterior a la compra.
                hora_asociada = h - lag if h >= lag else h + 1
                impactos.append((len(impactos)+1, persona, hora_asociada, r.choice(["Busqueda", "Redes", "Video"])))
                if r.random() < .18:
                    otro = "Redes" if impactos[-1][-1] != "Redes" else "Busqueda"
                    impactos.append((len(impactos)+1, persona, hora_asociada, otro))
            estado = "Devuelta" if r.random() < .11 else "Valida"
            importe = r.choice([30, 45, 80, 120, 180, 250])
            compras.append((len(compras)+1, persona, h, importe, estado))
    r.shuffle(impactos)
    r.shuffle(compras)
    tabla("medios", "canal inversion", medios)
    tabla("impactos", "id_impacto persona hora_impacto canal", impactos)
    tabla("compras", "id_compra persona hora_compra importe estado", compras)

    matriculas, intentos = [], []
    for i in range(1, 1501):
        grupo = r.choice(["Alfa", "Beta", "Gamma"])
        modo = r.choices(["EnVivo", "Grabado"], [3, 2])[0]
        matriculas.append((i, grupo, modo))
        if r.random() < (.04 if modo == "EnVivo" else .12):
            continue
        nivel = r.gauss(68, 13)
        for pos, modulo in enumerate(["Datos", "SQL", "Modelo", "Informe"]):
            if r.random() < [0, .04, .08, .13][pos]:
                continue
            marca = r.randrange(0, 7200) + pos * 8500
            for j in range(r.choices([1, 2, 3], [5, 3, 2])[0]):
                if j:
                    marca += r.choice([0, 720, 1440, 2880, 10080])
                if marca >= 43200:
                    break
                nota = max(0, min(100, round(nivel + r.gauss(0, 12) + 9*j + [9, -3, -6, 2][pos])))
                valido = int(r.random() > .04)
                intentos.append((len(intentos)+1, i, modulo, marca, nota, valido))
    intentos.extend([(len(intentos)+1, 1, "Datos", 40319, 70, 1),
                     (len(intentos)+2, 1, "Datos", 40320, 99, 1)])
    r.shuffle(intentos)
    tabla("matriculas", "id_matricula grupo modalidad", matriculas)
    tabla("intentos", "id_intento id_matricula modulo minuto nota valido", intentos)


if __name__ == "__main__":
    ruta = Path(sys.argv[1] if len(sys.argv) > 1 else "datos_nuevos_04")
    ruta.mkdir(exist_ok=False, parents=True)
    generar(ruta)

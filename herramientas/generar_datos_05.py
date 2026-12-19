"""Genera los cuatro CSV simulados de la entrega 05 en una carpeta nueva. Python 3.10+."""
import csv
import sys
from datetime import date, timedelta
from pathlib import Path
from random import Random


def generar(destino):
    r = Random(50521)

    def archivo(nombre, columnas, filas):
        with (destino / (nombre + ".csv")).open("x", encoding="utf-8", newline="") as f:
            wr = csv.writer(f, lineterminator="\n")
            wr.writerow(columnas.split())
            wr.writerows(filas)
        print(nombre, len(filas))

    origen = date(2026, 9, 7)
    salidas, conteos = [], []
    rutas = {"Azul": [2, 3, 2, 5, 3, 1], "Lima": [1, 2, 3, 2, 1, 4],
             "Roja": [4, 2, 2, 2, 5, 4]}
    for d in range(42):
        dia = origen + timedelta(days=d)
        for ruta, dist in rutas.items():
            for hora in [6, 8, 11, 14, 17, 20]:
                viaje = len(salidas) + 1
                plazas = r.choice([32, 40, 44])
                cancelado = r.random() < (.06 if ruta == "Roja" else .023)
                salidas.append((viaje, dia, ruta, hora, plazas, "Cancelada" if cancelado else "Realizada"))
                if cancelado:
                    continue
                a_bordo = 0
                factor = {6: .91, 8: 1.36, 11: .66, 14: .75, 17: 1.28, 20: .53}[hora]
                factor *= {"Azul": 1.0, "Lima": .89, "Roja": 1.12}[ruta]
                factor *= .68 if dia.weekday() >= 5 else 1
                for j, km in enumerate(dist + [0]):
                    if j == 6:
                        bajan, suben, sin_plaza = a_bordo, 0, 0
                    else:
                        bajan = round(a_bordo * r.uniform(.12, .47)) if j else 0
                        demanda = max(0, round(r.gauss([22, 14, 16, 10, 7, 4][j]*factor, 3)))
                        if viaje in (15, 206, 303):
                            demanda = 0
                        suben = min(demanda, plazas-a_bordo+bajan)
                        sin_plaza = demanda - suben
                    a_bordo += suben-bajan
                    conteos.append((viaje, j+1, bajan, suben, sin_plaza, km))
    r.shuffle(conteos)
    archivo("salidas", "id_viaje fecha ruta hora plazas estado", salidas)
    archivo("conteos", "id_viaje parada bajan suben sin_plaza km_tramo", conteos)

    tiendas, hornadas = [], []
    for par in range(1, 13):
        zona = ["Centro", "Sur", "Norte"][(par-1)//4]
        base = r.randint(94, 165)
        asignacion = r.choice([0, 1])
        for lado in range(2):
            tienda = 2*par-1+lado
            brazo = "Piloto" if asignacion == lado else "Control"
            tiendas.append((tienda, par, zona, brazo))
            sesgo = r.randint(-4, 4)
            for d in range(56):
                dia = origen + timedelta(days=d)
                post = d >= 28
                plan = base + 16*(dia.weekday() >= 5) + r.randint(-5, 5)
                antes = max(0, min(plan, round(plan*.68 + sesgo + r.gauss(0, 7))))
                rebaja = int(post and brazo == "Piloto" and r.random() >= .14)
                extra = {"Centro": 8, "Sur": 19, "Norte": 30}[zona]*rebaja
                pedidos = max(0, round(.18*plan + r.gauss(0, 5) + extra + (3 if post else 0)))
                ultima = min(plan-antes, pedidos)
                hornadas.append((tienda, dia, "Durante" if post else "Antes", plan, antes, ultima, rebaja))
    archivo("tiendas", "id_tienda pareja zona grupo", tiendas)
    archivo("hornadas", "id_tienda fecha etapa producidas tempranas finales rebaja", hornadas)


if __name__ == "__main__":
    carpeta = Path(sys.argv[1] if len(sys.argv)>1 else "datos_nuevos_05")
    carpeta.mkdir(parents=True, exist_ok=False)
    generar(carpeta)

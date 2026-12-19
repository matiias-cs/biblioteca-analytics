"""Genera los seis CSV de la tercera entrega en una carpeta nueva con Python 3.10+."""
import csv
from datetime import date, timedelta
from pathlib import Path
from random import Random
import sys


def generar(carpeta):
    r = Random(301953)

    def tabla(nombre, columnas, filas):
        with (carpeta / (nombre + '.csv')).open('x', encoding='utf-8', newline='') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(columnas.split())
            w.writerows(filas)
        print(nombre, len(filas))

    cuentas, contratos = [], []
    fechas = ['2026-06-30', '2026-07-31', '2026-08-31', '2026-09-30']
    for i in range(1, 1801):
        canal = r.choices(['Alianza', 'Web', 'Referido'], [3, 5, 2])[0]
        tipo = r.choices(['Estudio', 'Agencia'], [7, 3])[0]
        cuentas.append((i, canal, tipo))
        plan = r.choices(range(3), [7, 2, 1] if tipo == 'Estudio' else [1, 4, 5])[0]
        inicio = r.choices(range(5), [66, 8, 9, 10, 7])[0]
        activo = True
        for j, fecha in enumerate(fechas):
            if j < inicio:
                continue
            if j > inicio:
                if activo:
                    activo = r.random() > (.12 if canal == 'Web' else .065)
                else:
                    activo = r.random() < .19
                plan = max(0, min(2, plan + r.choices([-1, 0, 1], [10, 72, 18])[0]))
            if activo:
                contratos.append((i, fecha, ['Base', 'Plus', 'Pro'][plan], [40, 90, 180][plan]))
    tabla('cuentas', 'id_cuenta origen segmento', cuentas)
    tabla('contratos', 'id_cuenta cierre plan_nombre mrr', contratos)

    ordenes, recepciones = [], []
    for i in range(1, 2401):
        prov = r.choice(['Cobre', 'Jade', 'Opalo'])
        centro = r.random() < {'Cobre': .16, 'Jade': .84, 'Opalo': .5}[prov]
        alm = 'Centro' if centro else 'Puerto'
        emision = date(2026, 8, 1) + timedelta(days=r.randrange(61))
        plazo = r.randint(4, 11)
        promesa = emision + timedelta(days=plazo)
        cantidad = r.randrange(30, 500, 10)
        precio = r.choice([4, 8, 12, 25])
        estado = 'Vigente' if r.random() > .06 else 'Anulada'
        ordenes.append((i, prov, alm, emision, promesa, cantidad, precio, estado))
        if estado == 'Anulada' or r.random() < .04:
            continue
        p = {'Cobre': .97, 'Jade': .85, 'Opalo': .91}[prov] - (0 if centro else .39)
        piezas = cantidad
        if r.random() < .52:
            lote = r.randint(10, cantidad - 10)
            dia = promesa - timedelta(days=r.randint(1, 3))
            recepciones.append((len(recepciones)+1, i, dia, lote, 0))
            piezas -= lote
        demora = rechazo = 0
        if r.random() >= p:
            fallo = r.choice(['demora', 'rechazo', 'falta', 'demora'])
            if fallo == 'demora':
                demora = r.randint(1, 7)
            elif fallo == 'rechazo':
                rechazo = r.randint(1, 8)
            else:
                piezas -= r.randint(1, 8)
        else:
            demora = -r.randint(0, 1)
            if r.random() < .08:
                piezas += r.randint(1, 5)
        dia = promesa + timedelta(days=demora)
        recepciones.append((len(recepciones)+1, i, dia, piezas, rechazo))
    tabla('ordenes', 'id_orden proveedor almacen fecha_emision fecha_promesa unidades costo_unit estado', ordenes)
    tabla('recepciones', 'id_recepcion id_orden fecha_recibida recibidas rechazadas', recepciones)

    turnos, paradas = [], []
    for d in range(60):
        fecha = date(2026, 8, 1) + timedelta(days=d)
        for j, maquina in enumerate(['M1', 'M2', 'M3', 'M4']):
            t = len(turnos) + 1
            prev = set()
            total = r.randrange([5, 7, 4, 6][j])
            for k in range(total):
                inicio = r.randrange(-22, 480)
                fin = inicio + r.randint(8, 70)
                if k == 1 and t % 4 == 0:
                    inicio, fin = paradas[-1][2] + 2, paradas[-1][3] - 2
                motivo = r.choice(['Ajuste', 'Material', 'Energia', 'Sensor'])
                paradas.append((len(paradas)+1, t, inicio, fin, motivo))
                prev.update(range(max(0, inicio), min(480, fin)))
            objetivo = [890, 1240, 960, 1050][j]
            hechas = round((480-len(prev)) * objetivo / 480 * r.uniform(.95, 1.22))
            malas = round(hechas * r.uniform(.005, [.035, .025, .13, .05][j]))
            turnos.append((t, fecha, maquina, objetivo, hechas, malas))
    tabla('turnos', 'id_turno fecha maquina objetivo piezas defectos', turnos)
    tabla('paradas', 'id_parada id_turno inicio_min fin_min motivo', paradas)


if __name__ == '__main__':
    destino = Path(sys.argv[1] if len(sys.argv) > 1 else 'datos_nuevos_03')
    destino.mkdir(parents=True, exist_ok=False)
    generar(destino)

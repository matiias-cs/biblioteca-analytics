"""Genera las seis tablas de la entrega 02 en un directorio nuevo. Python 3.10+."""
from pathlib import Path
import csv
import random
import sys
from datetime import date, timedelta

def generar(carpeta):
    r=random.Random(200219)
    def tabla(nombre, columnas, filas):
        with (carpeta/(nombre+'.csv')).open('x',encoding='utf8',newline='') as f:
            wr=csv.writer(f,lineterminator='\n')
            wr.writerow(columnas.split())
            wr.writerows(filas)
        print(nombre, len(filas))
    funciones, reservas=[],[]
    for d in range(42):
        fecha=date(2026,4,6)+timedelta(days=d)
        for sede,aforo,base in [('Centro',80,.63),('Costa',60,.56),('Valle',42,.48)]:
            for turno in ['Tarde','Noche']:
                fid=len(funciones)+1
                titulo=r.choice(['Orbita','Bruma','Selva','Norte'])
                demanda=base+(.14 if turno=='Noche' else -.12)+(.19 if fecha.weekday()>=5 else 0)
                demanda+=dict(Orbita=.09,Bruma=-.08,Selva=.04,Norte=-.04)[titulo]
                estado='Suspendida' if fid in (20,49,118,175,228,234) else 'Realizada'
                costo_fijo=aforo*(8 if turno=='Noche' else 7)
                funciones.append([fid,fecha,sede,turno,titulo,aforo,costo_fijo,estado])
                boletos=0 if fid in (17,89,213) else max(1,min(aforo,round(aforo*r.gauss(demanda,.12))))
                for _ in range(boletos):
                    canal=r.choices(['Web','Taquilla','App'],[34,18,48])[0]
                    ant=0 if canal=='Taquilla' else r.randint(0,10)
                    tipo=r.choices(['General','Estudiante','Cortesia'],[56,32,12])[0]
                    precio={'General':25,'Estudiante':16,'Cortesia':0}[tipo]
                    reembolso=estado=='Suspendida' or r.random()<.05
                    falta=r.random()<(.05+.014*ant+(.18 if tipo=='Cortesia' else 0))
                    condicion='Reembolsada' if reembolso else ('Ausente' if falta else 'Asistio')
                    reservas.append([len(reservas)+1,fid,r.randint(1,4100),canal,ant,tipo,precio,condicion])
    tabla('funciones','id_funcion fecha sede turno titulo aforo costo_fijo estado',funciones)
    tabla('reservas','id_reserva id_funcion cliente canal anticipacion_dias tipo precio estado',reservas)
    estaciones=[[1,'Campus','Oeste',28],[2,'Museo','Este',20],[3,'Mercado','Oeste',18],[4,'Terminal','Este',36],[5,'Parque','Sur',25],[6,'Rio','Sur',16]]
    tabla('estaciones','id_estacion nombre zona capacidad',estaciones)
    lecturas=[]
    for d in range(14):
        dia=date(2026,5,4)+timedelta(days=d)
        for num,nombre,_,cap in estaciones:
            for h in range(6,22):
                if (num==2 and d==3 and h in (13,14,15)) or r.random()<.026:
                    continue
                pico=-.56 if h<=9 else (.5 if 17<=h<=20 else 0)
                factor={1:1,2:-.3,3:.45,4:-.95,5:.18,6:-.48}[num]
                media=cap*(.45+pico*factor)
                bicis=min(cap,max(0,round(r.gauss(media,cap*.2))))
                if r.random()<.025:
                    bicis=r.choice([-2,cap+3])
                lecturas.append([num,dia,h,1,bicis])
                if r.random()<.072:
                    dato=r.randint(0,cap) if r.random()>.09 else -1
                    lecturas.append([num,dia,h,2,dato])
    lecturas += [x[:] for x in r.sample(lecturas,38)]
    r.shuffle(lecturas)
    tabla('lecturas','id_estacion fecha hora revision bicis',lecturas)
    tarifas=[
        [1,'Red','2026-04-01','2026-05-01',180],[2,'Red','2026-05-01',None,200],
        [3,'Equipo','2026-04-01','2026-04-23',125],[4,'Equipo','2026-04-26',None,140],
        [5,'Datos','2026-04-01','2026-05-06',220],[6,'Datos','2026-05-03',None,235],
        [7,'Audio','2026-04-01',None,105]]
    tabla('tarifas','id_tarifa servicio desde hasta centimos_min',tarifas)
    trabajos=[]
    for j in range(1,1351):
        fecha=date(2026,4,1)+timedelta(days=r.randrange(61))
        servicio=r.choice(['Red','Equipo','Datos','Audio'])
        minutos=r.randrange(10,151,5)
        candidatas=[x for x in tarifas if x[1]==servicio and x[2]<=fecha.isoformat() and (not x[3] or fecha.isoformat()<x[3])]
        precio=candidatas[-1][4] if candidatas else 130
        diferencia=r.choices([0,-750,-350,400,850],[84,4,4,4,4])[0]
        trabajos.append([j,fecha,servicio,r.choice(['A','B','C','D','E']),minutos,minutos*precio+diferencia])
    tabla('trabajos','id_trabajo fecha servicio tecnico minutos cobrado_cent',trabajos)

if __name__=='__main__':
    destino=Path(sys.argv[1] if len(sys.argv)>1 else 'datos_nuevos_02')
    destino.mkdir(parents=True,exist_ok=False)
    generar(destino)

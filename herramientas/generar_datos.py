"""Recrea los casos ficticios en una carpeta NUEVA. Solo requiere Python 3.10+."""
from pathlib import Path
import sys, csv, random
from datetime import date, timedelta

def generar(destino):
    rng = random.Random(192612)
    def tabla(nombre,campos,filas):
        with (destino/(nombre+'.csv')).open('x', encoding='utf-8', newline='') as f:
            w=csv.writer(f, lineterminator='\n')
            w.writerow(campos.split())
            w.writerows(filas)
        print(nombre,len(filas))
    def dia(n):
        return date(2026,1,1)+timedelta(days=n)
    def uno(opciones):
        return rng.choice(opciones)
    def elegir(opciones,pesos):
        return rng.choices(opciones,weights=pesos,k=1)[0]
    pedidos, lineas = [], []
    articulos={'Cafe':(42,23),'Tazas':(35,17),'Filtros':(18,10),'Termos':(89,56),'Molinos':(115,73)}
    for d in range(90):
        mes=dia(d).month
        for _ in range(rng.randint(22,38)+(11 if mes==3 else 0)):
            p=len(pedidos)+1
            canal=elegir(['Web','App','Tienda'],[35,45 if mes==3 else 18,30])
            estado='Anulado' if rng.random() < .055 else 'Pagado'
            envio=0 if canal=='Tienda' else (uno([8,10,12]) if canal=='Web' else uno([12,14,18]))
            pedidos.append([p,dia(d),rng.randint(1,1240),canal,estado,envio])
            for k in range(1,elegir([1,2,3,4],[46,32,16,6])+1):
                cat=elegir(list(articulos),[34,14,17,21,14])
                precio,costo=articulos[cat]
                uds=elegir([1,2,3],[60,32,8])
                rebaja=uno([0,5,10]) if mes!=3 else (uno([25,30,35]) if canal=='App' else uno([0,10,15]))
                dev=rng.randint(1,uds) if estado=='Pagado' and rng.random() < (.09 if canal=='App' else .035) else 0
                lineas.append([p,k,cat,uds,precio,round(precio*rebaja/100),costo,dev])
    tabla('pedidos','id_pedido fecha cliente canal estado envio',pedidos)
    tabla('lineas','id_pedido linea categoria unidades precio descuento costo devueltas',lineas)
    rutas=[]
    for d in range(90):
        for j in range(rng.randint(33,56)):
            zona=elegir(['Norte','Sur','Centro','Este'],[30,24,31,15])
            turno=elegir(['Dia','Noche'],[60,40])
            operador=uno(['Veloz','Ruta']) if zona!='Este' else elegir(['Veloz','Ruta'],[12,88])
            km=rng.randint(1,16)
            prom=25+km*3
            estado='Cancelado' if rng.random() < (.09 if zona=='Este' else .035) else 'Entregado'
            desvio=rng.gauss(-9,9)+(11 if zona=='Norte' and turno=='Noche' else 0)+(6 if zona=='Este' else 0)+(4 if d>=59 and turno=='Noche' else 0)
            real=max(9,round(prom+desvio)) if estado=='Entregado' else None
            costo=5+km+uno([1,2,4])+(3 if turno=='Noche' else 0)
            rutas.append([len(rutas)+1,dia(d),zona,turno,operador,km,prom,real,estado,costo if real else 0])
    tabla('envios','id_envio fecha zona turno operador km promesa_min real_min estado costo',rutas)
    altas,eventos=[],[]
    for u in range(1,2401):
        d=rng.randint(0,89)
        fuente=elegir(['Organico','Anuncio','Referido'],[33,52 if d>=59 else 21,19])
        altas.append([u,dia(d),fuente])
        for tipo,prob in [('Vista',.97),('Lista',.68),('Pago',{'Organico':.36,'Referido':.46,'Anuncio':.16}[fuente])]:
            if rng.random() > prob:
                continue
            t=d+(0 if tipo=='Vista' else rng.randint(0,5 if tipo=='Lista' else 10))
            lapsos=[0]+([rng.randint(1,10)] if rng.random()<.25 else [])
            for n in lapsos:
                if t+n <= 89:
                    eventos.append([len(eventos)+1,u,dia(t+n),tipo,uno([18,27,36]) if tipo=='Pago' else 0])
    eventos += [row[:] for row in rng.sample(eventos,172)]
    rng.shuffle(eventos)
    tabla('altas','id_usuario fecha_alta fuente',altas)
    tabla('eventos','id_evento id_usuario fecha tipo importe',eventos)
    inv=[]
    for sede in ['Lima','Cusco','Ica']:
        for sku,mu,precio,costo in [('A',14,25,14),('B',8,46,31),('C',4,74,44),('D',18,17,9)]:
            inicial=mu*5
            for d in range(90):
                llega=round(mu*(4.1 if sede=='Cusco' and sku=='D' else rng.uniform(5.8,7.6))) if d and d%7==0 else 0
                demanda=max(0,round(rng.gauss(mu,mu*.26)+(mu*.22 if dia(d).weekday()>4 else 0)))
                vendidas=min(inicial+llega,demanda)
                final=inicial+llega-vendidas
                inv.append([dia(d),sede,sku,inicial,llega,vendidas,final,precio,costo])
                inicial=final
    tabla('inventario','fecha sede sku inicial recibidas vendidas final precio costo',inv)
    tickets=[]
    for ticket in range(1,1401):
        d=rng.randint(0,89)
        canal=uno(['Chat','Correo','App'])
        prioridad=elegir(['Normal','Alta'],[80,20])
        tickets.append([ticket,1,dia(d),dia(d),canal,prioridad,'Abierto',None])
        t=d+rng.randint(0,7)
        if t<=89 and rng.random()<.91:
            tickets.append([ticket,2,dia(d),dia(t),canal,prioridad,'Cerrado',max(1,round(rng.gauss(60 if canal=='Correo' else 18,13)))])
            if t<89 and rng.random()<.095:
                tickets.append([ticket,3,dia(d),dia(t+1),canal,prioridad,'Reabierto',None])
    tickets += [r[:] for r in rng.sample(tickets,94)]
    rng.shuffle(tickets)
    tabla('tickets','id_ticket version apertura carga canal prioridad estado espera_min',tickets)
    experimento=[]
    for usuario in range(1,4001):
        variante=uno(['A','B'])
        movil=rng.random()<.64
        compra=int(rng.random() < (.11+(.017 if variante=='B' else 0)+(.05 if not movil else 0)))
        experimento.append([usuario,variante,'Movil' if movil else 'Escritorio',compra,compra*uno([28,35,58,90]),int(rng.random()<(.03 if variante=='A' else .047))])
    tabla('prueba','usuario variante dispositivo compra_7d gasto_7d queja_7d',experimento)

if __name__=='__main__':
    carpeta=Path(sys.argv[1]) if len(sys.argv)>1 else Path('datos_nuevos')
    carpeta.mkdir(parents=True,exist_ok=False)
    generar(carpeta)

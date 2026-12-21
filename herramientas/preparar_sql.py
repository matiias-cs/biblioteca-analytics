"""Convierte los CSV de práctica a INSERTs sin rutas absolutas ni permisos para BULK."""
import csv
from pathlib import Path
base=Path(__file__).resolve().parents[1]
pk={'pedidos':'id_pedido','lineas':'id_pedido, linea','envios':'id_envio','altas':'id_usuario','inventario':'fecha, sede, sku','prueba':'usuario','funciones':'id_funcion','reservas':'id_reserva','estaciones':'id_estacion','trabajos':'id_trabajo','tarifas':'id_tarifa'}
fechas={'fecha','fecha_alta','carga','apertura','desde','hasta'}
cadenas={'sede','sku','canal','estado','categoria','zona','turno','operador','fuente','tipo','prioridad','variante','dispositivo','titulo','nombre','servicio','tecnico'}
pk.update(cuentas='id_cuenta', contratos='id_cuenta, cierre', ordenes='id_orden',
          recepciones='id_recepcion', turnos='id_turno', paradas='id_parada')
fechas.update(['cierre','fecha_emision','fecha_promesa','fecha_recibida'])
cadenas.update(['origen','segmento','plan_nombre','proveedor','almacen','maquina','motivo'])
pk.update(cupos='sede, fecha', estancias='id_estancia', medios='canal', impactos='id_impacto',
          compras='id_compra', matriculas='id_matricula', intentos='id_intento')
fechas.update(['llegada','salida'])
cadenas.update(['grupo','modalidad','modulo'])
pk.update(salidas='id_viaje', conteos='id_viaje, parada', tiendas='id_tienda', hornadas='id_tienda, fecha')
cadenas.update(['ruta','etapa'])
pk.update(pulseras='id_pulsera', movimientos='id_mov', equipos='id_equipo',
          solicitudes='id_equipo, sede, semana',
          pronosticos='id_equipo, sede, semana, metodo, desfase')
cadenas.update(['pase','rubro','familia','metodo'])
pk.update(planes='nivel', vigencias='id_socio, dia_inicio', recargas='id_sesion',
          libros='id_libro', cestas='id_cesta', detalle='id_cesta, posicion')
cadenas.update(['nivel', 'punto'])
pk.update(articulos='id_item', montaje='padre, hijo', encargos='id_encargo',
          visitas='id_visita', opiniones='id_opinion')
cadenas.update(['clase', 'fase', 'sala'])
pk.update(lavados='id_ticket', cambios='id_fila', zonas='id_version',
          partidas='id_grupo', regresos='id_reserva')
cadenas.update(['op', 'oferta'])
pk.update(agenda_v1='folio', agenda_v2='codigo', espacios='id_sede', remesas='dia',
          ramos='flor', partidas_flor='lote_flor', pedidos_flor='flor, dia')
cadenas.update(['situacion', 'flor'])
pk.update(destinos='id_destino', giros='id_giro', retornos='id_retorno', control_lago='semana',
          copias='corrida, semana', impresos='linea', cotiza='id_cot', confirmadas='id_cot')
cadenas.update(['carpeta', 'corrida'])
pk.update(plantas='id_planta', registro_sol='id_evento', catalogo_sol='lote',
          accesos_sol='perfil, objeto, accion', motivos='motivo', consultas='id_caso',
          contactos='id_contacto')
cadenas.update(['perfil', 'objeto', 'accion', 'actor', 'motivo'])
pk.update(recorridos='id_ruta',bultos='id_bulto',peajes='id_peaje',
          contrato_mu='dia, fuente', intentos_mu='dia, fuente, intento',
          talleres='id_taller',unidades='id_unidad',inspecciones='id_unidad')
cadenas.update(['tramo','cuenta_mu','ciudad','riesgo','modelo'])
pk.update(salas_bu='id_sala', funciones_bu='id_funcion', mov_bu='id_mov',
          medicion_bu='id_prueba', socios_es='id_socio', bajas_es='id_socio',
          uso_es='id_socio, mes', planes_es='plan_es', canales_es='origen')
cadenas.update(['pelicula', 'modo', 'pagina', 'plan_es'])
pk.update(fincas_ra='id_finca',tarifas_ra='variedad',envios_ra='id_envio',bandejas_ra='id_envio, posicion',
          clubes_pi='id_club',jornadas_pi='id_club, dia',avisos_pi='id_club, dia')
cadenas.update(['codigo','variedad','unidad','lectura'])
pk.update(capturas_rp='evento', sedes_rp='id_sucursal', alias_rp='clave_rp',
          precios_rp='id_tarifa', metas_rp='id_sucursal, semana', piezas_rp='id_pieza',
          depositos_rp='id_abono', partes_rp='orden')
cadenas.update(['local_rp','clave_rp','sede_txt','tipo_txt','dia_txt','min_txt','estado_rp'])
pk.update(activos_am='nodo',arcos_am='padre_am, hijo_am',pruebas_am='dia, nodo',ventas_am='linea_am',
          salas_ta='sala_id',turnos_ta='sala_id, dia',reservas_ta='reserva_id',
          clips_li='clip_id',idiomas_li='idioma')
cadenas.update(['activo','capa','equipo','zona_am','nombre_ta','idioma'])
pk.update(bases_ro='base_id',cal_ro='dia',viajes_ro='viaje',recibos_ro='recibo',conteos_ro='base_id, dia',
          personas_tr='persona',pedidos_tr='pedido_tr',canales_tr='canal_tr')
cadenas.update(['sede_ro','canal_tr','brazo'])
pk.update(pagos_da='abono',socios_da='socio',facturas_da='doc',remesas_da='fila_da',cuentas_co='cuenta',
          meses_co='cuenta, mes',locales_ba='local_ba',platos_ba='plato',cocina_ba='dia, local_ba, plato')
def valor(c,s,subdir="csv"):
    if subdir=="csv_19": return str(int(s))
    if s=='': return 'NULL'
    if c in cadenas|fechas:
        return "'"+s.replace("'","''")+"'"
    return str(int(s))

def escribir(motor,ruta,subdir='csv'):
    ms=motor=='sqlserver'
    with ruta.open('w',encoding='utf-8') as f:
        f.write('-- Ejecutar UNA vez en una base de practica nueva. Sin DROP ni TRUNCATE.\n')
        f.write('SET XACT_ABORT ON;\nBEGIN TRANSACTION;\n' if ms else 'BEGIN;\n')
        if not ms: f.write("SET LOCAL datestyle = 'ISO, YMD';\n")
        for arch in sorted((base/'datos'/subdir).glob('*.csv')):
            tabla=arch.stem
            with arch.open(encoding='utf-8-sig') as entrada:
                lector=csv.reader(entrada)
                nombres=next(lector)
                cuerpo=list(lector)
            columnas=[]
            for c in nombres:
                tp='INT' if subdir=='csv_19' else 'DATE' if c in fechas else ('VARCHAR(24)' if c in cadenas else 'INT')
                columnas.append(c+' '+tp+(' NULL' if c in ['real_min','espera_min','hasta','tara_g','dia_txt','min_txt'] else ' NOT NULL'))
            if tabla in pk:
                columnas.append('PRIMARY KEY ('+pk[tabla]+')')
            f.write('CREATE TABLE lab_'+tabla+' (\n  '+',\n  '.join(columnas)+'\n);\n')
            for start in range(0,len(cuerpo),500):
                grupo=cuerpo[start:start+500]
                f.write('INSERT INTO lab_'+tabla+' ('+', '.join(nombres)+') VALUES\n')
                f.write(',\n'.join('('+','.join(valor(c,s,subdir) for c,s in zip(nombres,fila))+')' for fila in grupo)+';\n')
        f.write('COMMIT;\n')
        f.write('\nUNION ALL\n'.join(f"SELECT '{q.stem}' AS tabla, COUNT(*) AS filas FROM lab_{q.stem}" for q in sorted((base/'datos'/subdir).glob('*.csv')))+';\n')
if __name__=='__main__':
    for motor in ['postgresql','sqlserver']:
        escribir(motor,base/'datos'/('carga_'+motor+'.sql'))
        escribir(motor,base/'datos'/('carga_02_'+motor+'.sql'),'csv_02')
        escribir(motor,base/'datos'/('carga_03_'+motor+'.sql'),'csv_03')
        escribir(motor,base/'datos'/('carga_04_'+motor+'.sql'),'csv_04')
        escribir(motor,base/'datos'/('carga_05_'+motor+'.sql'),'csv_05')
        escribir(motor,base/'datos'/('carga_06_'+motor+'.sql'),'csv_06')
        escribir(motor,base/'datos'/('carga_07_'+motor+'.sql'),'csv_07')
        escribir(motor,base/'datos'/('carga_08_'+motor+'.sql'),'csv_08')
        escribir(motor,base/'datos'/('carga_09_'+motor+'.sql'),'csv_09')
        escribir(motor,base/'datos'/('carga_10_'+motor+'.sql'),'csv_10')
        escribir(motor,base/'datos'/('carga_11_'+motor+'.sql'),'csv_11')
        escribir(motor,base/'datos'/('carga_12_'+motor+'.sql'),'csv_12')
        escribir(motor,base/'datos'/('carga_13_'+motor+'.sql'),'csv_13')
        escribir(motor,base/'datos'/('carga_14_'+motor+'.sql'),'csv_14')
        escribir(motor,base/'datos'/('carga_15_'+motor+'.sql'),'csv_15')
        escribir(motor,base/'datos'/('carga_16_'+motor+'.sql'),'csv_16')
        escribir(motor,base/'datos'/('carga_17_'+motor+'.sql'),'csv_17')
        escribir(motor,base/'datos'/('carga_18_'+motor+'.sql'),'csv_18')
        escribir(motor,base/'datos'/('carga_19_'+motor+'.sql'),'csv_19')

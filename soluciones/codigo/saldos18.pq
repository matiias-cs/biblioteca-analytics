// Nombra esta consulta Saldos. Necesitas bases_ro, cal_ro, viajes_ro y recibos_ro.
// Asigna tipo entero a todas las columnas excepto sede_ro.
// Este método prioriza la lectura para el conjunto pequeño. Para escalar, usa las ventanas de RT-405.
let
    Origen = Table.SelectColumns(viajes_ro, {"origen_ro","sale","enviadas"}),
    Recibos = Table.NestedJoin(recibos_ro,{"viaje"},viajes_ro,{"viaje"},"Viaje",JoinKind.LeftOuter),
    Valido = if Table.IsEmpty(Table.SelectRows(Recibos, each Table.RowCount([Viaje]) <> 1))
        then Recibos else error "Viaje sin correspondencia única",
    Entregas = Table.ExpandTableColumn(Valido,"Viaje",{"destino_ro"},{"destino_ro"}),
    Fechas = Table.AddColumn(bases_ro,"Calendario", each cal_ro),
    Malla = Table.ExpandTableColumn(Fechas,"Calendario",{"dia"},{"dia"}),
    ConSaldo = Table.AddColumn(Malla,"saldo",(t) =>
        let
            Enviadas = Table.SelectRows(Origen, each [origen_ro] = t[base_id] and [sale] <= t[dia])[enviadas],
            Recibidas = Table.SelectRows(Entregas, each [destino_ro] = t[base_id] and [llega] <= t[dia])[recibidas]
        in t[inicial] - List.Sum({0} & Enviadas) + List.Sum({0} & Recibidas),Int64.Type)
in
    Table.SelectColumns(ConSaldo,{"base_id","dia","saldo"})

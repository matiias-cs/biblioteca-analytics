// En Power Query importa cada CSV como consulta con su nombre y tipos enteros.
let
    Corte = 90,
    Facturas = Table.SelectRows(facturas_da, each [emision]<=Corte),
    Hasta = Table.SelectRows(pagos_da, each [dia]<=Corte),
    PorDoc = Table.Group(Hasta, {"doc"}, {{"pago",each List.Sum([monto]),Int64.Type}}),
    Unir = Table.NestedJoin(Facturas,{"doc"},PorDoc,{"doc"},"Pagos",JoinKind.LeftOuter),
    Expandir = Table.ExpandTableColumn(Unir,"Pagos",{"pago"}),
    Calcular = Table.AddColumn(Expandir,"saldo",each [importe] - ([pago] ?? 0),Int64.Type),
    Pendientes = Table.SelectRows(Calcular,each [saldo]>0),
    Clasificar = Table.AddColumn(Pendientes,"tramo",each
        let e = Corte-[vence] in
        if e<=0 then 0 else if e<=15 then 1 else if e<=30 then 2 else if e<=60 then 3 else 4,Int64.Type),
    Gestion = Table.AddColumn(Clasificar,"exigible",each if [tramo]>0 and [disputa]=0 then [saldo] else 0,Int64.Type),
    Final = Table.Group(Gestion,{"tramo"},{
        {"facturas",each Table.RowCount(_),Int64.Type},
        {"saldo",each List.Sum([saldo]),Int64.Type},
        {"exigible",each List.Sum([exigible]),Int64.Type}})
in
    Table.Sort(Final,{{"tramo",Order.Ascending}})

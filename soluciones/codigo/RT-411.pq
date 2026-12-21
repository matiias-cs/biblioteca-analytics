// Consulta en blanco de Power Query. Importa antes viajes_ro y recibos_ro
// con sus encabezados del CSV. Convierte las columnas a entero.
let
    Salidas = Table.SelectColumns(viajes_ro, {"viaje","sale","origen_ro","enviadas"}),
    Renombradas = Table.RenameColumns(Salidas, {{"sale","dia"},{"origen_ro","base_id"},{"enviadas","cantidad"}}),
    Negativas = Table.TransformColumns(Renombradas, {{"cantidad", each -_, Int64.Type}}),
    MovSalida = Table.AddColumn(Negativas, "tipo", each "S", type text),
    Dentro = Table.SelectRows(recibos_ro, each [llega] <= 21),
    Cruce = Table.NestedJoin(Dentro, {"viaje"}, viajes_ro, {"viaje"}, "Ruta", JoinKind.LeftOuter),
    Valido = if Table.IsEmpty(Table.SelectRows(Cruce, each Table.RowCount([Ruta]) <> 1)) then Cruce else error "Viaje sin correspondencia única",
    Destinos = Table.ExpandTableColumn(Valido, "Ruta", {"destino_ro"}, {"base_id"}),
    Positivas = Table.RenameColumns(Destinos, {{"llega","dia"},{"recibidas","cantidad"}}),
    MovEntrada = Table.AddColumn(Positivas, "tipo", each "E", type text),
    Libro = Table.Combine({MovSalida, MovEntrada}),
    Diario = Table.Group(Libro, {"dia"}, {
        {"viajes", each List.Count(List.Select([tipo], (x) => x = "S")), Int64.Type},
        {"nrec", each List.Count(List.Select([tipo], (x) => x = "E")), Int64.Type},
        {"movimientos", each Table.RowCount(_), Int64.Type},
        {"salen", each List.Sum(List.Transform([cantidad], (x) => if x < 0 then -x else 0)), Int64.Type},
        {"entran", each List.Sum(List.Transform([cantidad], (x) => if x > 0 then x else 0)), Int64.Type}
    })
in
    Table.Sort(Diario, {{"dia", Order.Ascending}})
// Para conservar también el detalle, duplica esta consulta y devuelve Libro en el paso in.

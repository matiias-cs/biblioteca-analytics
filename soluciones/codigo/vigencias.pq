// Crea consultas partes_rp y precios_rp de tipos numéricos enteros.
// En una consulta en blanco pega el bloque completo en el Editor avanzado.
let
    Unir = Table.NestedJoin(partes_rp, {"id_servicio"}, precios_rp, {"id_servicio"}, "Opciones", JoinKind.LeftOuter),
    Vigente = Table.AddColumn(Unir, "Vigente", each
        let dia = [dia_serv] in
        Table.SelectRows([Opciones], (t) => t[desde_dia] <= dia and dia <= t[hasta_dia])),
    Elegir = Table.AddColumn(Vigente, "Regla", each
        if Table.RowCount([Vigente]) = 1 then [Vigente]{0}
        else error "Revisar tarifa para orden " & Text.From([orden])),
    Calcular = Table.AddColumn(Elegir, "Cumple", each if [minutos] <= [Regla][meta_min] then 1 else 0, Int64.Type),
    Resumir = Table.Group(Calcular, {"id_servicio"}, {
        {"filas", each Table.RowCount(_), Int64.Type},
        {"minutos", each List.Sum([minutos]), Int64.Type},
        {"en_plazo", each List.Sum([Cumple]), Int64.Type}}),
    Resultado = Table.Sort(Resumir, {{"id_servicio", Order.Ascending}})
in
    Resultado

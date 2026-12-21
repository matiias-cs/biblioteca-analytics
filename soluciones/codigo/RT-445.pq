// Importa cuentas_co y meses_co con tipos enteros.
let
    Calendario = Table.ExpandListColumn(Table.AddColumn(cuentas_co,"mes",each {1..8}),"mes"),
    Pares = Table.NestedJoin(Calendario,{"cuenta","mes"},meses_co,{"cuenta","mes"},"Registro",JoinKind.LeftOuter),
    Estado = Table.AddColumn(Pares,"grupo",each
        if [mes]<[alta] then "previas"
        else if Table.RowCount([Registro])<>1 then error "Mes ausente o duplicado"
        else if [Registro]{0}[plazas]=null then error "Plazas desconocidas"
        else if [Registro]{0}[plazas]=0 then "inactivas" else "pagan",type text),
    Resumen = Table.Group(Estado,{"mes","grupo"},{{"cantidad",each Table.RowCount(_),Int64.Type}}),
    Ancho = Table.Pivot(Resumen,{"inactivas","pagan","previas"},"grupo","cantidad"),
    Llenar = Table.ReplaceValue(Ancho,null,0,Replacer.ReplaceValue,{"inactivas","pagan","previas"})
in
    Table.Sort(Llenar,{{"mes",Order.Ascending}})

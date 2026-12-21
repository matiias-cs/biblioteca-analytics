// Importa conteos_ro y crea antes Saldos con saldos18.pq.
// Mantén el control de actualización visible en Excel si una carga falla.
let
    Esperados = Table.SelectRows(Saldos, each List.Contains({7,14,21},[dia])),
    Claves = {"base_id","dia"},
    Unicos = Table.Distinct(conteos_ro, Claves),
    Faltantes = Table.NestedJoin(Esperados,Claves,Unicos,Claves,"Control",JoinKind.LeftAnti),
    OK = Table.RowCount(Esperados)=18 and Table.RowCount(conteos_ro)=18 and
        Table.RowCount(Unicos)=18 and Table.IsEmpty(Faltantes) and List.NonNullCount(conteos_ro[fisico])=18,
    Verificados = if OK then conteos_ro else error "Cierre incompleto o repetido",
    Cruce = Table.NestedJoin(Esperados,Claves,Verificados,Claves,"Fisicos",JoinKind.LeftOuter),
    Detalle = Table.ExpandTableColumn(Cruce,"Fisicos",{"fisico"}),
    Clave = Table.AddColumn(Detalle,"clave",each 100*[base_id]+[dia],Int64.Type),
    Neto = Table.AddColumn(Clave,"delta",each [fisico]-[saldo],Int64.Type),
    Absoluto = Table.AddColumn(Neto,"desvio",each Number.Abs([delta]),Int64.Type)
in
    Table.SelectColumns(Absoluto,{"clave","saldo","fisico","delta","desvio"})

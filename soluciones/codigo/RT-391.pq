// Consulta en blanco llamada Turnos. Antes, importa turnos_ta y reservas_ta
// sin prefijos y asigna tipo número entero a todas sus columnas.
let
    Vigentes = Table.SelectRows(reservas_ta, each [vigente] = 1),
    Grupos = Table.NestedJoin(turnos_ta, {"sala_id","dia"}, Vigentes, {"sala_id","dia"}, "Detalle", JoinKind.LeftOuter),
    Capacidad = Table.AddColumn(Grupos, "capacidad", each [cierra] - [abre], Int64.Type),
    Cobertura = Table.AddColumn(Capacidad, "ocupados", (t) =>
        let
            Inicios = List.Numbers(t[abre], Number.IntegerDivide(t[capacidad], 10), 10),
            Reservas = Table.ToRecords(t[Detalle]),
            Tomados = List.Select(Inicios, (m) => List.AnyTrue(
                List.Transform(Reservas, (r) => r[inicio_ta] <= m and r[fin_ta] > m)
            ))
        in 10 * List.Count(Tomados), Int64.Type)
in
    Table.RemoveColumns(Cobertura, {"Detalle"})

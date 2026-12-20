// Para el Editor avanzado de Power Query. Prepara los cuatro parámetros indicados en README.md.
// El filtro usa la fecha de función de la vista de práctica.
let
    Origen = Sql.Database(Servidor, BaseDatos),
    Movimientos = Origen{[Schema="dbo", Item="lab_v_entradas_bu"]}[Data],
    Periodo = Table.SelectRows(
        Movimientos,
        each [fecha_funcion] >= RangeStart and [fecha_funcion] < RangeEnd
    ),
    Columnas = Table.SelectColumns(
        Periodo,
        {"id_mov", "id_funcion", "fecha_funcion", "fecha_carga", "canal", "entradas", "importe_cent"}
    )
in
    Columnas

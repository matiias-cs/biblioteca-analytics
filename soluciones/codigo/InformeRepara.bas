Attribute VB_Name = "InformeRepara"
Option Explicit

' Libro de entrenamiento creado con InicioRepara.bas. No hay eventos automaticos.
Private Function TablaPartes() As ListObject
    Set TablaPartes = ThisWorkbook.Worksheets("Datos").ListObjects("PartesRP")
End Function

Private Sub Exigir(ByVal valido As Boolean, ByVal detalle As String)
    If Not valido Then Err.Raise vbObjectError + 1660, "Repara", detalle
End Sub

Private Function Entero(ByVal valor As Variant, ByVal minimo As Long, ByVal maximo As Long, ByVal campo As String) As Long
    If IsError(valor) Or IsEmpty(valor) Then Err.Raise vbObjectError + 1661, , "Dato ausente en " & campo
    If VarType(valor) = vbString Or Not IsNumeric(valor) Then Err.Raise vbObjectError + 1662, , "Tipo incorrecto en " & campo
    Exigir CDbl(valor) = Fix(CDbl(valor)), "Se esperaba un entero en " & campo
    Exigir CDbl(valor) >= minimo And CDbl(valor) <= maximo, "Fuera de rango en " & campo
    Entero = CLng(valor)
End Function

Private Function LeerSemana() As Long
    LeerSemana = Entero(ThisWorkbook.Worksheets("Informe").Range("C5").Value2, 1, 4, "semana C5")
End Function

Private Function LeerYValidar() As Variant
    Dim t As ListObject, v As Variant, nombres As Variant, usados(1 To 480) As Boolean
    Dim i As Long, j As Long, clave As Long, dia As Long, semana As Long, auxiliar As Long
    Dim suma As Currency
    Set t = TablaPartes()
    nombres = Split("orden dia_serv semana id_sucursal id_servicio id_tarifa minutos bruto_cent coste_cent en_plazo", " ")
    Exigir t.ListColumns.Count = 10, "Se esperaban 10 columnas"
    For j = 1 To 10
        Exigir t.ListColumns(j).Name = nombres(j - 1), "Cabecera inesperada en columna " & j
    Next j
    Exigir t.ListRows.Count > 0, "Tabla vacia"
    v = t.DataBodyRange.Value2
    For i = 1 To UBound(v, 1)
        clave = Entero(v(i, 1), 1, 480, "orden")
        Exigir Not usados(clave), "Orden duplicada " & clave
        usados(clave) = True
        dia = Entero(v(i, 2), 1, 28, "dia_serv")
        semana = Entero(v(i, 3), 1, 4, "semana")
        Exigir semana = 1 + (dia - 1) \ 7, "Semana incompatible para orden " & clave
        auxiliar = Entero(v(i, 4), 1, 7, "id_sucursal")
        auxiliar = Entero(v(i, 5), 1, 4, "id_servicio")
        auxiliar = Entero(v(i, 6), 1, 8, "id_tarifa")
        auxiliar = Entero(v(i, 7), 1, 600, "minutos")
        suma = suma + Entero(v(i, 8), 1, 1000000, "bruto_cent")
        auxiliar = Entero(v(i, 9), 0, 1000000, "coste_cent")
        auxiliar = Entero(v(i, 10), 0, 1, "en_plazo")
    Next i
    ' Controles externos exclusivos de este corte cerrado de mayo.
    Exigir UBound(v, 1) = 365 And suma = 4747700, "El lote no cuadra con el manifiesto del ejercicio"
    LeerYValidar = v
End Function

Public Sub PerfilarParte()
    Dim t As ListObject
    Set t = TablaPartes()
    MsgBox t.ListRows.Count & " filas y " & t.ListColumns.Count & " campos"
End Sub

Public Sub ValidarParte()
    Dim v As Variant
    On Error GoTo Fallo
    v = LeerYValidar()
    MsgBox UBound(v, 1) & " ordenes validadas"
    Exit Sub
Fallo:
    MsgBox Err.Description, vbExclamation
End Sub

Private Function Resumir(ByRef v As Variant, ByVal semana As Long) As Variant
    Dim i As Long, j As Long, s As Long, salida(1 To 7, 1 To 6) As Variant
    For s = 1 To 7
        salida(s, 1) = s
        For j = 2 To 6
            salida(s, j) = 0
        Next j
    Next s
    For i = 1 To UBound(v, 1)
        If v(i, 3) = semana Then
            s = v(i, 4)
            salida(s, 2) = salida(s, 2) + 1
            salida(s, 3) = salida(s, 3) + v(i, 10)
            salida(s, 4) = salida(s, 4) + CCur(v(i, 8))
            salida(s, 5) = salida(s, 5) + CCur(v(i, 9))
            salida(s, 6) = salida(s, 4) - salida(s, 5)
        End If
    Next i
    Resumir = salida
End Function

Private Sub Dibujar(ByRef salida As Variant, ByVal semana As Long)
    Dim campos As Variant, i As Long
    campos = Split("id_sucursal filas en_plazo bruto_cent coste_cent margen", " ")
    With ThisWorkbook.Worksheets("Informe")
        .Range("B7").Value2 = "Resultado de la semana " & semana & " | Importes en centimos"
        For i = 0 To 5
            .Cells(8, 2 + i).Value2 = campos(i)
        Next i
        With .Range("B8:G8")
            .Interior.Color = RGB(15, 83, 83)
            .Font.Color = vbWhite
            .Font.Bold = True
        End With
        .Range("B9:G15").Value2 = salida
        .Range("E9:G15").NumberFormat = "#,##0"
    End With
End Sub

Private Sub Registrar(ByVal estado As String, ByVal cantidad As Long, ByVal importe As Currency, ByVal detalle As String)
    Dim fila As Long
    With ThisWorkbook.Worksheets("Registro")
        fila = .Cells(.Rows.Count, 1).End(xlUp).Row + 1
        .Cells(fila, 1).Value = Now
        .Cells(fila, 1).NumberFormat = "yyyy-mm-dd hh:mm:ss"
        .Cells(fila, 2).Value2 = estado
        .Cells(fila, 3).Value2 = cantidad
        .Cells(fila, 4).Value2 = importe
        .Cells(fila, 5).Value2 = detalle
    End With
End Sub

Private Sub Ejecutar(ByVal conPDF As Boolean)
    Dim previo As Boolean, v As Variant, salida As Variant, semana As Long
    Dim i As Long, total As Long, importe As Currency, ruta As String, mensaje As String
    Dim ws As Worksheet
    previo = Application.ScreenUpdating
    On Error GoTo Fallo
    Application.ScreenUpdating = False
    Set ws = ThisWorkbook.Worksheets("Informe")
    semana = LeerSemana()
    v = LeerYValidar()
    salida = Resumir(v, semana)
    For i = 1 To 7
        total = total + salida(i, 2)
        importe = importe + salida(i, 4)
    Next i
    If conPDF Then
        Exigir Len(ThisWorkbook.Path) > 0, "Guarda primero el libro en una carpeta local"
        Exigir InStr(1, ThisWorkbook.Path, "://") = 0, "Elige una ruta local"
        ruta = ThisWorkbook.Path & Application.PathSeparator & "Repara_S" & semana & ".pdf"
        Exigir Len(Dir$(ruta)) = 0, "Ya existe el PDF. Conserva el original con otro nombre antes de repetir."
    End If
    Dibujar salida, semana
    If conPDF Then
        ws.Range("B2:G15").ExportAsFixedFormat Type:=xlTypePDF, Filename:=ruta, IgnorePrintAreas:=True, OpenAfterPublish:=False
    End If
    Registrar "OK", total, importe, "Semana " & semana & IIf(conPDF, " con PDF", " en pantalla")
    Application.ScreenUpdating = previo
    Exit Sub
Fallo:
    mensaje = Err.Description
    Application.ScreenUpdating = previo
    On Error Resume Next
    Registrar "ERROR", 0, 0, mensaje
    On Error GoTo 0
    MsgBox mensaje, vbExclamation
End Sub

Public Sub ActualizarInforme()
    Ejecutar False
End Sub

Public Sub GenerarPDF()
    Ejecutar True
End Sub

Public Sub CompararLecturas()
    Dim v As Variant, i As Long, n As Long, r As Range
    Dim inicio As Double, porCeldas As Double, porBloque As Double, a As Currency, b As Currency
    Set r = TablaPartes().ListColumns("bruto_cent").DataBodyRange
    n = r.Rows.Count
    inicio = Timer
    For i = 1 To n
        a = a + r.Cells(i, 1).Value2
    Next i
    porCeldas = Timer - inicio
    inicio = Timer
    v = r.Value2
    For i = 1 To n
        b = b + v(i, 1)
    Next i
    porBloque = Timer - inicio
    Exigir a = b, "Las estrategias no coinciden"
    Debug.Print "Suma", a, "Celdas (s)", porCeldas, "Bloque (s)", porBloque
End Sub

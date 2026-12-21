Attribute VB_Name = "InicioRepara"
Option Explicit

' Importa solo el CSV numerico de partes de Repara en un libro de practica.
' No arranca al abrir, no ejecuta archivos y no modifica el CSV.
Public Sub PrepararPractica()
    Dim datos As Variant, total As Long, ws As Worksheet, i As Long, etiqueta As Variant
    Dim hoja As Worksheet, informe As Worksheet, registro As Worksheet
    Dim tabla As ListObject
    On Error GoTo Fallo
    For Each ws In ThisWorkbook.Worksheets
        Select Case LCase$(ws.Name)
            Case "datos", "informe", "registro"
                MsgBox "Usa un libro nuevo. Las hojas existentes no se reemplazan.", vbInformation
                Exit Sub
        End Select
    Next ws
    datos = LeerParteOriginal()
    If IsEmpty(datos) Then Exit Sub
    total = UBound(datos, 1) - 1
    Set hoja = ThisWorkbook.Worksheets.Add
    hoja.Name = "Datos"
    hoja.Range("A1").Resize(total + 1, 10).Value2 = datos
    Set tabla = hoja.ListObjects.Add(xlSrcRange, hoja.Range("A1").Resize(total + 1, 10), , xlYes)
    tabla.Name = "PartesRP"
    tabla.TableStyle = "TableStyleMedium4"
    hoja.Columns("A:J").AutoFit
    Set registro = ThisWorkbook.Worksheets.Add
    registro.Name = "Registro"
    etiqueta = Array("fecha_local", "estado", "filas", "bruto_cent", "detalle")
    For i = 0 To 4
        registro.Cells(1, i + 1).Value2 = etiqueta(i)
    Next i
    registro.Columns("A:D").ColumnWidth = 21
    registro.Columns("E").ColumnWidth = 54
    registro.Rows(1).Font.Bold = True
    Set informe = ThisWorkbook.Worksheets.Add
    informe.Name = "Informe"
    informe.Range("B2").Value2 = "Repara | Cierre semanal"
    informe.Range("B2").Font.Size = 14
    informe.Range("B2").Font.Bold = True
    informe.Range("B3").Value2 = "Informe"
    informe.Range("B5").Value2 = "Semana"
    informe.Range("C5").Value2 = 1
    informe.Range("C5").Interior.Color = RGB(219, 243, 233)
    informe.Range("C5").Font.Color = RGB(0, 75, 168)
    informe.Columns("B:G").ColumnWidth = 17
    informe.Range("B7").Value2 = "Reserva B8:G15 para construir el reporte."
    MsgBox total & " filas importadas. Ya puedes empezar.", vbInformation
    Exit Sub
Fallo:
    MsgBox Err.Description, vbExclamation
End Sub

Public Function LeerParteOriginal() As Variant
    Dim contenido As String, lineas As Variant, mensaje As String
    Dim archivo As Variant, n As Integer, abierto As Boolean
    Dim linea As String, fila As Long, col As Long, partes As Variant
    Dim datos() As Variant, cabecera As String, total As Long, i As Long
    On Error GoTo FalloLectura
    archivo = Application.GetOpenFilename("Archivos CSV (*.csv),*.csv", , "Elige partes_rp.csv")
    If VarType(archivo) = vbBoolean Then Exit Function
    cabecera = "orden,dia_serv,semana,id_sucursal,id_servicio,id_tarifa,minutos,bruto_cent,coste_cent,en_plazo"
    n = FreeFile
    Open CStr(archivo) For Binary Access Read As #n
    abierto = True
    If LOF(n) = 0 Or LOF(n) > 12000000 Then Err.Raise vbObjectError + 709, , "Elige el parte original."
    contenido = Space$(LOF(n))
    Get #n, , contenido
    Close #n
    abierto = False
    lineas = Split(Replace(Replace(contenido, vbCrLf, vbLf), vbCr, vbLf), vbLf)
    If lineas(0) <> cabecera Then Err.Raise vbObjectError + 710, , "Cabecera incorrecta. Selecciona el CSV original de partes."
    For i = 1 To UBound(lineas)
        If Len(lineas(i)) > 0 Then total = total + 1
    Next i
    If total = 0 Or total > 100000 Then Err.Raise vbObjectError + 711, , "Cantidad de registros fuera del rango del laboratorio."
    ReDim datos(1 To total + 1, 1 To 10)
    partes = Split(cabecera, ",")
    For col = 0 To 9
        datos(1, col + 1) = partes(col)
    Next col
    fila = 1
    For i = 1 To UBound(lineas)
        linea = lineas(i)
        If Len(linea) > 0 Then
            fila = fila + 1
            partes = Split(linea, ",")
            If UBound(partes) <> 9 Then Err.Raise vbObjectError + 712, , "Numero de campos incorrecto."
            For col = 0 To 9
                If Len(partes(col)) = 0 Or partes(col) Like "*[!0-9]*" Then
                    Err.Raise vbObjectError + 713, , "Se esperaba un entero sin signo en la fila " & fila
                End If
                datos(fila, col + 1) = CLng(partes(col))
            Next col
        End If
    Next i
    LeerParteOriginal = datos
    Exit Function
FalloLectura:
    mensaje = Err.Description
    If abierto Then Close #n
    Err.Raise vbObjectError + 714, , mensaje
End Function

Attribute VB_Name = "AuditarRepara"
Option Explicit

' Requiere InicioRepara.bas e InformeRepara.bas en el mismo libro.
Public Sub CompararYExportar()
    Dim original As Variant, actual As Variant, t As ListObject
    Dim indice(1 To 480) As Long, i As Long, j As Long, clave As Long, fila As Long
    On Error GoTo Fallo
    original = LeerParteOriginal()
    If IsEmpty(original) Then Exit Sub
    Set t = ThisWorkbook.Worksheets("Datos").ListObjects("PartesRP")
    If t.ListRows.Count <> UBound(original, 1) - 1 Or t.ListColumns.Count <> 10 Then
        Err.Raise vbObjectError + 801, , "Las dimensiones no coinciden"
    End If
    actual = t.DataBodyRange.Value2
    For j = 1 To 10
        If t.ListColumns(j).Name <> original(1, j) Then Err.Raise vbObjectError + 802, , "Cabecera distinta"
    Next j
    For i = 2 To UBound(original, 1)
        clave = CLng(original(i, 1))
        If indice(clave) <> 0 Then Err.Raise vbObjectError + 803, , "El original tiene claves duplicadas"
        indice(clave) = i
    Next i
    For i = 1 To UBound(actual, 1)
        clave = CLng(actual(i, 1))
        fila = indice(clave)
        If fila = 0 Then Err.Raise vbObjectError + 804, , "Orden ausente o duplicada " & clave
        For j = 1 To 10
            If actual(i, j) <> original(fila, j) Then
                Err.Raise vbObjectError + 805, , "Orden " & clave & " con diferencia en " & original(1, j)
            End If
        Next j
        indice(clave) = 0
    Next i
    GenerarPDF
    Exit Sub
Fallo:
    Dim mensaje As String
    mensaje = Err.Description
    On Error Resume Next
    With ThisWorkbook.Worksheets("Registro")
        fila = .Cells(.Rows.Count, 1).End(xlUp).Row + 1
        .Cells(fila, 1).Value = Now
        .Cells(fila, 2).Value2 = "ERROR"
        .Cells(fila, 3).Resize(1, 2).Value2 = 0
        .Cells(fila, 5).Value2 = mensaje
    End With
    On Error GoTo 0
    MsgBox mensaje, vbExclamation
End Sub

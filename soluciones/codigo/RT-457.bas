Attribute VB_Name = "CierreBambu"
Option Explicit
' Importar este modulo en la copia .xlsm. Tabla Jornadas en hoja Datos.
' Columnas exactas y en orden: local_ba, dia, resultado.
Public Sub ValidarYCrearCierre()
    Dim tabla As ListObject, destino As Worksheet
    Dim vista As Variant, i As Long, tienda As Long, dia As Long, importe As Double
    Dim ya(1 To 5, 22 To 28) As Boolean, salida(1 To 6, 1 To 3) As Variant
    Dim total(1 To 5) As Double, rojo(1 To 5) As Long
    On Error GoTo Fallo
    Set tabla = ThisWorkbook.Worksheets("Datos").ListObjects("Jornadas")
    If tabla.ListRows.Count <> 35 Or tabla.ListColumns.Count <> 3 Then GoTo Invalido
    If tabla.ListColumns(1).Name <> "local_ba" Or tabla.ListColumns(2).Name <> "dia" Or tabla.ListColumns(3).Name <> "resultado" Then GoTo Invalido
    vista = tabla.DataBodyRange.Value2
    For i = 1 To 35
        If IsEmpty(vista(i, 1)) Or IsEmpty(vista(i, 2)) Or IsEmpty(vista(i, 3)) Then GoTo Invalido
        If Not IsNumeric(vista(i, 1)) Or Not IsNumeric(vista(i, 2)) Or Not IsNumeric(vista(i, 3)) Then GoTo Invalido
        tienda = CLng(vista(i, 1))
        dia = CLng(vista(i, 2))
        importe = CDbl(vista(i, 3))
        If tienda <> CDbl(vista(i, 1)) Or dia <> CDbl(vista(i, 2)) Or importe <> Fix(importe) Then GoTo Invalido
        If tienda < 1 Or tienda > 5 Or dia < 22 Or dia > 28 Then GoTo Invalido
        If ya(tienda, dia) Then GoTo Invalido
        ya(tienda, dia) = True
        total(tienda) = total(tienda) + importe
        If importe < 0 Then rojo(tienda) = rojo(tienda) + 1
    Next i
    salida(1, 1) = "local_ba"
    salida(1, 2) = "rojo"
    salida(1, 3) = "resultado"
    For tienda = 1 To 5
        salida(tienda + 1, 1) = tienda
        salida(tienda + 1, 2) = rojo(tienda)
        salida(tienda + 1, 3) = total(tienda)
    Next tienda
    If MsgBox("Crear una nueva hoja con el cierre validado?", vbYesNo + vbQuestion + vbDefaultButton2) <> vbYes Then Exit Sub
    Set destino = ThisWorkbook.Worksheets.Add(After:=ThisWorkbook.Sheets(ThisWorkbook.Sheets.Count))
    destino.Range("A1:C6").Value = salida
    destino.Columns("A:C").AutoFit
    Exit Sub
Invalido:
    MsgBox "Revisa claves, columnas e importes. No se ha publicado el cierre.", vbExclamation
    Exit Sub
Fallo:
    MsgBox "No se pudo completar el proceso. " & Err.Description, vbExclamation
End Sub

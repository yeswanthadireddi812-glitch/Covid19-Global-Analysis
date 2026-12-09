Option Explicit

Dim xl, wb, ws, filePath, lastRow, lastCol, i

filePath = "C:\Users\yeswa\COVID19_Analysis_Dashboard\reports\COVID19_Global_Analysis.xlsx"

Set xl = CreateObject("Excel.Application")
xl.Visible = False
xl.DisplayAlerts = False

Set wb = xl.Workbooks.Open(filePath)
Set ws = wb.Worksheets(1)


lastRow = ws.Cells(ws.Rows.Count, 1).End(-4162).Row
lastCol = ws.Cells(1, ws.Columns.Count).End(-4159).Column

' Format header
With ws.Range(ws.Cells(1, 1), ws.Cells(1, lastCol))
    .Font.Bold = True
    .Font.Color = RGB(255, 255, 255)
    .Interior.Color = RGB(31, 78, 121)
    .RowHeight = 28
    .WrapText = True
End With

' Format data
ws.Columns.AutoFit

For i = 1 To lastCol
    If ws.Columns(i).ColumnWidth > 28 Then
        ws.Columns(i).ColumnWidth = 28
    End If
Next

ws.Columns("D").NumberFormat = "dd-mmm-yyyy"
ws.Columns("E:F").NumberFormat = "#,##0"
ws.Columns("G").NumberFormat = "0.00"
ws.Columns("H:I").NumberFormat = "#,##0"

' Freeze header row
ws.Activate
xl.ActiveWindow.SplitRow = 1
xl.ActiveWindow.FreezePanes = True

' Apply table style if a table exists
If ws.ListObjects.Count > 0 Then
    ws.ListObjects(1).TableStyle = "TableStyleMedium2"
End If

wb.Save
wb.Close
xl.Quit

Set ws = Nothing
Set wb = Nothing
Set xl = Nothing

WScript.Echo "Excel report formatted successfully!"
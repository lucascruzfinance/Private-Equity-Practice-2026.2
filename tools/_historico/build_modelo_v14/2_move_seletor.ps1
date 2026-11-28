param($inp,$out)
$x=New-Object -ComObject Excel.Application; $x.Visible=$false; $x.DisplayAlerts=$false
$wb=$x.Workbooks.Open($inp)
$ws=$wb.Worksheets.Item("Scenarios")
[void]$ws.Rows("6:8").Insert()
[void]$ws.Range("C4:I4").Cut($ws.Range("C7"))
$x.CalculateFull()
$wb.SaveAs($out,51); $wb.Close($false); $x.Quit(); Write-Output "ok"

param($inp,$out,$media)
$x=New-Object -ComObject Excel.Application; $x.Visible=$false; $x.DisplayAlerts=$false
$wb=$x.Workbooks.Open($inp)
$cp=$wb.Worksheets.Item("Control Panel")
$mode="static (step2)"
$x.CalculateFull()
$wb.SaveAs($out,51); $wb.Close($false); $x.Quit(); Write-Output "icon mode: $mode"

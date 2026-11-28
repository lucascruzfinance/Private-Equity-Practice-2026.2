param($inp,$out)
$x=New-Object -ComObject Excel.Application; $x.Visible=$false; $x.DisplayAlerts=$false
$wb=$x.Workbooks.Open($inp)
foreach($n in @("Scenarios","Build-Up","BMOB Standalone Model","BMOB Valuation Standalone","Deal","Returns","Checks","Color Coding")){
  $ws=$wb.Worksheets.Item($n); [void]$ws.Columns(1).Insert() }
$x.CalculateFull()
$wb.SaveAs($out,51); $wb.Close($false); $x.Quit()
Write-Output "ok"

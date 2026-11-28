param($file,$outdir,$sheets)
$x=New-Object -ComObject Excel.Application; $x.Visible=$false; $x.DisplayAlerts=$false; $x.AskToUpdateLinks=$false
$wb=$x.Workbooks.Open($file,0,$true)
New-Item -ItemType Directory -Force $outdir | Out-Null
foreach($n in $sheets.Split('|')){
  try{ $ws=$wb.Worksheets.Item($n)
    $ur=$ws.UsedRange; $rows=[Math]::Min($ur.Row+$ur.Rows.Count-1,70); $cols=[Math]::Min($ur.Column+$ur.Columns.Count-1,16)
    $ws.PageSetup.PrintArea = $ws.Range($ws.Cells(1,1),$ws.Cells($rows,$cols)).Address()
    $ws.PageSetup.Zoom=$false; $ws.PageSetup.FitToPagesWide=1; $ws.PageSetup.FitToPagesTall=1; $ws.PageSetup.Orientation=2
    $safe=($n -replace '[^A-Za-z0-9]','_')
    $ws.ExportAsFixedFormat(0, (Join-Path $outdir "$safe.pdf"))
  } catch { Write-Output "ERR $n $_" } }
$wb.Close($false); $x.Quit()

# Aplica ops_v18.json sobre a v1.5 pelo Excel (COM), recalcula e salva a v1.8. Preserva imagens e formatação.
# Uso: powershell -File tools/build_modelo_v18/2_aplica_ops_v18.ps1 -inp <v1.5.xlsx> -out <v1.8.xlsx>
param($inp, $out)
$ops = Get-Content -Raw -Encoding UTF8 (Join-Path $PSScriptRoot "ops_v18.json") | ConvertFrom-Json
$x = New-Object -ComObject Excel.Application; $x.Visible = $false; $x.DisplayAlerts = $false
$wb = $x.Workbooks.Open($inp)
$x.Calculation = -4135   # manual durante a construção
$miss = [System.Reflection.Missing]::Value
function Get-Rng($ref) { $p = $ref.Split('!'); return ,$wb.Worksheets.Item($p[0]).Range($p[1]) }
$n = 0
foreach ($o in $ops) {
  try {
    switch ($o.op) {
      "addsheet" { $after = $wb.Worksheets.Item($o.after); $ns = $wb.Worksheets.Add($miss, $after); $ns.Name = $o.name }
      "inscols"  { [void]$wb.Worksheets.Item($o.sheet).Range($o.rng).EntireColumn.Insert() }
      "copy"     { $ws = $wb.Worksheets.Item($o.sheet); [void]$ws.Range($o.src).Copy($ws.Range($o.dst)) }
      "clear"    { [void]$wb.Worksheets.Item($o.sheet).Range($o.rng).ClearContents() }
      "set"      { $wb.Worksheets.Item($o.sheet).Range($o.cell).Formula = [string]$o.v }
      "nfcopy"   { (Get-Rng $o.dst).NumberFormat = (Get-Rng $o.src).NumberFormat }
      "table"    { $ws = $wb.Worksheets.Item($o.sheet); [void]$ws.Range($o.rng).Table($ws.Range($o.rowinput), $miss) }
      "table2"   { $ws = $wb.Worksheets.Item($o.sheet); [void]$ws.Range($o.rng).Table($ws.Range($o.rowinput), $ws.Range($o.colinput)) }
      "tablecol" { $ws = $wb.Worksheets.Item($o.sheet); [void]$ws.Range($o.rng).Table($miss, $ws.Range($o.colinput)) }
      "bold"     { $wb.Worksheets.Item($o.sheet).Range($o.rng).Font.Bold = $true }
      "colw"     { $ws = $wb.Worksheets.Item($o.sheet); $p = $o.col.Split(':')
                   if ($p.Count -eq 2) { $ws.Range("$($p[0])1:$($p[1])1").EntireColumn.ColumnWidth = $o.w }
                   else { $ws.Range("$($p[0])1").EntireColumn.ColumnWidth = $o.w } }
    }
    $n++
  } catch { Write-Output "ERRO op $n ($($o.op) $($o.sheet) $($o.cell)$($o.rng)$($o.dst)): $_"; $n++ }
}
$x.Calculation = -4105
$x.CalculateFull()
$wb.Worksheets.Item("Cover").Activate()
$wb.SaveAs($out, 51); $wb.Close($false); $x.Quit()
Write-Output "aplicadas $n operações -> $out"

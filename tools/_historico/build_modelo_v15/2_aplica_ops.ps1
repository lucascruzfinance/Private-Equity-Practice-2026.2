# Aplica ops_v15.json sobre a v1.4 pelo Excel (COM), recalcula e salva a v1.5. Preserva imagens e formatação.
# Uso: powershell -File tools/build_modelo_v15/2_aplica_ops.ps1 -inp <v1.4.xlsx> -out <v1.5.xlsx>
param($inp, $out)
$ops = Get-Content -Raw -Encoding UTF8 (Join-Path $PSScriptRoot "ops_v15.json") | ConvertFrom-Json
$x = New-Object -ComObject Excel.Application; $x.Visible = $false; $x.DisplayAlerts = $false
$wb = $x.Workbooks.Open($inp)
$miss = [System.Reflection.Missing]::Value
function Get-Rng($ref) { $p = $ref.Split('!'); return ,$wb.Worksheets.Item($p[0]).Range($p[1]) }
$n = 0
foreach ($o in $ops) {
  try {
    switch ($o.op) {
      "copy"   { $ws = $wb.Worksheets.Item($o.sheet); [void]$ws.Range($o.src).Copy($ws.Range($o.dst)) }
      "set"    { $wb.Worksheets.Item($o.sheet).Range($o.cell).Formula = [string]$o.v }
      "nf"     { $wb.Worksheets.Item($o.sheet).Range($o.rng).NumberFormat = $o.nf }
      "nfcopy" { (Get-Rng $o.dst).NumberFormat = (Get-Rng $o.src).NumberFormat }
      "plain"  { $r = $wb.Worksheets.Item($o.sheet).Range($o.rng); $r.Interior.Pattern = -4142
                 $r.Font.Color = $o.color; if ($o.italic) { $r.Font.Italic = $true } }
      "align"  { $wb.Worksheets.Item($o.sheet).Range($o.rng).HorizontalAlignment = $o.h }
      "table"  { $ws = $wb.Worksheets.Item($o.sheet); [void]$ws.Range($o.rng).Table($ws.Range($o.rowinput), $miss) }
    }
    $n++
  } catch { Write-Output "ERRO op $n ($($o.op) $($o.sheet) $($o.cell)$($o.rng)$($o.dst)): $_"; $n++ }
}
$x.Calculation = -4105   # automático, inclusive tabelas de dados
$x.CalculateFull()
$wb.Worksheets.Item("Cover").Activate()
$wb.SaveAs($out, 51); $wb.Close($false); $x.Quit()
Write-Output "aplicadas $n operações -> $out"

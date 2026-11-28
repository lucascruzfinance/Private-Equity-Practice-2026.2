$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$source = Join-Path $root 'Modelo_BMOB3\_historico\Modelo_BMOB3_v0.8.xlsx'
$target = Join-Path $root 'Modelo_BMOB3\_historico\Modelo_BMOB3_v1.0.xlsx'
if (Test-Path -LiteralPath $target) { throw "Refusing to overwrite $target" }
Copy-Item -LiteralPath $source -Destination $target

# Hologic reference: Cover, Control Panel, Scenarios, Build-Up, Standalone Model,
# Valuation, Value Creation divider, Transaction and Returns. This is a visual and
# navigation port only: no v0.8 economic formula or assumption is changed.
$navy = 5382940       # RGB 1C1352 in Excel BGR
$purple = 8925228     # RGB 2C3088 in Excel BGR
$blue = 11219992      # RGB 1834AC in Excel BGR
$teal = 11837245      # RGB 3D9FB3 in Excel BGR
$light = 15921906
$yellow = 13431551
$white = 16777215
$xlCenter = -4108
$xlLeft = -4131
$xlTop = -4160
$xlPasteValues = -4163

function Set-Text($sheet, $address, $value, $bold=$false, $color=$null, $fill=$null, $size=9) {
    $c = $sheet.Range($address)
    $c.Value2 = $value
    $c.Font.Name = 'Moderat'
    $c.Font.Size = $size
    $c.Font.Bold = $bold
    if ($null -ne $color) { $c.Font.Color = $color }
    if ($null -ne $fill) { $c.Interior.Color = $fill }
    return $c
}
function Set-Formula($sheet, $address, $formula, $format='0.0;[Red](0.0);-') {
    $c = $sheet.Range($address)
    $c.Formula = $formula
    $c.Font.Name = 'Moderat'
    $c.Font.Size = 9
    $c.Font.Color = 32768 # green cross-sheet link
    $c.NumberFormat = $format
    return $c
}
function Set-RowHeader($sheet, $range, $text) {
    $r = $sheet.Range($range)
    $r.Merge()
    $r.Value2 = $text
    $r.Font.Name = 'Moderat'
    $r.Font.Size = 9
    $r.Font.Bold = $true
    $r.Font.Color = $white
    $r.Interior.Color = $purple
    $r.HorizontalAlignment = $xlLeft
}
function Set-SectionHeader($sheet, $range, $text) {
    $r = $sheet.Range($range)
    $r.Merge()
    $r.Value2 = $text
    $r.Font.Name = 'Moderat'
    $r.Font.Size = 9
    $r.Font.Bold = $true
    $r.Font.Color = 0
    $r.Interior.Color = $light
}
function New-FrontSheet($wb, $name) {
    $ws = $wb.Worksheets.Add()
    $ws.Move($wb.Worksheets.Item('INDEX'))
    $ws.Name = $name
    $ws.Activate()
    $excel.ActiveWindow.DisplayGridlines = $false
    $excel.ActiveWindow.Zoom = 85
    $ws.Cells.Font.Name = 'Moderat'
    $ws.Cells.Font.Size = 9
    $ws.Tab.Color = $purple
    foreach ($col in @('A','B')) { $ws.Columns.Item($col).ColumnWidth = 3 }
    $ws.Columns.Item('C').ColumnWidth = 34
    $ws.Columns.Item('D').ColumnWidth = 12
    foreach ($col in @('E','F','G','H','I','J')) { $ws.Columns.Item($col).ColumnWidth = 12 }
    return $ws
}
function Set-SheetHeader($ws, $title, $subtitle) {
    $ws.Range('C2:J2').Merge()
    Set-Text $ws 'C2' $title $true $navy $null 14 | Out-Null
    $ws.Range('C3:J3').Merge()
    Set-Text $ws 'C3' $subtitle $false 8355711 $null 9 | Out-Null
    $ws.Range('A6:B6').Merge()
    Set-Text $ws 'A6' 'w' $true $blue $null 10 | Out-Null
    $ws.Range('A6').Font.Name = 'Wingdings'
    $ws.Range('C6:J6').Interior.Color = $purple
    $ws.Range('C6:J6').Font.Color = $white
    $ws.Range('C6:J6').Font.Bold = $true
    $ws.Range('C6:J6').HorizontalAlignment = $xlCenter
}

$excel = New-Object -ComObject Excel.Application
$excel.Visible = $false
$excel.DisplayAlerts = $false
try {
    $wb = $excel.Workbooks.Open($target, 0, $false)
    foreach ($sheet in $wb.Worksheets) {
        $sheet.Activate(); $excel.ActiveWindow.DisplayGridlines = $false
        $excel.ActiveWindow.Zoom = if ($sheet.Name -eq 'GRAF') { 75 } elseif ($sheet.Name -eq 'Premissas') { 80 } else { 85 }
        $sheet.UsedRange.Font.Name = 'Moderat'
        $sheet.UsedRange.Font.Size = 9
    }

    # Rebuild v0.8 cover in Hologic's clean investment-case format.
    $cover = $wb.Worksheets.Item('00_Capa')
    $cover.Range('A1:J30').Clear()
    $cover.Activate(); $excel.ActiveWindow.DisplayGridlines = $false; $excel.ActiveWindow.Zoom = 110
    $cover.Range('D5:J5').Merge(); Set-Text $cover 'D5' 'BEMOBI (B3: BMOB3)' $true $navy $null 20 | Out-Null
    $cover.Range('D6:J6').Merge(); Set-Text $cover 'D6' 'Private Equity Investment Case - all-equity conditional secondary' $false 8355711 $null 10 | Out-Null
    $cover.Range('D9:E9').Merge(); Set-Text $cover 'D9' 'PRIVATE EQUITY INVESTMENT THESIS' $true $white $purple 10 | Out-Null
    $cover.Range('D10:E16').Merge(); Set-Text $cover 'D10' 'A payment platform can compound value only if a material shareholder changes payout discipline, protects float and proves the TPV ramp. Rights, seller willingness and price protection remain closing conditions.' $false 0 $light 10 | Out-Null
    $cover.Range('D10').WrapText = $true
    $cover.Range('F9:J9').Merge(); Set-Text $cover 'F9' 'KEY REFERENCE METRICS' $true $white $purple 10 | Out-Null
    $labels = @('Company Name:','Ticker:','Reference Price:','Market Cap:','Entry EV / EBITDA:','Sponsor MOIC:','Sponsor XIRR:','Data Cut:')
    $values = @('Bemobi S.A.','BMOB3',"='Premissas'!F20","='Aporte'!B7","='Aporte'!B15","='Returns'!B32","='Returns'!B33",'2T26')
    for ($i=0; $i -lt $labels.Count; $i++) {
        $row = 10 + $i
        Set-Text $cover "F$row" $labels[$i] $true 0 $null 9 | Out-Null
        if ($i -ge 2 -and $i -le 6) {
            $fmt = if ($i -eq 2) {'R$ #,##0.00;[Red](R$ #,##0.00);-'} elseif ($i -eq 3) {'R$ #,##0.0;[Red](R$ #,##0.0);-'} elseif ($i -eq 4 -or $i -eq 5) {'0.00"x"'} else {'0.0%'}
            Set-Formula $cover "I$row" $values[$i] $fmt | Out-Null
        } else { Set-Text $cover "I$row" $values[$i] $false 0 $null 9 | Out-Null }
    }
    $cover.Range('D18:J18').Merge(); Set-Text $cover 'D18' 'MODEL DISCIPLINE' $true $white $purple 10 | Out-Null
    $cover.Range('D19:J22').Merge(); Set-Text $cover 'D19' 'Blue = hardcode or analyst assumption. Green = internal sheet link. Black = formula. All projected items are [est]. The investment case is technically controlled, but legal, commercial and transaction diligence is still open.' $false 0 $light 9 | Out-Null
    foreach ($col in @('A','B','C')) { $cover.Columns.Item($col).ColumnWidth = 4 }
    $cover.Columns.Item('D').ColumnWidth = 20; $cover.Columns.Item('E').ColumnWidth = 8; $cover.Columns.Item('F').ColumnWidth = 20; $cover.Columns.Item('I').ColumnWidth = 16

    # Existing work order becomes the visual control panel while retaining all open diligence items.
    $panel = $wb.Worksheets.Item('01_ToDo')
    $panel.Range('A1:G1').UnMerge(); $panel.Range('A1:K1').Merge(); Set-Text $panel 'A1' 'PAINEL DE CONTROLE E DILIGÊNCIA' $true $white $navy 15 | Out-Null
    $panel.Range('A2:K2').UnMerge(); $panel.Range('A2:K2').Merge(); Set-Text $panel 'A2' 'Modelo v0.9 - arquitetura visual inspirada no Hologic; economia, fórmulas e fonte de verdade preservadas.' $false 8355711 $null 9 | Out-Null
    Set-Text $panel 'I5' 'CASO' $true $white $purple 9 | Out-Null; Set-Text $panel 'J5' 'MOIC' $true $white $purple 9 | Out-Null; Set-Text $panel 'K5' 'XIRR' $true $white $purple 9 | Out-Null
    $cases = @(@('Bear',"='Returns'!B52","='Returns'!B53"),@('Base',"='Returns'!B32","='Returns'!B33"),@('Bull',"='Returns'!B72","='Returns'!B73"))
    for ($i=0;$i -lt 3;$i++) { $r=6+$i; Set-Text $panel "I$r" $cases[$i][0] $true 0 $light 9 | Out-Null; Set-Formula $panel "J$r" $cases[$i][1] '0.00x' | Out-Null; Set-Formula $panel "K$r" $cases[$i][2] '0.0%' | Out-Null }
    $panel.Columns.Item('H').ColumnWidth = 3; $panel.Columns.Item('I').ColumnWidth = 12; $panel.Columns.Item('J').ColumnWidth = 12; $panel.Columns.Item('K').ColumnWidth = 12

    # Front-end model architecture in the exact order used by the Hologic reference.
    $scenario = New-FrontSheet $wb '02_Cenarios'; Set-SheetHeader $scenario 'CENÁRIOS' 'Bear, Base e Bull mostram inputs explícitos e o output associado; não são probabilidades.'
    Set-Text $scenario 'C6' 'Driver' $true $white $purple 9 | Out-Null; Set-Text $scenario 'D6' 'Unidade' $true $white $purple 9 | Out-Null
    foreach ($x in @(@('E6','Bear'),@('G6','Base'),@('I6','Bull'))) { Set-Text $scenario $x[0] $x[1] $true $white $purple 9 | Out-Null }
    $scenarioRows=@(@('Múltiplo de saída','x',"='Premissas'!F13","='Premissas'!G13","='Premissas'!H13",'0.0x'),@('Ke nominal','%',"='Premissas'!F15","='Premissas'!G15","='Premissas'!H15",'0.0%'),@('Crescimento terminal','%',"='Premissas'!F16","='Premissas'!G16","='Premissas'!H16",'0.0%'),@('Take rate digital','%',"='Premissas'!F38","='Premissas'!G38","='Premissas'!H38",'0.0%'),@('Wallet penetration','%',"='Premissas'!F39","='Premissas'!G39","='Premissas'!H39",'0.0%'),@('MOIC do fundo','x',"='Returns'!B52","='Returns'!B32","='Returns'!B72",'0.00x'),@('XIRR do fundo','%',"='Returns'!B53","='Returns'!B33","='Returns'!B73",'0.0%'))
    for($i=0;$i-lt$scenarioRows.Count;$i++){ $r=8+$i; Set-Text $scenario "C$r" $scenarioRows[$i][0] ($i-ge5) 0 $null 9|Out-Null;Set-Text $scenario "D$r" $scenarioRows[$i][1] $false 8355711 $null 9|Out-Null;foreach($c in 0..2){Set-Formula $scenario ([char](69+$c*2)+$r) $scenarioRows[$i][2+$c] $scenarioRows[$i][5]|Out-Null}}

    $divider = New-FrontSheet $wb '03_Modelo >>'; $divider.Range('C8:J12').Merge(); Set-Text $divider 'C8' 'MODELO OPERACIONAL E VALUATION' $true $white $navy 18 | Out-Null; $divider.Range('C13:J15').Merge(); Set-Text $divider 'C13' 'O build-up separa os cinco motores; o modelo integrado transforma-os em EBITDA normalizado, FCFE e equity value.' $false 0 $light 10 | Out-Null

    $build = New-FrontSheet $wb '04_BuildUp'; Set-SheetHeader $build 'BUILD-UP' 'Cinco motores separados; projeção [est] com premissas centralizadas na aba Premissas.'
    foreach($i in 0..5){ Set-Text $build ([char](69+$i)+'6') ("20"+(26+$i)+'E') $true $white $purple 9 | Out-Null }
    $buildRows=@(@('Pagamentos orgânico',25),@('Paytime white-label',26),@('SaaS',27),@('Microfinanças',28),@('Assinaturas',29),@('Receita líquida total',30),@('EBITDA ajustado',34),@('EBITDA normalizado',37),@('TPV',42))
    for($i=0;$i-lt$buildRows.Count;$i++){
        $r=8+$i; $unit = if($buildRows[$i][0] -eq 'TPV'){'R$ bi'}else{'R$ mm'}; $format = if($buildRows[$i][0] -eq 'TPV'){'0.0'}else{'0.0;[Red](0.0);-'}
        Set-Text $build "C$r" $buildRows[$i][0] ($i-ge5) 0 $null 9|Out-Null; Set-Text $build "D$r" $unit $false 8355711 $null 9|Out-Null
        for($c=0;$c-lt6;$c++){Set-Formula $build ([char](69+$c)+$r) ("='Projecao'!"+[char](66+$c)+$buildRows[$i][1]) $format|Out-Null}
    }

    $model = New-FrontSheet $wb '05_Modelo_Integrado'; Set-SheetHeader $model 'MODELO INTEGRADO' 'DRE normalizada, FCFE e balanço econômico de valuation; não é uma DFP estatutária projetada.'
    foreach($i in 0..5){ Set-Text $model ([char](69+$i)+'6') ("20"+(26+$i)+'E') $true $white $purple 9 | Out-Null }
    $modelRows=@(@('Receita líquida',7),@('EBITDA ajustado',8),@('Add-backs',9),@('EBITDA normalizado',10),@('EBIT normalizado',12),@('Lucro atribuível',16),@('FCFE antes da distribuição',22),@('Distribuição',23),@('Caixa bruto final',26),@('Check de caixa',27))
    for($i=0;$i-lt$modelRows.Count;$i++){ $r=8+$i; Set-Text $model "C$r" $modelRows[$i][0] ($i-eq3 -or $i-eq6 -or $i-eq9) 0 $null 9|Out-Null; Set-Text $model "D$r" 'R$ mm' $false 8355711 $null 9|Out-Null; for($c=0;$c-lt6;$c++){Set-Formula $model ([char](69+$c)+$r) ("='Model_3Stmt'!"+[char](66+$c)+$modelRows[$i][1]) '0.0;[Red](0.0);-'|Out-Null}}

    $val = New-FrontSheet $wb '06_Valuation'; Set-SheetHeader $val 'VALUATION STANDALONE' 'DCF por FCFE em BRL nominal e referência de mercado; premissas e sensitivities permanecem explícitas.'
    $valRows=@(@('Equity value DCF','R$ mm',"='DCF_FCFE'!B16",'0.0;[Red](0.0);-'),@('Valor por ação ex-tesouraria','R$/ação',"='DCF_FCFE'!B17",'R$ #,##0.00;[Red](R$ #,##0.00);-'),@('Desconto vs preço de referência','%',"='DCF_FCFE'!B18",'0.0%'),@('Market cap','R$ mm',"='Aporte'!B7",'0.0;[Red](0.0);-'),@('EV / EBITDA normalizado 2026E','x',"='Aporte'!B15",'0.0x'))
    Set-RowHeader $val 'C7:F7' 'REFERÊNCIAS DE VALUATION'
    for($i=0;$i-lt$valRows.Count;$i++){ $r=9+$i;Set-Text $val "C$r" $valRows[$i][0] $false 0 $null 9|Out-Null;Set-Text $val "D$r" $valRows[$i][1] $false 8355711 $null 9|Out-Null;Set-Formula $val "E$r" $valRows[$i][2] $valRows[$i][3]|Out-Null }
    Set-RowHeader $val 'C17:H17' 'SENSIBILIDADE DCF - Ke x g'; for($i=0;$i-lt5;$i++){Set-Text $val ([char](68+$i)+'18') ((2+$i).ToString()+'%') $true $white $purple 9|Out-Null};for($r=0;$r-lt5;$r++){Set-Formula $val ('C'+(19+$r)) ("='DCF_FCFE'!A"+(23+$r)) '0.0%'|Out-Null;for($c=0;$c-lt5;$c++){Set-Formula $val ([char](68+$c)+(19+$r)) ("='DCF_FCFE'!"+[char](66+$c)+(23+$r)) '0.0;[Red](0.0);-'|Out-Null}}

    $divider2 = New-FrontSheet $wb '07_Valor >>'; $divider2.Range('C8:J12').Merge(); Set-Text $divider2 'C8' 'VALUE CREATION, TRANSACTION AND RETURNS' $true $white $navy 18 | Out-Null; $divider2.Range('C13:J15').Merge(); Set-Text $divider2 'C13' 'Crescimento, margem e caixa explicam o retorno; múltiplo é zero no caso-base e dívida de aquisição é zero.' $false 0 $light 10 | Out-Null

    $trans = New-FrontSheet $wb '08_Transacao'; Set-SheetHeader $trans 'TRANSACTION' 'Secondary condicional no bloco Otello; Sources and Uses 100% equity e bridge de preço com proteções.'
    $transRows=@(@('Participação legal adquirida','%',"='Aporte'!B28",'0.0%'),@('Preço por ação','R$/ação',"='Aporte'!B31",'R$ #,##0.00;[Red](R$ #,##0.00);-'),@('Compra secundária do bloco','R$ mm',"='Aporte'!B32",'0.0;[Red](0.0);-'),@('Custos de transação','R$ mm',"='Aporte'!B33",'0.0;[Red](0.0);-'),@('Total de usos','R$ mm',"='Aporte'!B34",'0.0;[Red](0.0);-'),@('Equity do fundo','R$ mm',"='Aporte'!B35",'0.0;[Red](0.0);-'),@('Dívida de aquisição','R$ mm',"='Aporte'!B36",'0.0;[Red](0.0);-'),@('Contingências sem provisão','R$ mm',"='Aporte'!B109",'0.0;[Red](0.0);-'))
    Set-RowHeader $trans 'C7:F7' 'SOURCES AND USES';for($i=0;$i-lt$transRows.Count;$i++){ $r=9+$i;Set-Text $trans "C$r" $transRows[$i][0] ($i-eq4 -or $i-eq5) 0 $null 9|Out-Null;Set-Text $trans "D$r" $transRows[$i][1] $false 8355711 $null 9|Out-Null;Set-Formula $trans "E$r" $transRows[$i][2] $transRows[$i][3]|Out-Null }

    $ret = New-FrontSheet $wb '09_Retornos'; Set-SheetHeader $ret 'RETURNS' 'Ledger do sponsor após fees; MOIC e XIRR usam os mesmos fluxos e participação econômica ex-tesouraria.'
    Set-RowHeader $ret 'C7:J7' 'RETORNO DO FUNDO POR CENÁRIO';foreach($x in @(@('C9','Caso'),@('D9','MOIC'),@('E9','XIRR'),@('F9','Check'),@('H9','Participação legal'),@('I9','Participação econômica'))){Set-Text $ret $x[0] $x[1] $true $white $purple 9|Out-Null}
    $returnRows=@(@('Bear',"='Returns'!B52","='Returns'!B53"),@('Base',"='Returns'!B32","='Returns'!B33"),@('Bull',"='Returns'!B72","='Returns'!B73"));for($i=0;$i-lt3;$i++){$r=10+$i;Set-Text $ret "C$r" $returnRows[$i][0] $true 0 $light 9|Out-Null;Set-Formula $ret "D$r" $returnRows[$i][1] '0.00x'|Out-Null;Set-Formula $ret "E$r" $returnRows[$i][2] '0.0%'|Out-Null;Set-Text $ret "F$r" 'Após fees' $false 8355711 $null 9|Out-Null};Set-Formula $ret 'H10' "='Returns'!B9" '0.0%'|Out-Null;Set-Formula $ret 'I10' "='Returns'!B10" '0.0%'|Out-Null
    Set-RowHeader $ret 'C16:J16' 'PONTE DE CRIAÇÃO DE VALOR - CASO BASE';$valueRows=@(@('Crescimento','R$ mm',"='Aporte'!B89"),@('Margem','R$ mm',"='Aporte'!B90"),@('Caixa','R$ mm',"='Aporte'!B91"),@('Múltiplo','R$ mm',"='Aporte'!B92"),@('Criação de valor total','R$ mm',"='Aporte'!B93"));for($i=0;$i-lt$valueRows.Count;$i++){$r=18+$i;Set-Text $ret "C$r" $valueRows[$i][0] ($i-eq4) 0 $null 9|Out-Null;Set-Text $ret "D$r" $valueRows[$i][1] $false 8355711 $null 9|Out-Null;Set-Formula $ret "E$r" $valueRows[$i][2] '0.0;[Red](0.0);-'|Out-Null}

    # Backend sheets retain data but receive Hologic-style hierarchy and readable zoom.
    foreach($name in @('H_Anual','H_Trim','Custos','QoE','Balanco','Governanca','Mercado','ROIC','Premissas','Projecao','Model_3Stmt','Aporte','Returns','DCF_FCFE','Sensibilidade','Checks','GRAF','INDEX')) {
        $ws=$wb.Worksheets.Item($name); $ws.Activate(); $excel.ActiveWindow.DisplayGridlines=$false
        $last=[Math]::Max(6,$ws.UsedRange.Columns.Count); $lastLetter=[char](64+[Math]::Min(26,$last))
        $ws.Range("A1:$lastLetter`1").Interior.Color=$navy; $ws.Range("A1:$lastLetter`1").Font.Color=$white; $ws.Range("A1:$lastLetter`1").Font.Bold=$true; $ws.Rows.Item(1).RowHeight=20
        $ws.Range("A2:$lastLetter`2").Font.Color=8355711; $ws.Range("A2:$lastLetter`2").Font.Italic=$true
        $ws.Tab.Color=$teal
    }
    $wb.Worksheets.Item('00_Capa').Tab.Color=$navy; $wb.Worksheets.Item('01_ToDo').Tab.Color=$purple
    $excel.Calculation=-4105; $excel.CalculateFullRebuild(); $wb.Save(); $wb.Close($true)
    Write-Output "Created native Excel model: $target"
} finally {
    if ($wb) { try { $wb.Close($false) } catch {} }
    $excel.Quit(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($excel)
    [GC]::Collect(); [GC]::WaitForPendingFinalizers()
}

# Build da `Modelo_BMOB3_v1.5.xlsx` (correções de modelo sobre a v1.4, 20/11/2026)

A v1.5 é a v1.4 com três correções de método; formatação Hologic e imagens preservadas (edição só pelo Excel, via COM).

| Passo | Script | O que faz |
|---|---|---|
| 1 | `python tools/build_modelo_v15/1_spec_v15.py` | gera `ops_v15.json` (operações declarativas) |
| 2 | `powershell -File tools/build_modelo_v15/2_aplica_ops.ps1 -inp <v1.4> -out <v1.5>` | aplica pelo Excel, recalcula (inclusive tabelas de dados) e salva |
| 3 | `tools/build_modelo_v14/5_renderiza.ps1` + `pdftoppm` | prints em `Modelo_BMOB3/qa_v15/` |

**Correções**
1. **Bear/Bull rodados de verdade.** `Scenarios!C100:I113`: tabela de dados What-If (entrada de linha = `F7`, o seletor)
   roda o modelo inteiro nos três casos. Antes, `Returns` usava EBITDA base × 0,72 / × 1,22 e o caixa de saída do base.
   `Returns!D25:G27` e a matriz caso × múltiplo (`D68:H70`) leem dessa tabela.
2. **Ponte de valor fechada.** `Returns!C34:F40`: crescimento de receita (à margem e múltiplo de entrada) + expansão de
   margem + caixa + múltiplo + taxas = ganho do fundo (check em `D40`). Antes a margem era zero e as taxas ficavam de fora.
3. **Checks novos** (`Checks!14:16`): ponte = ganho; Bear < Base < Bull; caso selecionado = linha da tabela.

**Lição:** pelo COM do PowerShell, `NumberFormat` literal é reinterpretado no locale pt-BR (`#,##0.0` vira `#.##00`).
Copiar o formato de uma célula correta (`nfcopy`), nunca escrever o código.

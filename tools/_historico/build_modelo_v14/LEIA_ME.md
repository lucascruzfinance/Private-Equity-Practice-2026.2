# Build da `Modelo_BMOB3_v1.4.xlsx` (formatação Hologic + realce de projeção da Tigre)

A v1.4 é a **v1.3 com a mesma economia** (1.182 valores conferidos, 0 diferença; seletor testado nos 3 casos)
e a gramática visual do `referencias_pe/excels/Hologic - Modelo.xlsx`. Ordem, numa pasta de trabalho fora do repo:

| Passo | Script | Motor | O que faz |
|---|---|---|---|
| 1 | `1_insere_coluna.ps1 -inp v1.3 -out v14_stage1.xlsx` | Excel (COM) | insere a coluna A nas 8 abas de modelo; o Excel reescreve todas as referências |
| 2 | `2_move_seletor.ps1 -inp v14_stage1.xlsx -out v14_stage1b.xlsx` | Excel (COM) | abre 3 linhas no topo de `Scenarios` e recorta o seletor para a linha 7 (55 referências atualizadas) |
| 3 | `3_formata_hologic.py` (`BMOB_V14_WORK=<pasta>`) | openpyxl | faixa com logo, marcadores, `[unidades]`, formatos, cores, capa, Control Panel, divisórias |
| 4 | `4_recalcula_salva.ps1 -inp v14_stage2.xlsx -out Modelo_BMOB3_v1.4.xlsx` | Excel (COM) | recalcula com o motor real e salva |
| 5 | `5_renderiza.ps1 -file ... -outdir ... -sheets "A\|B"` | Excel (COM) | exporta abas para PDF (QA visual em `Modelo_BMOB3/qa_v14/`) |

Lição do build: ao mudar o congelamento de painéis no openpyxl, **zere `sheet_view.pane` e `selection`** antes;
seleções órfãs fazem o Excel recusar o arquivo. O Excel desta máquina não aceita imagem por COM, então o ícone do
Control Panel é fixo (o nome do cenário acima dele é dinâmico).

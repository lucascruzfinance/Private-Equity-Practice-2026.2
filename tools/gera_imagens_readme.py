"""Gera as imagens de docs/img/ (slides do deck, gráficos do modelo e páginas de fonte) usadas nos READMEs.
Rodar da raiz: python tools/gera_imagens_readme.py
Le o deck vFinal, o Modelo_BMOB3.xlsx (valores salvos) e tres paginas de fontes; nao altera nenhum arquivo-fonte.
Os prints dos slides (slide_NN.png) sao gerados no bloco final.
"""
import pdfplumber, openpyxl, re
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
O="docs/img/"
# --- prints das fontes
src=[("fontes_bemobi/Apresentacao_de_resultados/Apresentação de Resultados 2T26.pdf",18,"fonte_2T26_pag18_wallet.png"),
     ("fontes_bemobi/Outros_BMOB3/Bemobi Day 2025 - Apresentação.pdf",77,"fonte_BemobiDay_pag77_penetracao.png"),
     ("fontes_bemobi/Outros_BMOB3/Estatuto_Social_Bemobi.pdf",13,"fonte_Estatuto_pag13_art43.png"),("fontes_bemobi/Outros_BMOB3/Estatuto_Social_Bemobi.pdf",12,"fonte_Estatuto_pag12_art42.png")]
for f,p,n in src:
    with pdfplumber.open(f) as pdf:
        pg=pdf.pages[p-1]; pg.to_image(resolution=110).save(O+n)
        if "Estatuto" in f:
            t=pg.extract_text(); i=t.find("Artigo 42"); i = i if i>=0 else t.find("Art. 42")
            print("ESTATUTO:", t[max(0,i-50):i+1400] if i>=0 else t[:600])
wb=openpyxl.load_workbook("Modelo_BMOB3.xlsx",data_only=True,read_only=True)
R=wb["Returns"]; v=lambda ws,c: wb[ws][c].value
B="#1414FF"; G="#B5B5B5"; L="#8FC1FF"; RED="#C0392B"
plt.rcParams.update({"text.parse_math":False,"font.family":"Arial","font.size":10,"axes.spines.top":False,"axes.spines.right":False})
def foot(ax,txt): ax.figure.text(0.01,0.01,txt,fontsize=7.5,color="#555")
def wf(ax,labels,vals,start_total=True,fmt="{:.2f}",base=0):
    cum=0; 
    for i,(lab,val) in enumerate(zip(labels,vals)):
        if i==0 or i==len(vals)-1:
            ax.bar(i,val,color=B if i==len(vals)-1 else G); ax.text(i,val+0.2,fmt.format(val).replace(".",","),ha="center",fontweight="bold"); cum=val if i==0 else cum
        else:
            ax.bar(i,val,bottom=cum,color=L if val>=0 else RED); ax.text(i,cum+max(val,0)+0.2,("+" if val>=0 else "")+fmt.format(val).replace(".",","),ha="center"); cum+=val
    ax.set_xticks(range(len(labels))); ax.set_xticklabels(labels,fontsize=9)
# 1 escada da TIR
st=v("Atribuição TIR","F9")*100; t1=(v("Atribuição TIR","G9")-v("Atribuição TIR","F9"))*100; t2=(v("Atribuição TIR","H9")-v("Atribuição TIR","G9"))*100
t3=(v("Atribuição TIR","I9")-v("Atribuição TIR","H9"))*100; t4=v("Teses","I36")*100; tot=v("Teses","I34")*100
fig,ax=plt.subplots(figsize=(9,4.6)); wf(ax,["Standalone\n(sem o fundo)","1 Tier-1\nWallet Share\n(volume)","2 Recurring\nPayments\n(preço)","3 Cross-\nSelling\n(margem)","4 Consolidation\nPlatform\n(capital)","Com as\nquatro teses"],[st,t1,t2,t3,t4,tot])
ax.set_ylim(0,27); ax.set_ylabel("TIR nominal do fundo, %"); ax.set_title("Escada da TIR: de 17,3% para 24,4% (+7,1 p.p.), saída 2032 a 6,67x",loc="left",fontweight="bold")
foot(ax,"Fonte: Modelo_BMOB3.xlsx v5, Atribuição TIR!F9:I9 e Teses!I34:I36. Ordem do modelo: volume → preço → margem → capital (outra ordem muda o tamanho das barras, não o total)."); fig.tight_layout(rect=(0,0.04,1,1)); fig.savefig(O+"g01_escada_tir.png",dpi=130); plt.close()
print("escada",round(st,2),round(t1,2),round(t2,2),round(t3,2),round(t4,2),round(tot,2))
# 2 TIR por fonte
src_lab=["Geração de\nEBITDA","Expansão de\nmúltiplo","Caixa retido /\npassivo na saída","Dividendos","Taxas de\nentrada"]
rows=[89,92,90,91,93]; E=[R[f"E{r}"].value*100 for r in rows]; F=[(R[f"K{r}"].value-R[f"E{r}"].value)*100 for r in rows]
fig,ax=plt.subplots(figsize=(9,4.4)); x=np.arange(5); ax.bar(x-0.2,E,0.4,color=G,label="Standalone (17,28%)"); ax.bar(x+0.2,F,0.4,color=B,label="Incremental das teses (+7,08)")
for i in range(5):
    ax.text(x[i]-0.2,E[i]+(0.3 if E[i]>=0 else -0.9),f"{E[i]:.2f}".replace(".",","),ha="center",fontsize=9); ax.text(x[i]+0.2,F[i]+(0.3 if F[i]>=0 else -0.6),f"{F[i]:+.2f}".replace(".",","),ha="center",fontsize=9)
ax.axhline(0,color="k",lw=0.8); ax.set_ylim(-4,12.8); ax.set_xticks(x); ax.set_xticklabels(src_lab); ax.set_ylabel("p.p. de TIR"); ax.legend(frameon=False)
ax.set_title("De onde vem cada ponto da TIR: EBITDA e dividendos, zero de múltiplo",loc="left",fontweight="bold")
foot(ax,"Fonte: Modelo_BMOB3.xlsx v5, Returns!E89:K93 (soma = 24,36%; checks Returns!I96:K96 = 0)."); fig.tight_layout(rect=(0,0.04,1,1)); fig.savefig(O+"g02_tir_por_fonte.png",dpi=130); plt.close()
print("fontes",[round(a,2) for a in E],[round(b,2) for b in F])
# 3 fluxo do fundo
D=wb["Deal e Retornos"]; yrs=["2027","2028","2029","2030","2031","2032"]
op=[D[c+"33"].value for c in "HIJKLM"]; al=[D[c+"38"].value for c in "HIJKLM"]; al_div=al[:-1]+[125.0]
exit_op=D["M34"].value; exit_all=al[-1]-125.0
fig,ax=plt.subplots(figsize=(9,4.4)); x=np.arange(7)
ax.bar(x-0.2,op+[exit_op],0.4,color=G,label="Só as teses operacionais (3,10x / 22,5%)"); ax.bar(x+0.2,al_div+[exit_all],0.4,color=B,label="Com as quatro teses (3,01x / 24,4%)")
for i,(a,b) in enumerate(zip(op+[exit_op],al_div+[exit_all])): ax.text(i-0.2,a+20,f"{a:.0f}",ha="center",fontsize=8.5); ax.text(i+0.2,b+20,f"{b:.0f}",ha="center",fontsize=8.5,color=B)
ax.set_xticks(x); ax.set_xticklabels(yrs+["Saída\ndez/32"]); ax.set_ylabel("R$ milhões, fração do fundo (39,22%)"); ax.legend(frameon=False,loc="upper left")
ax.set_title("O que o fundo recebe: a tese 4 antecipa caixa em 2027 e reduz a saída",loc="left",fontweight="bold")
foot(ax,"Fonte: Modelo_BMOB3.xlsx v5, Deal e Retornos!H33:M34 e G38:M38; dividendo 2032 com as teses = R$125,0 mm. Cheque de entrada: −R$789,1 mm (01/01/2027)."); fig.tight_layout(rect=(0,0.04,1,1)); fig.savefig(O+"g03_fluxo_fundo.png",dpi=130); plt.close()
print("fluxo op",[round(a,1) for a in op],round(exit_op,1),"all",[round(a,1) for a in al_div],round(exit_all,1),"soma div op/all",round(sum(op),1),round(sum(al_div),1))
# 4 heatmap
grid=[[R.cell(row=r,column=c).value for c in range(14,20)] for r in range(57,62)]
cols=["5,0x","5,5x","6,0x","6,67x","7,5x","8,5x"]; rws=["−10%","0%","+10%","+20%","+30%"]
fig,ax=plt.subplots(figsize=(8,3.8)); a=np.array(grid)*100; im=ax.imshow(a,cmap="RdYlGn",vmin=12,vmax=32,aspect="auto")
for i in range(5):
    for j in range(6): ax.text(j,i,f"{a[i,j]:.1f}%".replace(".",","),ha="center",va="center",fontsize=9,fontweight="bold" if (i==1 and j==3) else None)
ax.set_xticks(range(6)); ax.set_xticklabels(cols); ax.set_yticks(range(5)); ax.set_yticklabels(rws); ax.set_xlabel("Múltiplo de saída (EV/EBITDA normalizado 2032E)"); ax.set_ylabel("Prêmio pago na entrada")
ax.set_title("TIR com as quatro teses: preço de entrada × múltiplo de saída",loc="left",fontweight="bold")
foot(ax,"Fonte: Modelo_BMOB3.xlsx v5, Returns!M56:S61 (tabela de dados viva). Caso base em negrito: prêmio 0%, saída 6,67x = 24,4%."); fig.tight_layout(rect=(0,0.05,1,1)); fig.savefig(O+"g04_sensibilidade.png",dpi=130); plt.close()
# 5 caixa 2025 (DADOS §9 e §10.2)
fig,(a1,a2)=plt.subplots(1,2,figsize=(9.5,4.2))
a1.bar(["FCF real\n2025"],[61.0],color=B); a1.bar(["Devolvido ao\nacionista 2025"],[265.4],color=G,label="Dividendos 265,4"); a1.bar(["Devolvido ao\nacionista 2025"],[22.6],bottom=[265.4],color="#666",label="Recompra 22,6")
a1.text(0,66,"61,0",ha="center",fontweight="bold"); a1.text(1,293,"288,0",ha="center",fontweight="bold"); a1.legend(frameon=False,fontsize=8); a1.set_ylabel("R$ milhões"); a1.set_title("2025: devolveu 4,7x o que gerou",loc="left",fontweight="bold",fontsize=10)
a2.bar(["4T24","4T25","2T26"],[578,179,114],color=[G,G,B]); [a2.text(i,y+10,str(y),ha="center",fontweight="bold") for i,y in enumerate([578,179,114])]
a2.set_title("Caixa líquido ajustado: −80% em 18 meses",loc="left",fontweight="bold",fontsize=10)
foot(a1,"Fonte: DADOS_BMOB3.md §9.1–9.3 (DFC auditada 2025: OCF 117,6 − capex 56,6 = FCF real 61,0) e §10.2 (caixa líquido depois de dívida e earn-outs). Fato reportado, base contábil.")
fig.tight_layout(rect=(0,0.06,1,1)); fig.savefig(O+"g05_caixa_payout.png",dpi=130); plt.close()
# 6 ponte de margem
Bu=wb["Build-Up"]; m26=Bu["G43"].value*100; cpv=(Bu["G30"].value-Bu["M30"].value)*100; sga=(Bu["G35"].value-Bu["M35"].value)*100
ab=(Bu["G41"].value/Bu["G24"].value-Bu["M41"].value/Bu["M24"].value)*100; m32=Bu["M43"].value*100
fig,ax=plt.subplots(figsize=(8.5,4.2)); wf(ax,["Margem\n2026E","CPV menor\n(31,9% → 27,5%)","SG&A menor\n(33,4% → 27,5%)","Add-backs menores\n(% da receita)","Margem\n2032E"],[m26,cpv,sga,ab,m32],fmt="{:.1f}")
ax.set_ylim(0,48); ax.set_ylabel("Margem EBITDA normalizada, %"); ax.set_title("Ponte da margem no caso com as teses: +11,4 p.p.",loc="left",fontweight="bold")
foot(ax,"Fonte: Modelo_BMOB3.xlsx v5, Build-Up!G30:M43 (caso com as teses operacionais). ~7 dos 11 p.p. já acontecem no standalone (cálculo aproximado, ver Parte 4)."); fig.tight_layout(rect=(0,0.04,1,1)); fig.savefig(O+"g06_ponte_margem.png",dpi=130); plt.close()
print("margem",round(m26,2),round(cpv,2),round(sga,2),round(ab,2),round(m32,2))
# 7 OPA
fig,ax=plt.subplots(figsize=(8.5,3.9)); labs=["Caso base\n(OPA dispensada)","Bloco + OPA do Art. 42\nadesão 100%","OPA voluntária\nadesão 100%"]; irr=[24.36,18.08,14.94]; chq=[789,2580,2947]
ax.bar(labs,irr,color=[B,RED,RED]); [ax.text(i,y+0.4,f"{y:.1f}%\ncheque R${c:,} mm".replace(",","."),ha="center",fontsize=9) for i,(y,c) in enumerate(zip(irr,chq))]
ax.set_ylim(0,30); ax.set_ylabel("TIR com as quatro teses, %"); ax.set_title("A OPA do Estatuto é o maior risco fora do caso base",loc="left",fontweight="bold")
foot(ax,"Fonte: módulo Deal!C63:F95 (chave F65 ligada, preço R$34,80 em F72), recalculado no Excel em 27/11/2026; a planilha foi salva com a chave desligada (F65 = 0)."); fig.tight_layout(rect=(0,0.05,1,1)); fig.savefig(O+"g07_opa.png",dpi=130); plt.close()
print("ok")

with pdfplumber.open("Apresentacao_BEMOBI_PEP_2026_vFinal.pdf") as pdf:
    for i, p in enumerate(pdf.pages, 1):
        p.to_image(resolution=130).save(O + "slide_%02d.png" % i)

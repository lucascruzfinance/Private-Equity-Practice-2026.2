# ⚙️ Funcionamento Detalhado da Bemobi — o guia técnico completo

**Para quem é isto:** para quem quer entender, nos detalhes, **como a Bemobi funciona por dentro**: a tecnologia, a
mecânica de pagamentos, como a IA é aplicada, como o dinheiro entra, quais são os custos e onde estão (ou não estão) os
*switching costs*. É a base técnica da tese: entender a fundo a empresa, o setor e sua dinâmica antes de esboçar tese e riscos.

**Como este documento é escrito (leia isto antes):** a explicação parte do zero em pagamentos, com olhar de engenharia de software. Cada afirmação é rotulada:
- **`[FATO BEMOBI]`** = algo específico da empresa, com a **fonte** entre parênteses (FRE, release, deck, DFP…).
- **`[TÉCNICA]`** = explicação geral de *como a tecnologia funciona* — é conhecimento de engenharia/pagamentos que
  que explica o mecanismo. Não é "fato da Bemobi"; é o *contexto* que faz o fato fazer sentido.
- **`[INFERÊNCIA]`** = quando eu conecto pontos que a empresa não afirma explicitamente, deixo claro que é dedução.

> ⚠ **Aviso de honestidade intelectual:** a Bemobi **não publica** o stack técnico dela (linguagens, bancos de
> dados, arquitetura interna). Isso **não é público** em lugar nenhum. O que eu explico como `[TÉCNICA]` é *como
> sistemas desse tipo funcionam no mercado* — para formar o modelo mental. Onde não há dado, o texto diz "não é
> divulgado". Nada é inventado.

---

# PARTE I — A EMPRESA EM UMA CAMADA CONCEITUAL

## 1.1 O problema que a Bemobi resolve (a origem de tudo)

Pense numa empresa que **cobra você todo mês**: a companhia de água (Aegea), a de luz (Equatorial), a operadora
de celular (Vivo), a escola do seu filho, o plano de saúde. Essas empresas se chamam **empresas de serviços
recorrentes** — "recorrente" porque a cobrança se repete todo mês, para milhões de clientes.

Cobrar milhões de pessoas todo mês é um **problema de engenharia brutal**, e não é o *core business* dessas
empresas. Elas sabem distribuir água ou dar aula — não sabem (e não querem) construir e manter:
- um **checkout** que aceite Pix, cartão, boleto, carteiras digitais;
- a lógica de **tentar de novo** quando o pagamento falha (cartão sem limite, saldo insuficiente);
- **antifraude**;
- **conciliação** (bater o que foi cobrado com o que efetivamente caiu na conta);
- integração com o **sistema de cobrança/ERP** interno;
- e ainda cobrar o **inadimplente** de forma inteligente.

**`[FATO BEMOBI]`** A Bemobi é a empresa que constrói e opera **toda essa infraestrutura** e a "aluga" para essas
empresas, no modelo **white-label** (roda por baixo, com a marca do cliente — o consumidor final nem sabe que a
Bemobi existe). *(Fonte: FRE §1.2 — descrição do negócio; `fontes_bemobi/Outros_BMOB3/BEMOBI S.A.docx`, transcrição do FRE e da
matéria do Brazil Journal.)*

**A frase que resume tudo** *(Fonte: `BEMOBI S.A.docx`)*:
> *"A Aegea cobra a conta de água → a Bemobi fornece a infraestrutura de pagamento → você paga a conta."*

A Bemobi fica **no meio da jornada de cobrança**. Ela é a "tubulação" invisível.

## 1.2 O que significa "vertical" e por que importa

**`[FATO BEMOBI]`** A Bemobi se chama de provedora de **"Pagamentos Verticais"**. *(Fonte: release 4T25 p4.)*
**`[TÉCNICA]`** "Vertical" = especializada por setor. A diferença entre um gateway genérico (tipo Stripe, que
serve qualquer e-commerce) e a Bemobi é que a Bemobi **conhece as regras específicas de cada setor**: como uma
conta de água é cobrada, os prazos regulatórios de uma telco, a sazonalidade de uma escola. Isso permite
soluções "sob medida" que um gateway horizontal não oferece. *(Fonte da afirmação da empresa: deck 2T26 s10 —
o diferencial "Especialização Setorial".)*

## 1.3 B2B2C e B2B2B — os dois modelos, explicados

**`[TÉCNICA]`** Decodificando as siglas:
- **B2B2C** (*Business-to-Business-to-Consumer*): a Bemobi (B) vende para uma **empresa** (B) que, por sua vez,
  serve o **consumidor final** (C). Ex.: Bemobi → Aegea → você. **É o modelo histórico da Bemobi.**
- **B2B2B** (*Business-to-Business-to-Business*): a Bemobi (B) vende para um **parceiro** (B — ex.: uma empresa de
  software, um banco, um franqueador) que **embute** a tecnologia da Bemobi no próprio produto e a revende para
  **milhares de empresas menores** (B). Ex.: Bemobi → ERP de gestão → 5.000 PMEs. **É o modelo novo, trazido pela
  Paytime.** *(Fonte: `BEMOBI S.A.docx`, matéria do Brazil Journal; deck 4T25 s8.)*

**`[INFERÊNCIA]`** Por que o B2B2B importa estrategicamente: no B2B2C a Bemobi precisa conquistar cada empresa uma
a uma (venda cara, ciclo longo). No B2B2B, ela conquista **um parceiro** e ganha acesso a milhares de clientes de
uma vez — é **alavancagem de distribuição**. É a diferença entre vender no varejo e vender no atacado.

---

# PARTE II — COMO O DINHEIRO ENTRA (estrutura de receita, linha por linha, com a mecânica técnica)

A Bemobi tem **4 linhas de receita**. Vou explicar cada uma: *o que é · a mecânica técnica · como cobra · o peso*.
Pesos do 2T26 *(Fonte: deck 2T26 s6 nota 1; `DADOS_BMOB3.md` §3.3)*:

| Linha | Peso 2T26 | Situação |
|---|---|---|
| Pagamentos Digitais (Bemobi Pay) | **49,3%** | 🚀 motor de crescimento |
| SaaS | **20,3%** | 🚀 cresce |
| Assinaturas Digitais (Apps Club) | **~21%** | 📉 legado morrendo |
| Microfinanças | **~9%** | 📉 legado volátil |

## 2.1 PAGAMENTOS DIGITAIS (Bemobi Pay) — a linha mais importante

### O que é
**`[FATO BEMOBI]`** É a plataforma **Bemobi Pay**: uma solução white-label que automatiza e simplifica a cobrança
digital, aceitando qualquer método em qualquer canal. Ela inclui: **gateway de pagamento, orquestração,
antifraude proprietário, motor de recorrência, multi-adquirência, sub-adquirência, Pix ponta a ponta,
tokenização, re-tentativa inteligente e plataforma de conciliação**. *(Fonte: release 2T25 p5 — descrição
completa do Bemobi Pay; FRE §1.2.)*

Vamos abrir **cada um desses componentes tecnicamente**, porque é aqui que mora o valor.

### Componente 1 — O Gateway de pagamento
**`[TÉCNICA]`** Um **gateway** é uma ponte de software entre a loja (ou a empresa que cobra) e o sistema
financeiro. Tecnicamente, é uma **API**: a empresa-cliente manda uma requisição *"cobrar R$120 do cliente X no
cartão Y"*, e o gateway:
1. **criptografa** os dados do cartão (TLS);
2. **tokeniza** (troca o número real do cartão — o *PAN* — por um *token*, para ninguém guardar dado sensível);
3. **roteia** a transação para a rede certa (Visa/Master/Elo → banco emissor);
4. recebe a resposta (aprovado/negado) e devolve para a empresa.
Tudo isso em **milissegundos**. Sem gateway, cada empresa teria que se integrar diretamente a cada banco e
bandeira — inviável.

### Componente 2 — Orquestração de pagamentos (o cérebro)
**`[TÉCNICA]`** "Orquestração" é a camada de software que decide **como** processar cada transação para
**maximizar a aprovação e minimizar o custo**. O que ela faz:
- **Roteamento inteligente:** se a Bemobi está conectada a vários adquirentes (Cielo, Rede, Stone…), ela manda
  cada transação para o que tem **maior taxa de aprovação** e **menor custo** naquele momento.
- ***Cascading* / re-tentativa inteligente:** se o pagamento falha (ex.: instabilidade do adquirente A), ela
  **tenta de novo automaticamente** por outro adquirente ou em outro horário. Numa conta recorrente, isso é ouro:
  cada falha recuperada = receita que a empresa-cliente não perde.
- **Combinação de métodos:** *(veja o quadro abaixo — é um diferencial real)*.

**`[FATO BEMOBI]`** No 2T26 a Bemobi lançou a **combinação de métodos de pagamento numa única transação** — pagar
uma conta com **dois ou mais métodos ao mesmo tempo** (ex.: parte no saldo, parte no cartão). Elimina falhas por
saldo/limite insuficiente. A empresa afirma ser *"uma capacidade que os gateways globais não oferecem no Brasil"*.
*(Fonte: release 2T26 p6; deck 2T26 s19.)*

### Componente 3 — Multi-adquirência e Sub-adquirência (a parte financeira que gera receita)
**`[TÉCNICA]`** Aqui é onde entra a **economia dos pagamentos**. Preciso explicar a cadeia do cartão:
- Quando você paga R$100 no cartão, a loja **não recebe R$100**. Recebe ~R$97–98. A diferença (2–3%) é o **MDR**
  (*Merchant Discount Rate*), que se divide entre: **adquirente** (quem "credencia" a loja — Cielo/Rede/Stone),
  **emissor** (seu banco — recebe o *interchange*, a maior fatia) e a **bandeira** (Visa/Master).
- **Adquirente (credenciador):** empresa licenciada pelo Banco Central que se conecta às bandeiras e liquida com o
  lojista.
- **Sub-adquirente (subcredenciador):** senta **em cima** de um adquirente. Agrega vários lojistas menores sob um
  único "guarda-chuva", sem precisar da licença completa de adquirente. **Ganha um pedaço do MDR** por prover a
  camada de tecnologia/agregação. *(É por isso que a Bemobi está no "perímetro do SPB" — ver Parte VII.)*
- **Multi-adquirência:** estar conectada a vários adquirentes ao mesmo tempo (para o roteamento inteligente do
  Componente 2).

**`[FATO BEMOBI]`** A Bemobi oferece **multi-adquirência, sub-adquirência e Pix ponta a ponta**, com o objetivo de
*"otimizar custos e eliminar intermediários desnecessários"*. *(Fonte: release 2T25 p5.)* A Paytime é
especificamente a operação de **sub-adquirência** que a Bemobi comprou. *(Fonte: DFP Nota 1.1.)*

**`[INFERÊNCIA]`** Onde a Bemobi ganha dinheiro nessa cadeia: ela captura uma fração do MDR (na sub-adquirência)
e/ou cobra uma taxa de tecnologia (o **take rate**) por orquestrar. Quanto mais eficiente o roteamento, maior a
margem para todos.

### Componente 4 — Pix ponta a ponta (o vetor que está mudando tudo)
**`[TÉCNICA]`** O **Pix** é o sistema de pagamentos instantâneos do Banco Central do Brasil (lançado em nov/2020).
Como funciona por dentro:
- A liquidação roda no **SPI** (Sistema de Pagamentos Instantâneos) do BCB — dinheiro de banco central, 24/7,
  liquidação em **segundos**.
- As "chaves Pix" (CPF, e-mail, telefone, aleatória) são resolvidas pelo **DICT** (Diretório de Identificadores
  de Contas Transacionais) — um diretório central que mapeia a chave → conta bancária.
- As mensagens seguem o padrão internacional **ISO 20022**.
- **A grande diferença econômica:** para a pessoa física o Pix é **grátis**; para o lojista, o custo é
  **muito menor** que o MDR do cartão (frações de %, ou fixo baixo). **Isso é central para entender o negócio da
  Bemobi** (ver Parte VII — compressão do take rate).

**`[FATO BEMOBI]`** A Bemobi processa Pix ponta a ponta e integra novos "trilhos" de Pix: **Pix por biometria**
(pagamento via Open Finance sem abrir o app do banco) e, no futuro, **Pix Automático** (débito recorrente via
Pix). *(Fonte: deck 4T25 s6; release 4T25 p6.)*

### Componente 5 — Motor de recorrência e *dunning* (essencial para "cobrança recorrente")
**`[TÉCNICA]`** "Recorrência" = cobrar automaticamente todo mês. O **motor de recorrência** guarda o token do
cartão/método e dispara a cobrança no dia certo. Quando falha, entra o ***dunning management***: a lógica de
**quando e como tentar de novo** (hoje à noite? daqui a 3 dias? trocar o método?). ***Smart retry*** = usar dados
históricos para escolher o melhor momento de re-tentativa e maximizar a recuperação. **`[FATO BEMOBI]`** A Bemobi
tem esse motor e o descreve como parte central do Bemobi Pay. *(Fonte: release 2T25 p5 — "motor de recorrência";
"re-tentativa inteligente".)*

### Componente 6 — Antifraude proprietário
**`[TÉCNICA]`** Antifraude em pagamentos é, na prática, um **sistema de *machine learning* de classificação**: para
cada transação, um modelo dá um **score de risco** (features: valor, horário, dispositivo, histórico, geolocaliz.,
velocidade de transações…) e decide aprovar/negar/desafiar. Reduzir fraude = reduzir *chargebacks* (estornos), que
são custo direto. **`[FATO BEMOBI]`** A Bemobi afirma ter um **sistema proprietário de antifraude desenvolvido
especificamente para o setor de serviços**. *(Fonte: release 2T25 p5.)* **`[INFERÊNCIA — cuidado]`** A empresa não
publica a arquitetura do modelo; "proprietário" é a alegação dela, não algo que verificamos tecnicamente.

### Componente 7 — Conciliação
**`[TÉCNICA]`** Depois que o dinheiro é processado, alguém precisa **bater** (reconciliar) três coisas: o que foi
*cobrado*, o que os adquirentes dizem que *liquidaram* (os "arquivos de liquidação" — EDI), e o que *caiu na conta*
da empresa. Divergências (taxas erradas, estornos, atrasos) são achadas na conciliação. Para uma empresa que
processa milhões de transações, conciliar **manualmente** é impossível — precisa de software. **`[FATO BEMOBI]`**
A Bemobi tem uma "plataforma de conciliação que assegura total transparência financeira". *(Fonte: release 2T25
p5.)*

### Como o Bemobi Pay cobra (a monetização)
**`[FATO BEMOBI]`** A receita de Pagamentos vem de um **take rate** — um percentual sobre o **TPV** (*Total Payment
Volume*, o volume total processado). *(Fonte: definição em `fontes_bemobi/Apresentacao_de_resultados/_RESUMO.md` §3; série na
planilha aba KPIs L12.)* No 2T26: **TPV R$3,9 bi**, take rate **2,4%**. **`[TÉCNICA/INFERÊNCIA]`** Ou seja,
grosso modo, de cada R$100 que passam pela tubulação, a Bemobi fica com ~R$2,40 (misturando take de cartão, Pix,
sub-adquirência e tecnologia). ⚠ **Atenção:** *nunca* divida a receita agregada de Pagamentos pelo TPV para achar
o take rate — a linha de Pagamentos tem 3 sub-componentes (digitais + white label da Paytime + revenda de recarga
física) e o TPV mede só os digitais. *(Fonte da ressalva: `fontes_bemobi/Planilha_de_resultados/_RESUMO.md` §2 — foi um erro que
cometi no P4 e corrigi no P5.)*

---

## 2.2 SaaS — o software que gera "grude" (switching cost)

### O que é
**`[FATO BEMOBI]`** SaaS (*Software as a Service*) são plataformas de **engajamento, comunicação e cobrança** que a
empresa-cliente usa no dia a dia. Vêm de 3 aquisições, cada uma para um setor. *(Fonte: FRE §1.2; deck 2T26 s7.)*

**As três plataformas SaaS, o que cada uma faz tecnicamente:**
- **`[FATO BEMOBI]` 7aZ** (adquirida 2023): plataforma de **gestão de cobranças e faturas para provedores de
  internet (ISPs)** — permite ao ISP gerenciar e conciliar suas receitas. *(Fonte: FRE §1.2 via `BEMOBI S.A.docx`.)*
  **`[TÉCNICA]`** Na prática, é um ERP/billing vertical: cadastro de assinantes, geração de faturas, régua de
  cobrança, baixa de pagamento. O provedor de internet pequeno não teria como construir isso.
- **`[FATO BEMOBI]` Agenda Edu** (adquirida 2023): plataforma de **comunicação e engajamento entre escola e
  responsáveis/alunos** — recados, avisos, interações. *(Fonte: FRE §1.2.)* **`[INFERÊNCIA]`** A jogada: entrar na
  escola via a ferramenta de comunicação (que os pais usam todo dia) e depois **vender pagamentos por cima** — a
  tese "entrar via SaaS e vender pagamentos". *(A tese é afirmada pela empresa: deck 2T26 s7.)*
- **`[FATO BEMOBI]` Wave Tech** (adquirida 2024): plataforma digital para **operadoras de telefonia** criarem
  jornadas 100% digitais, incluindo habilitar **MVNOs** (operadoras móveis virtuais) e integrar **redes neutras**
  para ISPs. *(Fonte: FRE §1.2 via `BEMOBI S.A.docx`.)* **`[TÉCNICA]`** MVNO (*Mobile Virtual Network Operator*) =
  uma "operadora" que não tem antena própria; aluga a rede de uma operadora real e vende plano com a própria marca.
  A Wave dá o software para isso (BSS/OSS digital — *Business/Operations Support Systems*).

### Como o SaaS cobra
**`[FATO BEMOBI]`** Por **assinatura/licença** (mensalidade por uso da plataforma) + **receitas de setup** (a
implantação inicial). *(Fonte: release 2T26 p9 — "receitas oriundas de setup da plataforma".)* **`[TÉCNICA]`**
Receita de SaaS é **recorrente e previsível** (o cliente paga todo mês) — por isso é uma linha valiosa: dá
estabilidade e é o que cria o **grude** (ver Parte VI).

---

## 2.3 MICROFINANÇAS — o "nanocrédito" em telecom (legado)

### O que é e como funciona tecnicamente
**`[FATO BEMOBI]`** É a solução de **nanocrédito**: quando um usuário **pré-pago** fica **sem saldo no meio de uma
ligação** (ou sem dados), a Bemobi **adianta o crédito** para a chamada não cair, e **cobra na próxima recarga**.
Também há **Credit Score** (análise de risco). *(Fonte: FRE §1.2 via `BEMOBI S.A.docx`; release 2T25 p7.)*

**`[TÉCNICA]`** Como isso funciona por baixo — é uma integração profunda com o **sistema de billing da operadora**:
1. A operadora detecta saldo insuficiente e chama a API da Bemobi em **tempo real** (durante a tentativa de uso).
2. O modelo da Bemobi decide **na hora** se concede o "empréstimo" (nanocrédito) — é uma decisão de crédito de
   milissegundos, baseada no histórico de recarga do usuário.
3. O valor + uma **taxa** ficam pendurados no cadastro do usuário e são **debitados na próxima recarga** (DCB —
   *Direct Carrier Billing*, ver 2.4).
Isso reduz a fricção de "clientes bloqueados" e vira uma **ferramenta de monetização para a operadora**. *(Fonte:
FRE §1.2.)*

### Como cobra e por que está encolhendo
**`[FATO BEMOBI]`** Cobra uma **taxa por transação** (o "juro" implícito do adiantamento). É volátil e cambial
(opera em emergentes — México, Colômbia). As **transações caíram −34% desde 2023** (319 mm → ~210 mm anualizado),
apesar de o Credit Score (ticket maior) crescer. *(Fonte: `DADOS_BMOB3.md` §6.2, série da planilha.)*

---

## 2.4 ASSINATURAS DIGITAIS (Apps Club) — o negócio ORIGINAL (legado em queda)

### O que é
**`[FATO BEMOBI]`** O **Apps Club** foi o produto que deu origem à Bemobi (desde ~2013): uma **assinatura de um
pacote de apps e jogos** (1.800+ títulos, 200+ desenvolvedores parceiros), sem anúncios, tudo liberado enquanto o
assinante paga. É o "Spotify/Netflix de apps". *(Fonte: release 2T25 p5; FRE §1.2 via `BEMOBI S.A.docx`.)*

### A mecânica técnica que faz TUDO fazer sentido — DCB (Direct Carrier Billing)
**`[TÉCNICA]`** Aqui está a chave do modelo inteiro. **DCB = cobrar direto na conta do celular**, sem cartão:
- **Pós-pago:** o valor da assinatura é **adicionado à fatura mensal** da operadora.
- **Pré-pago:** o valor é **descontado do saldo** de recarga.
Isso exige uma **integração técnica profunda com o sistema de faturamento da operadora** (via API/protocolos de
billing). O consumidor autoriza (geralmente por um fluxo de **MO/MT SMS** — mensagem de confirmação — ou clique) e
pronto: cobrança recorrente sem nunca digitar um cartão.

**`[FATO BEMOBI + INFERÊNCIA]`** Por que isso foi genial e por que explica a concentração em Claro/Vivo: o DCB
**alcança o público sem cartão de crédito / de baixa renda** — enorme no Brasil e em emergentes. Mas depende
**totalmente da parceria com a operadora** (é ela que "empresta" a fatura). Por isso: (a) a Bemobi **nasceu colada
às operadoras**; (b) **Claro e Vivo, cada uma >10% da receita** — são as duas maiores, e a base histórica toda é
telecom. *(Fonte da concentração: FRE §1.5, p.27; a mecânica DCB: FRE §1.2.)*

### Por que está morrendo
**`[FATO BEMOBI]`** Assinaturas caiu **−5,5% YoY no 2T26** (3º trimestre seguido de queda) e depende de câmbio (é
internacional). *(Fonte: `DADOS_BMOB3.md` §3.4.)* **`[INFERÊNCIA]`** O mundo migrou para lojas de app (Apple/Google)
e streaming; o modelo de "clube de apps via operadora" perdeu relevância. É o "com pagamentos" que a empresa está
deixando para trás.

---

# PARTE III — COMO A IA É APLICADA (a camada de software)

**`[FATO BEMOBI]`** A empresa se posiciona como **"Plataforma Nativa em IA"** (*AI-native*), um dos seus 4
diferenciais. *(Fonte: deck 2T26 s10.)* Vamos separar **o que é verificável** do que é *marketing*.

## 3.1 Grace — o produto de IA mais concreto
**`[FATO BEMOBI]`** **Grace** é o produto **AI-first de Pagamentos Conversacionais**, lançado no 2T25. Transforma o
**WhatsApp** num canal de atendimento e cobrança. Usa **LLMs (*Large Language Models*)**: a Grace atua como um
**agente virtual** que **interpreta o contexto da conversa**, **identifica o cliente e suas dívidas**, e **propõe
soluções de pagamento personalizadas, integradas aos sistemas da empresa**. *(Fonte: release 2T25 p5 — descrição
literal.)*

**`[TÉCNICA]`** Traduzindo para arquitetura (como um sistema assim funciona — modelo mental de engenheiro):
1. **Canal:** integração com a **WhatsApp Business API** (a API oficial da Meta para empresas). O cliente recebe/
   manda mensagem no WhatsApp normal.
2. **Compreensão:** a mensagem do usuário vai para um **LLM** que interpreta a intenção ("quero parcelar", "não
   reconheço essa cobrança", "quando vence?").
3. **Contexto / dados:** o agente precisa saber **quem é o cliente e o que ele deve** — isso vem de uma
   integração com o **sistema de cobrança da empresa-parceira** (provavelmente via API/consulta a uma base). Em
   termos de CC, é o padrão **"LLM + ferramentas/*function calling*"**: o LLM não "inventa" a dívida; ele
   **consulta** o sistema e responde com o dado real.
4. **Ação:** propõe opções (parcelar, mudar método, Pix na hora) e **dispara o pagamento** pela mesma plataforma
   Bemobi Pay.
5. **Resultado:** cobrança resolvida **sem humano no call center** → reduz custo operacional e melhora conversão.

**`[FATO BEMOBI]`** O objetivo declarado: *"comunicação ágil, redução de custos operacionais por automação, e
elevação da experiência do cliente"*. *(Fonte: release 2T25 p5.)*

> **`[INFERÊNCIA — importante para a tese]`** A Grace é o exemplo mais claro de IA que **não é só buzzword**: ela
> ataca diretamente o custo de call center e a taxa de recuperação de inadimplência. Mas **atenção**: a própria
> gestão, na call do 2T26, admitiu que a monetização de IA ainda está **no começo** (pergunta do analista da XP
> sobre "IA além de ganho de produtividade"). *(Fonte: `Roteiro` §9.3, transcrição do call — P7.)*

## 3.2 IA embarcada no motor de pagamentos (o que é plausível, mas menos verificável)
**`[FATO BEMOBI]`** A empresa afirma que *"pagamentos aprendem a cada transação, aumentando a predição, a conversão
e a recuperação de receita"* e cita **hiperpersonalização, previsão e "pagamentos agênticos"**. *(Fonte: deck 2T26
s10.)*
**`[TÉCNICA]`** Onde IA/ML *realmente* entra num sistema de pagamentos desses (contexto de engenharia):
- **Antifraude:** scoring de risco (já explicado em 2.1, Componente 6).
- **Otimização de re-tentativa (*smart retry*):** modelo que prevê o melhor momento/rota para recobrar uma falha.
- **Otimização de roteamento:** prever qual adquirente aprovará melhor cada transação.
- **Cobrança (*dunning*) inteligente:** prever qual abordagem/canal recupera cada inadimplente.
- **Personalização de ofertas** (herança do negócio de assinaturas: gestor de campanhas, ofertas segmentadas).
**`[INFERÊNCIA — cuidado]`** Tudo isso é *tecnicamente plausível e padrão no setor*, mas a Bemobi **não publica**
métricas (ex.: "IA aumentou a aprovação em X%"). Então trate "AI-native" como **posicionamento**, não como fato
quantificado. É honesto dizer no deck: *"a empresa aplica IA em antifraude, retry e cobrança; o impacto
quantitativo não é divulgado"*.

## 3.3 Onde a IA NÃO está (para não superestimar)
**`[INFERÊNCIA]`** Não há evidência de que a Bemobi tenha modelos de IA proprietários de fronteira (tipo treinar
LLMs próprios). O mais provável (padrão de mercado) é que ela **use LLMs de terceiros via API** (OpenAI, Google,
etc.) para a Grace, e **ML clássico** (não IA generativa) para fraude/retry/scoring. **Isso não é público** — não
afirme o contrário. A vantagem dela não é "ter a melhor IA"; é **ter os dados e a integração** onde a IA opera
(ver Parte VI).

---

# PARTE IV — A CADEIA DE VALOR (quem paga quem, tecnicamente)

**`[TÉCNICA + FATO BEMOBI]`** O fluxo completo, seguindo o **dinheiro** e o **dado** em cada salto:

```
┌─────────────────┐   dado: fatura/cobrança    ┌──────────────────────────────────────┐
│ EMPRESA CLIENTE │ ─────────────────────────► │  BEMOBI (a tubulação)                │
│ (Aegea, Vivo,   │                            │  • gateway  • orquestração           │
│  escola, plano) │ ◄───────────────────────── │  • antifraude • recorrência          │
└─────────────────┘   dinheiro: repasse líq.   │  • conciliação • Grace (IA)          │
        ▲                                       └───────────────┬──────────────────────┘
        │                                                       │ roteia a transação
        │ presta o serviço                                      ▼
        │ (água, telecom…)                        ┌──────────────────────────┐
┌───────┴─────────┐   paga a conta (Pix/cartão)   │ ADQUIRENTE / ARRANJO Pix │
│ CLIENTE FINAL   │ ─────────────────────────────►│ (Cielo/Stone; SPI do BCB)│
│ (você)          │                               └──────────────────────────┘
└─────────────────┘
```

**Onde a Bemobi ganha:** ela fica **entre a empresa-cliente e o arranjo de pagamento**, cobrando o **take rate**
por orquestrar. No B2B2B (Paytime), há mais um salto: `Bemobi → parceiro (software/banco) → PMEs → consumidor`.

**`[FATO BEMOBI]`** Um detalhe do balanço que **prova** essa posição de "meio da tubulação": no ativo há a conta
**"valores a receber das operadoras de meios de pagamento"** (R$768 mm no 2T26) e no passivo **"valores a repassar
a operadoras/utilities"** (R$568 mm). A diferença é o ***float*** — o dinheiro que passa pela Bemobi em trânsito.
*(Fonte: DFP/ITR balanço, `DADOS_BMOB3.md` §10.1 e §11.)*

---

# PARTE V — ESTRUTURA DE CUSTOS (linha por linha, técnica)

**`[FATO BEMOBI]`** O **custo dos serviços prestados** tem 4 componentes *(Fonte: release 2T26 p10; release 2T25
p9)*:

| Componente do CPV | O que é, tecnicamente | `[TÉCNICA]` por que existe |
|---|---|---|
| **(i) Marketing a parceiros de mídia/apps** | pagamento a plataformas de mídia digital para promover as soluções | aquisição de usuários (herança do negócio de assinaturas) |
| **(ii) *Revenue-share* com desenvolvedores** | repasse aos donos dos apps/jogos do Apps Club (% da receita) | o Apps Club revende conteúdo de terceiros → parte da receita é deles |
| **(iii) Processamento de pagamentos** | **MDR** à adquirente, **chargeback** (estornos), **processamento de Pix** | é o custo de mover o dinheiro — cresce com o TPV de Pagamentos |
| **(iv) Outros custos de venda** | comissões, custos diretos de venda | — |

**`[INFERÊNCIA — chave para a margem]`** Note o componente (iii): à medida que **Pagamentos cresce**, o custo de
**processamento** cresce junto. Cartão tem MDR alto; Pix tem custo baixo. **Então o mix Pix ajuda o custo, mas
derruba a receita (take rate) ainda mais** → é por isso que a margem bruta caiu (ver Parte VII).

**Custos abaixo do CPV** *(Fonte: releases, seção de despesas)*:
- **Pessoal e tecnologia:** headcount (especialmente em Pagamentos/SaaS) + **serviços de tecnologia (ex.: AWS)** e
  softwares. *(Fonte: release 2T25 p10 — cita "AWS" explicitamente.)* **`[TÉCNICA]`** "AWS" = a Bemobi roda na
  **nuvem da Amazon**; é custo variável de infraestrutura (servidores, banco de dados, tráfego).
- **PDD (provisão para devedores duvidosos):** perdas esperadas de inadimplência, "concentrado nas operações
  internacionais". *(Fonte: release 2T25 p10.)*
- **ILP (Incentivo de Longo Prazo):** remuneração em ações dos executivos — R$7,2 mm no 2T26. *(Fonte: release
  2T26 p11.)* **`[INFERÊNCIA]`** É custo econômico real (tipo *stock options*), mas a empresa o exclui do EBITDA
  "ajustado" (ver o QoE no Roteiro).

**Capex (investimento):**
**`[FATO BEMOBI]`** ~90% do capex vai para **intangível de software/produto** (P&D). *(Fonte: releases, seção
Capex; `Roteiro` §2.)* **`[TÉCNICA]`** Isso significa que a Bemobi é ***asset-light***: ela não constrói fábricas;
o "ativo" que ela cria é **código** (a plataforma). Contabilmente, o desenvolvimento de software é **capitalizado**
como ativo intangível e amortizado ao longo do tempo. Capex baixo (~R$14 mm/tri) é bom para geração de caixa —
mas lembre (ver Roteiro) que a geração de caixa "real" é menor do que parece por causa do capital de giro.

---

# PARTE VI — DIFERENCIAIS E SWITCHING COSTS (a pergunta central da tese)

A pergunta é *"se eles têm alguma integração que justifique switching costs"*. Esta é a análise mais
importante para a tese. Vou ser **didático e honesto**.

## 6.1 O que é "switching cost" (custo de troca)
**`[TÉCNICA]`** *Switching cost* = o quão **caro e doloroso** é para um cliente **trocar de fornecedor**. Quanto
maior, mais "preso" o cliente fica → mais poder de precificação e retenção a empresa tem. Num negócio de
infraestrutura, o switching cost vem de **integração profunda**: se trocar exige reescrever integrações, migrar
dados, retreinar equipe e arriscar quebrar a operação, o cliente não troca por qualquer coisa.

## 6.2 Os 4 diferenciais da Bemobi, dissecados
**`[FATO BEMOBI]`** *(Fonte: deck 2T26 s10.)* — e minha leitura técnica de cada um:
1. **Especialização Setorial** → conhecer as regras de cada vertical. **`[INFERÊNCIA]`** Barreira **média**: é
   conhecimento acumulado, replicável com tempo por um concorrente dedicado.
2. **Pagamentos Inteligentes (orquestração multi-método)** → combinar métodos numa transação. **`[INFERÊNCIA]`**
   Barreira **real** de engenharia: integrar N adquirentes + N métodos + lógica de cascata é trabalhoso. A própria
   empresa diz que "gateways globais não oferecem no Brasil". Plausível, mas é auto-declaração.
3. **Jornada Completa (omnichannel + pós-pagamento)** → cobrir do canal de cobrança à conciliação. **`[INFERÊNCIA]`**
   **Aqui mora o switching cost mais forte** — ver 6.3.
4. **Plataforma Nativa em IA** → Grace + IA embarcada. **`[INFERÊNCIA]`** Diferencial **emergente**, ainda não
   quantificado.

## 6.3 Onde o switching cost É real (a integração profunda)
**`[TÉCNICA + INFERÊNCIA]`** O switching cost mais defensável vem de a Bemobi estar **integrada ao sistema interno
do cliente** (ERP, CRM, billing). Pense no que uma Aegea teria que fazer para trocar a Bemobi:
- refazer a integração de **billing** (a cobrança está plugada no ERP dela);
- migrar a **régua de recorrência** e os **tokens** de milhões de clientes (sem quebrar cobranças em andamento);
- reconstruir a **conciliação**;
- reintegrar todos os **canais** (app, web, WhatsApp/Grace).
Isso é caro, arriscado e demorado. **`[FATO BEMOBI]`** A empresa descreve exatamente essa profundidade: *"do canal
de cobrança aos sistemas internos... integração nativa ao backoffice (ERPs, CRMs e sistemas de cobrança)"*. *(Fonte:
release 2T26 p5; deck 2T26 s10.)* No DCB (Apps Club/microfinanças), a integração é ainda mais profunda — está
**dentro do sistema de faturamento da operadora**.

## 6.4 ⚠ A verdade honesta sobre o switching cost (o furo probatório)
**`[INFERÊNCIA — crítico, e é o que separa nossa análise das outras]`** O switching cost é **logicamente
plausível**, mas **não está PROVADO com dados**. A prova de um switching cost forte seria a **retenção** — quanto
da receita a empresa mantém ano a ano (**NRR — *Net Revenue Retention***), o **churn** de contas enterprise, a
**duração dos contratos**. **A Bemobi NÃO divulga nenhum desses números.** Procuramos no FRE, na DFP, no ITR, nos
releases, nas planilhas e na transcrição do call — **não existe**. *(Fonte da ausência: `Roteiro` §6 — Nota de
honestidade probatória; `DADOS_BMOB3.md` §23 — Lacunas.)*

> **Conclusão para a tese:** podemos afirmar com segurança o moat de **acesso/distribuição** (estar dentro de 7/10
> telcos, 8/10 utilities) e o moat **regulatório** (licença ITP). Mas **não** podemos afirmar "moat forte por
> switching cost" sem o dado de retenção. **Contra-evidência:** o take rate caindo 25% em 3 anos sugere **poder de
> precificação limitado** — um moat forte normalmente sustenta preço; aqui o mix está corroendo a monetização.
> Então: switching cost provável, mas **pricing power fraco**. *(É exatamente isso que deve ir no deck — a pergunta
> nº 1 para a companhia/sell-side é: "qual a retenção líquida de receita das contas enterprise?")*

---

# PARTE VII — OS RISCOS, TECNICAMENTE

## 7.1 Compressão de take rate — o risco nº 1, e a explicação técnica
**`[TÉCNICA + FATO BEMOBI]`** Por que o take rate cai de 3,2% (2023) para 2,4% (2T26)? Porque o **mix de métodos
migra para Pix**, e **Pix custa e rende muito menos que cartão**:
- Cartão: MDR de 1–3% → a Bemobi captura uma fatia grande.
- Pix: custo de frações de % → a Bemobi captura pouco (não há MDR gordo para dividir).
Então, mesmo com o **TPV crescendo +54%**, cada real transacionado **rende menos**. *(Fonte: a gestão atribui a
queda ao "menor take rate da Paytime e ao mix Pix da Hapvida" — release 2T26 p4.)* **`[INFERÊNCIA]`** Se o take
rate for a 2,0%, o TPV precisa crescer ~20% só para a receita ficar parada. **É a variável mais sensível do
modelo.**

## 7.2 Pix Automático — desintermediação (o risco técnico existencial)
**`[TÉCNICA]`** O **Pix Automático** permite **débito recorrente via Pix**, nativo no app do banco. **A ameaça:** se
qualquer empresa puder cobrar recorrência direto pelo banco do cliente, **parte do que a Bemobi orquestra pode ser
comoditizado** — o banco faz de graça o que a Bemobi cobra para fazer. **A defesa da Bemobi:** ela comprou a
licença **ITP** (via Friday, 2024) e se posiciona **sobre** o trilho (Pix biométrico/JSR), em vez de contra ele.
*(Fonte: `Roteiro` §9.4 — a decodificação Friday↔ITP; FRE §4.2 lista "disrupção nos meios de pagamento".)*
**`[INFERÊNCIA]`** É bilateral: mais trilhos para orquestrar (bom) vs. comoditização (ruim). E ainda é
**embrionário** (~0,03% das transações Pix) → não precificado.
- **`[TÉCNICA — glossário]`** **JSR** (Jornada Sem Redirecionamento) = Resolução BCB 406: pagar via Open Finance
  **sem sair** do app do lojista para o app do banco. **ITP** (Iniciador de Transação de Pagamento) = o papel
  licenciado no Open Finance que pode **iniciar** um pagamento em nome do usuário. É a licença que habilita o Pix
  biométrico.

## 7.3 Concentração
**`[FATO BEMOBI]`** Claro e Vivo, **cada uma >10%** da receita; 121 das 162 contas enterprise são telecom. *(Fonte:
FRE §1.5.)* **`[INFERÊNCIA]`** Herança do DCB (2.4): a base histórica é toda telecom. Perder uma dessas contas
atinge >10% de uma vez.

## 7.4 Cibersegurança — o risco nº 1 declarado pela empresa
**`[FATO BEMOBI]`** O **1º fator de risco** que a própria empresa lista é **segurança da informação/ataques
cibernéticos/proteção de dados**. *(Fonte: FRE §4.2.)* **`[TÉCNICA/INFERÊNCIA]`** Faz sentido: a Bemobi processa
~R$15,6 bi/ano de TPV e guarda dados de pagamento de milhões — um vazamento ou fraude em escala é **existencial**
para a confiança dos clientes enterprise. É o tipo de risco que um CS entende bem: *tokenização, PCI-DSS,
criptografia, isolamento de ambiente* são as defesas padrão; a empresa não detalha as dela.

## 7.5 Risco contábil — a harmonização M4U e os add-backs
**`[FATO BEMOBI]`** A receita contábil (R$1.696 mm) é muito maior que a comunicada (R$729 mm) por causa da revenda
de recarga (margem 13,5%); e o EBITDA "de verdade" (normalizado) é R$213 mm, não R$245 mm. *(Fonte: DFP Notas
23/24; FRE §2.5; detalhado em `fontes_bemobi/ITR_e_DFP/_RESUMO.md`.)* **`[INFERÊNCIA]`** Não é fraude — é apresentação legítima
—, mas exige que o analista use as bases certas. É a razão da "regra de ouro": *em que base?*.

## 7.6 Diluição por minoritários
**`[FATO BEMOBI]`** A Paytime é 50,1% → os minoritários já ficam com **13,2%** do lucro consolidado (2T26). *(Fonte:
DRE da DFP, linha "não controladores"; `DADOS` §7.5.)*

---

# GLOSSÁRIO TÉCNICO (consulta rápida)

| Termo | O que é (didático) |
|---|---|
| **TPV** | *Total Payment Volume* — o volume total de dinheiro que passa pela plataforma. O "cano". |
| **Take rate** | o % que a Bemobi fica de cada real de TPV. Receita de Pagamentos ÷ TPV. |
| **Gateway** | a API/ponte que conecta quem cobra ao sistema financeiro; criptografa, tokeniza e roteia a transação. |
| **Orquestração** | camada de software que decide como processar cada pagamento (roteamento, re-tentativa, combinação de métodos) para maximizar aprovação e minimizar custo. |
| **MDR** | *Merchant Discount Rate* — a taxa (~1–3%) que o lojista paga para aceitar cartão; dividida entre adquirente, emissor e bandeira. |
| **Interchange** | a maior fatia do MDR, que vai para o **banco emissor** do cartão. |
| **Adquirente (credenciador)** | empresa licenciada pelo BCB que conecta lojistas às bandeiras e liquida os pagamentos (Cielo, Rede, Stone). |
| **Sub-adquirente (subcredenciador)** | senta sobre um adquirente; agrega lojistas menores sem licença completa; ganha um pedaço do MDR. **É o que a Paytime faz.** |
| **Pix** | sistema de pagamento instantâneo do BCB; liquidação em segundos, 24/7, custo baixíssimo. |
| **SPI** | *Sistema de Pagamentos Instantâneos* — a infraestrutura do BCB que liquida o Pix. |
| **DICT** | diretório do BCB que mapeia a "chave Pix" → conta bancária. |
| **Pix Automático** | débito recorrente via Pix (a ameaça de desintermediação). |
| **JSR** | *Jornada Sem Redirecionamento* (Res. BCB 406) — pagar via Open Finance sem sair do app do lojista. |
| **ITP** | *Iniciador de Transação de Pagamento* — papel licenciado no Open Finance que inicia pagamentos pelo usuário. A Bemobi tem (via Friday). |
| **DCB** | *Direct Carrier Billing* — cobrar direto na conta/saldo do celular, sem cartão. Base do Apps Club e da microfinança. |
| **Tokenização** | trocar o número real do cartão (PAN) por um "token" para não guardar dado sensível (reduz escopo PCI-DSS) e permitir recorrência/1-clique. |
| **Chargeback** | estorno de uma compra contestada; é custo/risco para quem processa. |
| **Dunning** | a lógica de re-tentar cobranças recorrentes que falharam. *Smart retry* = re-tentar no melhor momento usando dados. |
| **Conciliação** | bater o que foi cobrado × o que os adquirentes liquidaram × o que caiu na conta. |
| **Float** | o dinheiro em trânsito pela plataforma (a receber de operadoras − a repassar). Consome capital de giro. |
| **White-label** | produto que roda "por baixo", com a marca do cliente; o consumidor final não vê a Bemobi. |
| **MVNO** | *Mobile Virtual Network Operator* — operadora que aluga a rede de outra e vende com marca própria (a Wave habilita isso). |
| **BSS/OSS** | *Business/Operations Support Systems* — os sistemas que uma telco usa para cobrar/operar (o que a Wave digitaliza). |
| **PDD** | Provisão para Devedores Duvidosos — reserva contábil para inadimplência esperada. |
| **ILP** | Incentivo de Longo Prazo — remuneração em ações dos executivos (tipo *stock options*). |
| **Asset-light** | modelo com pouco ativo físico; o "ativo" é software (código capitalizado). |
| **NRR** | *Net Revenue Retention* — quanto da receita de uma base de clientes é mantido ano a ano. **A Bemobi não divulga** (a lacuna do switching cost). |
| **B2B2C / B2B2B** | Bemobi → empresa → consumidor / Bemobi → parceiro → empresas → consumidor. |
| **Harmonização M4U** | ajuste que remove o *gross-up* da revenda de recarga, levando a receita de R$1.696 mm (contábil) para R$729 mm (harmonizada). |

---

## Fontes usadas neste documento
Todos os `[FATO BEMOBI]` vêm de fonte primária, já lida e resumida nos `_RESUMO.md` de `fontes_bemobi/`:
- **FRE 2026** (§1.2 descrição do negócio, §1.5 clientes, §1.6/§4.2 regulação/riscos, §2.5 EBITDA) → `fontes_bemobi/Formulario_de_referencia/_RESUMO.md`
- **Releases 2T25/4T25/2T26** (descrição do Bemobi Pay, Grace, CPV, Paytime) → `fontes_bemobi/Release_de_resultados/_RESUMO.md`
- **Apresentações 2T25/4T25/2T26** (os 4 diferenciais, combinação de métodos, aquisições) → `fontes_bemobi/Apresentacao_de_resultados/_RESUMO.md`
- **DFP 2025 / ITR 2T26** (balanço, float, Notas 1/23/24, minoritários) → `fontes_bemobi/ITR_e_DFP/_RESUMO.md`
- **Planilhas de RI** (séries, take rate) → `fontes_bemobi/Planilha_de_resultados/_RESUMO.md`
- **`BEMOBI S.A.docx`** (transcrições do FRE + Brazil Journal sobre a Paytime) → `fontes_bemobi/Outros_BMOB3/`
- **Transcrição do call 2T26 + setor (Pix)** → `Roteiro` §9 (pesquisa web do P7)

Os `[TÉCNICA]` são conhecimento geral de engenharia de pagamentos, trazidos para explicar a mecânica — não
são "fatos da Bemobi". Os `[INFERÊNCIA]` são deduções minhas, sempre sinalizadas.

---
---

# PARTE VIII — A ANATOMIA FINANCEIRA, AGORA COM OS NÚMEROS ABERTOS

*Esta parte foi acrescentada depois de minerar as **notas explicativas da DFP** (Notas 14, 19, 20, 23-27, 30, 31),
que quase nunca entram em uma análise de deck. Aqui cada real de custo e cada real de dívida ganha nome. Todos os totais foram
reconciliados — ver `DADOS_BMOB3.md` §25 (auditoria consolidada, 224 checagens).*

## 8.1 🔬 Para onde vai cada real de CUSTO (CPV) — a dissecação

**`[FATO BEMOBI]`** *(Fonte: DFP Nota 24, consolidado 2025, R$ mil.)*

| Componente | 2025 | % | O que é, tecnicamente |
|---|---|---|---|
| **Custo de mercadorias revendidas** | **967.639** | **76,8%** | os créditos de recarga que a **Multidisplay** compra da operadora e revende. **Puro repasse.** |
| Comissões, direitos autorais e mídia | 127.141 | 10,1% | **revenue-share** com desenvolvedores de apps + marketing de aquisição |
| Depreciação e amortização | 52.224 | 4,1% | amortização das plataformas de software alocadas ao custo |
| **Serviços de terceiros** | **45.082** | **3,6%** | ⭐ *"substancialmente **comissões sobre transações via cartão de crédito**"* — **é o MDR/adquirência** |
| Custos com pessoal | 44.571 | 3,5% | engenheiros/operação alocados diretamente ao serviço |
| Perdas com recargas concedidas | 16.841 | 1,3% | **inadimplência do nanocrédito** (Grupo Tiaxa) |
| Outros | 6.124 | 0,5% | — |
| **TOTAL** | **1.259.622** | 100% | ✅ = linha 3.02 da DRE |

**`[INFERÊNCIA]` A leitura que muda tudo:** **77% do CPV é repasse de recarga.** Se você tirar essa linha, o CPV
"do negócio de tecnologia" é **R$291,98 mm** sobre receita harmonizada de R$728,77 mm → **margem bruta econômica
de ~60%** — entre os 25,7% contábeis e os 72,8% "ajustados". *É a leitura mais honesta das três.*

**🔎 O detalhe técnico que importa para a tese:** a linha de **serviços de terceiros (o MDR) cresceu +56,0% em
2025** — muito acima da receita (+20%). **`[INFERÊNCIA]`** Isso é **exatamente o que a teoria previa**: à medida
que Pagamentos cresce, o custo de processamento (MDR à adquirente) escala junto. É a contraparte do take rate
caindo — **a Bemobi ganha menos por transação e paga mais para processá-la**. Este é o mecanismo, em números, da
compressão de margem.

### Como a empresa chega no "CPV Ajustado" que ela divulga
**`[FATO BEMOBI]`** A planilha de RI reporta CPV Ajustado de **R$195.188**. A ponte é:
```
CPV contábil (Nota 24) ....................... 1.259.622
(−) Custo de mercadorias revendidas .......... (967.639)   ← tira a revenda
(−) Depreciação e amortização ................  (52.224)   ← tira D&A
(−) Custos com pessoal .......................  (44.571)   ← tira pessoal
= CPV "Ajustado" divulgado ...................   195.188   ✅ confere exatamente
```
**`[INFERÊNCIA]`** Ou seja: a "margem bruta de 72,8%" só existe porque **pessoal e depreciação foram movidos para
fora do custo**. Não é errado (é uma convenção de apresentação), mas **você precisa saber disso** para não
comparar essa margem com a de uma empresa que calcula do jeito padrão.

## 8.2 🔬 Para onde vai cada real de DESPESA (SG&A)

**`[FATO BEMOBI]`** *(Fonte: DFP Nota 25, consolidado 2025.)*

| Componente | 2025 | % | Var. YoY | O que é |
|---|---|---|---|---|
| **Despesas com pessoal** | **148.229** | **50,5%** | **+29,6%** | time; o salto veio do **ILP** (§8.5) + câmbio + fim da CPRB |
| **Serviços de terceiros** | **94.653** | **32,3%** | +24,0% | ⭐ *"substancialmente **data center virtual (hosting)**"* — **é a conta de nuvem** |
| Outras despesas | 24.001 | 8,2% | **+163,5%** | ⚠ *"parte relevante refere-se a **provisões para perdas sobre contas a receber**"* (PDD) |
| Depreciação e amortização | 17.179 | 5,9% | −7,4% | — |
| Viagens | 6.338 | 2,2% | +19,7% | — |
| Aluguéis | 2.909 | 1,0% | −0,8% | só contratos < 12 meses (o resto é IFRS-16) |
| **TOTAL** | **293.309** | 100% | **+29,5%** | ✅ = linha 3.04.02 da DRE |

**`[INFERÊNCIA]` A estrutura de custo de uma empresa de software, em dois números:** **83% do SG&A é gente
(50,5%) + nuvem (32,3%)**. Em linguagem de engenharia: é *headcount de engenharia* + *AWS*. Não há
fábrica, não há estoque relevante, não há loja. **É o que "asset-light" significa na prática.**

**⚠ O sinal amarelo:** a **PDD subiu +163,5%**. A empresa atribui à *"dilatação dos prazos de faturas em aberto,
predominantemente nas operações internacionais"* (release 2T25 p10). **`[INFERÊNCIA]`** Traduzindo: clientes
internacionais estão **demorando mais para pagar**, e a empresa está provisionando perda. Em um negócio que já
carrega R$200 mm de *float*, qualidade de recebível é coisa séria — **monitorar**.

## 8.3 🔬 De onde vem o resultado FINANCEIRO (e por que ele é frágil)

**`[FATO BEMOBI]`** *(Fonte: DFP Nota 26, consolidado 2025.)*

| Receitas financeiras | R$ mil | % | | Despesas financeiras | R$ mil | % |
|---|---|---|---|---|---|---|
| Rendimentos de aplicações | 50.279 | 62,3% | | Variações cambiais | (14.027) | 54,1% |
| ⚠ **Ganho com swap de ações** | **22.593** | **28,0%** | | Outras | (7.392) | 28,5% |
| Outras receitas | 7.847 | 9,7% | | IOF sobre transações | (3.229) | 12,5% |
| **Total** | **80.719** | | | **Juros** | **(1.268)** | **4,9%** |
| | | | | **Total** | **(25.916)** | |
| | | | | **LÍQUIDO** | **54.803** | ✅ = DRE 3.06 |

**`[INFERÊNCIA]` Três leituras que ninguém fez:**
1. ⚠ **28% da "receita financeira" não é juro — é marcação a mercado do swap de ações da própria BMOB3.** Não é
   caixa, não é operação, e **inverte de sinal quando a ação cai** (no 2T26 virou −R$5,2 mm).
2. **A empresa paga R$1,268 mm de juros no ano inteiro.** Coerente com dívida de R$19,3 mm. **Para
   dimensionar:** uma empresa com R$245 mm de EBITDA pagando R$1,3 mm de juros tem **cobertura de juros de ~188x**.
   *É por isso que a tese diz que há capacidade de dívida ociosa.*
3. **O financeiro foi 27,6% do lucro antes de impostos** (54.803/198.454). **Com o caixa caindo de R$589 mm (2024)
   para R$328 mm (2T26) e o swap reduzido pela recompra, essa perna some** — no 2T26 o financeiro já é **negativo**.

## 8.4 🔬 A DÍVIDA — o que exatamente a empresa deve

**`[FATO BEMOBI]`** *(Fonte: DFP Nota 19 e 20.)* A Bemobi tem **duas categorias** de obrigação financeira:

**(a) Dívida bancária — uma única linha:**
| | |
|---|---|
| Credor / programa | **BNDES — Mais Inovação** |
| Contrato assinado | 16/04/2025 · **crédito total de R$65.716** |
| Liberado até 31/12/2025 | R$19.700 bruto (**R$19.002 líquido**) |
| **Taxa** | **TR + 2,20% a.a.** ← *subsidiada; o CDI estava ~15%* |
| Carência de principal | até 15/06/2028 (~3 anos) |
| Amortização | **84 parcelas mensais**, fim em **15/05/2035** |
| Saldo 31/12/2025 | **19.286** (429 circ. + 18.857 ñ circ.) |
| Saldo 30/06/2026 | **41.200** |
| **Ainda não sacado** | **≈R$46,0 mm** do contrato |

**`[TÉCNICA]`** Por que isso é interessante: **TR + 2,20%** é dinheiro **muito barato** (a TR é quase zero; o CDI
estava em ~15%). É crédito **direcionado a P&D/inovação**. **`[INFERÊNCIA]`** A Bemobi está financiando
desenvolvimento de software a um custo próximo de zero real — e ainda tem R$46 mm disponíveis.

**(b) Earn-outs (*contraprestações a pagar*) — obrigação de aquisição:**
| Aquisição | 31/12/2025 | % | Mecânica |
|---|---|---|---|
| **Paytime** | **127.376** | 77,4% | opções sobre os 49,9% em **2029 e 2031** (performance 2026-2030) + escrow de R$9.125 até 2031 **corrigido pelo CDI** |
| **Wave Tech** | 19.609 | 11,9% | — |
| **7AZ** | 17.516 | 10,6% | ⭐ **put/call sobre os 49% restantes em 2027**; valor presente subiu de R$6.122 (2024) para R$17.516 (**+R$11.434**, lançado **contra o patrimônio**, não contra o resultado) |
| **TOTAL** | **164.501** | 100% | → **R$172.785 em 30/06/2026** |

**`[INFERÊNCIA]` Por que isto é dívida disfarçada:** são **obrigações contratuais de pagar dinheiro** por
participações. Em análise de PE, tratam-se como ***debt-like items***. Efeito: o caixa líquido "clássico" de
**R$286,8 mm** vira **R$114,0 mm**. *E note o detalhe do 7AZ: o aumento de R$11,4 mm no valor da opção não passou
pelo resultado — foi direto para o patrimônio líquido. É legítimo (IFRS), mas some do lucro.*

## 8.5 🔬 O ILP — como a empresa paga seus executivos (e por que isso vira "add-back")

**`[FATO BEMOBI]`** *(Fonte: DFP Nota 31 + FRE §8.2.)* A Bemobi tem **TRÊS planos** de incentivo simultâneos:

| Plano | Liquidação | Despesa 2025 | % | Mecânica |
|---|---|---|---|---|
| Ações restritas | **em ações** | 7.475 | 38,6% | diretor recebe ações por permanência (entrega anual) |
| ⚠ Ações restritas *phantom* | **em CAIXA** | 8.239 | 42,6% | parcela do bônus vira "ações virtuais"; **recebe DINHEIRO** equivalente ao preço da ação no vesting |
| Matching | **em ações** | 3.633 | 18,8% | diretor **compra ações no mercado** e ganha **1 a cada 2 compradas** (trava de 3 anos) |
| **TOTAL ILP 2025** | | **19.347** | 100% | |

**Parâmetros das outorgas de 2025:** 492.500 ações a **R$13,09** + 21.750 a **R$13,60** (02/01/2025). Saldo
disponível para outorga: **169 mil ações**.

**`[INFERÊNCIA]` Três coisas que isso revela:**
1. **A remuneração da diretoria é ~68% em ações** *(FRE §8.2: R$13,18 mm de R$19,44 mm em 2025)*. Alinhamento
   forte com o acionista — **mas é custo real e recorrente**.
2. ⚠ **Um dos três planos (42,6%) é liquidado EM CAIXA.** Ou seja, **não é "despesa não-caixa"** como se costuma
   assumir de stock-comp — **é desembolso futuro de dinheiro de verdade**. Isso enfraquece o argumento de excluí-lo
   do EBITDA.
3. **O ILP explica o salto de +29,6% nas despesas com pessoal** (§8.2) — a própria empresa diz isso na Nota 25.

**Reconciliação com os "ajustes não recorrentes":**
```
ILP total 2025 (3 planos) ................... 19.347   (~60%)
M&A + reestruturação (implícito) ............ 12.653   (~40%)
= Ajustes não recorrentes (FRE §2.5) ........ 32.000
  × (1 − 34% de imposto) ....................  21.120
  vs. planilha (pós-imposto) ................  21.128   ✅ confere
```

## 8.6 🔬 O ÁGIO — de onde veio cada real (e o risco fiscal escondido)

**`[FATO BEMOBI]`** *(Fonte: DFP Nota 14.)* O intangível de **R$510,8 mm** (2025) se divide em:
**Ágio R$275,9 mm (54,0%)** · **Plataformas desenvolvidas R$138,4 mm (27,1%)** · mais-valia (carteira de
clientes, tecnologia, marca) R$94,1 mm (18,4%) · softwares de terceiros R$2,4 mm.

**`[TÉCNICA]`** "Plataformas desenvolvidas" = **o software feito em casa, capitalizado**. A nota diz que são
*"substancialmente custos com empregados diretamente alocados em seu desenvolvimento"*, com vida útil de **3 a 5
anos**. **Em linguagem de engenharia: é o salário do time de engenharia virando ativo no balanço em vez de despesa.**

**O ágio, decomposto por origem:**
| Origem | R$ mil | % |
|---|---|---|
| ⚠ **Opera / Bemobi (2015)** | **154.933** | **56,2%** |
| Grupo Tiaxa | 40.459 | 14,7% |
| Agenda Edu | 24.999 | 9,1% |
| M4P | 22.755 | 8,2% |
| Paytime (2025) | 18.187 | 6,6% |
| 7AZ | 6.082 | 2,2% |
| Celer (2025) | 5.203 | 1,9% |
| Wave Tech | 3.260 | 1,2% |
| **Bemobi Finance** *(= a "Friday")* | **8** | 0,0% |
| **TOTAL** | **275.886** | ✅ confere |

**`[INFERÊNCIA]` Dois achados:**
1. **Mais da metade do ágio não veio de comprar um negócio** — veio da **reorganização societária Opera↔Bemobi de
   2015** (a Opera comprou a Bemobi; em 2018 a Bemobi incorporou a Opera). **E é exatamente esse ágio que está sob
   autuação fiscal** (§8.7).
2. **A "Bemobi Finance" aparece com ágio de R$8 mil** — confirmação contábil de que a aquisição da **Friday**
   (a instituição de pagamento com licença ITP) está consolidada. *Fecha o achado do P7.*

## 8.7 🚨 O RISCO QUE NINGUÉM VIU — as contingências

**`[FATO BEMOBI]`** *(Fonte: DFP Nota 30.)* Passivos contingentes classificados como **"possíveis"** —
**sem provisão constituída**:

| Natureza | 31/12/2025 | 31/12/2024 | Var. |
|---|---|---|---|
| **Tributários** | **84.506** | 21.142 | **+299,7%** |
| **Cíveis** | **17.598** | 405 | **+4.245%** |
| Trabalhistas | 331 | 0 | — |
| **TOTAL** | **102.435** | 21.547 | **+375,4%** |

**Os dois casos concretos:**
- ⚖️ **Arbitragem M4U (R$16.578):** disputa sobre o earn-out da aquisição do Grupo M4U. **Termo de Arbitragem
  assinado em 29/07/2025.** A empresa pagou R$4.626 em dez/2024 com base em auditoria independente vinculante; **a
  contraparte questionou e abriu arbitragem**. Perda avaliada como "possível"; impacto ainda não estimável.
- 🚨 **Auto de Infração de R$52.616 (11/07/2025):** a Receita autuou a dedução fiscal do **ágio da combinação
  Opera↔Bemobi** referente a **2021 e 2022**. Contexto: a Opera comprou a Bemobi em ago/2015; a Bemobi incorporou
  a Opera em 31/01/2018; desde fev/2018 a empresa **amortiza esse ágio para fins fiscais**. A exposição total
  desse tema é **R$58.557**. A empresa entende que é *"provável que a autoridade fiscal aceite"*.
- Mais **R$25.439** de questionamento de IR/CS na Multidisplay.

**`[INFERÊNCIA]` Por que isto importa muito e por que é um achado:**
- **R$102,4 mm = 10,5% do patrimônio líquido** (R$973,4 mm), **sem provisão**.
- ✅ **Este risco não estava na primeira matriz de riscos — foi incorporado por esta análise como risco nº 11 do `Roteiro_analise_bmob3_PEP.md` §8.** Ele só aparece se você ler a Nota 30 da DFP.
  a Nota 30 da DFP.
- Em **due diligence de PE**, contingência fiscal e arbitragem são item padrão de **ajuste de preço, escrow ou
  indenização contratual**. Se fôssemos comprar, isso entraria na negociação.

## 8.8 🔬 A remuneração da administração — o alinhamento em números

**`[FATO BEMOBI]`** *(Fonte: FRE §8.2 e §8.15; reconciliado com DFP Nota 27.1.)* Diretoria Estatutária (3 membros):

| Componente | 2024 | % | 2025 | % | 2026 (previsto) | % |
|---|---|---|---|---|---|---|
| Salário / pró-labore | 2.946.742 | 17,2% | 3.082.638 | 15,9% | 3.181.081 | 13,0% |
| Benefícios | 412.505 | 2,4% | 482.807 | 2,5% | 524.756 | 2,1% |
| Bônus | 0 | 0% | 0 | 0% | 0 | 0% |
| Participação nos resultados | 2.006.251 | 11,7% | 2.692.527 | 13,9% | 4.893.971 | 19,9% |
| ⭐ **Baseada em AÇÕES** | **11.798.034** | **68,7%** | **13.179.712** | **67,8%** | **15.957.806** | **65,0%** |
| **TOTAL** | **17.163.533** | | **19.437.683** | | **24.557.614** | |

**Maior remuneração individual da Diretoria:** R$7,24 mm (2023) → R$10,52 mm (2024) → **R$11,56 mm (2025)**.
**Conselho de Administração:** **100% pró-labore** (R$863.000 em 2025 para 3 remunerados) — **zero variável, zero
ações**.

**`[INFERÊNCIA]` O que isso diz sobre governança:**
- **A diretoria é remunerada como sócia** (68% em ações) — alinhamento forte, e explica por que o ILP é grande.
- ⚠ **O Conselho não tem nenhum incentivo de longo prazo.** O alinhamento do conselho vem da **participação
  acionária direta** (Ripper com 6,12%), não do pacote de conselheiro. Para uma tese de PE que pretende **mudar a
  política de capital**, isso é relevante: **o conselho não tem incentivo financeiro atrelado ao valor de longo
  prazo da ação.**

## 8.9 📐 A ponte completa: do lucro contábil ao EBITDA ajustado

**`[FATO BEMOBI]`** *(Fonte: planilha `DRE | IS`, bloco "Reconciliação do EBITDA Ajustado".)*
```
LUCRO LÍQUIDO CONTÁBIL (planilha de RI) ............ 156.665   <- DFP auditada: 156.660 (DADOS 22.1d)
(+) Ajustes não-recorrentes (pós-imposto) ..........  21.128   ← ILP + M&A
(+) Amortização de intangíveis de M&A (pós-imp.) ...  11.256   ← mais-valia das aquisições
(−) Resultado do swap (pós-imposto) ................ (18.910)  ← marcação a mercado BMOB3
= LUCRO LÍQUIDO AJUSTADO ........................... 170.139   ✅
(+) Não-controladores ..............................   4.602   ← Paytime/7AZ
(+) IR/CS ..........................................  50.192
(−) Resultado financeiro líquido ................... (32.214)
(−) Equivalência patrimonial .......................     (98)
(+) Depreciações e amortizações ....................  52.346
= EBITDA AJUSTADO .................................. 244.968   ✅
```
⚠ **`[INFERÊNCIA]` Note a pegadinha do D&A:** aqui aparece **52.346**, mas a DFP mostra **69.403** de D&A total.
A diferença de **R$17.057** é a **amortização dos intangíveis das aquisições**, que a empresa tira da base
ajustada. **É mais um lugar onde o "ajustado" faz sumir um custo real de M&A** — e reforça por que o valuation
deve usar o **EBITDA normalizado de R$213,1 mm**.

## 8.10 📊 O histórico completo da DRE ajustada (2021–2T26)

| R$ mil | 2021 | 2022 | 2023 | 2024 | **2025** | 1T26 | **2T26** |
|---|---|---|---|---|---|---|---|
| Receita Líquida Ajustada | 328.184 | 556.328 | 541.202 | 607.498 | **728.768** | 221.989 | **227.340** |
| (−) CPV Ajustado | (100.991) | (155.559) | (144.860) | (172.913) | (197.998) | (70.510) | (72.514) |
| **Lucro Bruto Ajustado** | 227.193 | 400.769 | 396.342 | 434.585 | **530.770** | 151.479 | **154.826** |
| *margem* | *69,2%* | *72,0%* | *73,2%* | *71,5%* | ***72,8%*** | *68,2%* | ***68,1%*** |
| (−) Despesas Operacionais | (106.031) | (220.761) | (219.806) | (234.205) | (285.802) | (76.820) | (75.377) |
| **EBITDA Ajustado** | **121.162** | **180.008** | **176.536** | **200.394** | **244.968** | **74.659** | **79.449** |
| *margem* | ***36,9%*** | *32,4%* | *32,6%* | *33,0%* | *33,6%* | *33,6%* | *34,9%* |
| **Lucro Líquido Ajustado** | 78.078 | 97.306 | 101.853 | 129.300 | **170.139** | 37.342 | **45.176** |
| **Lucro Líquido Contábil** | 75.351 | 85.567 | 91.539 | 120.149 | **156.665** | 34.212 | **33.224** |
| Ajustes não-recorrentes (pós-imp.) | 2.727 | 11.739 | 10.314 | 9.165 | **21.128** | 4.675 | 4.720 |

**`[INFERÊNCIA]` A leitura que ninguém fez:** **a margem EBITDA de 2021 (36,9%) era MAIOR que a de 2025 (33,6%)**.
A aquisição da M4U trouxe **escala mas diluiu margem** (porque trouxe junto o negócio de revenda de recarga, de
13,5% de margem). A recuperação para 34,9% no 2T26 **ainda não voltou ao patamar pré-M4U**. *Isso qualifica a
narrativa de "alavancagem operacional" — parte da melhora recente é recuperação, não expansão inédita.*

---

# PARTE IX — RESUMO EXECUTIVO TÉCNICO

| Pergunta | Resposta em uma linha |
|---|---|
| **Como ganha dinheiro?** | *take rate* sobre TPV (Pagamentos, 49%) + assinatura de software (SaaS, 20%) + taxa por transação de nanocrédito (9%) + assinatura via conta de celular (21%) |
| **Qual o maior custo?** | **repasse de recarga (77% do CPV)** — mas é passa-a-diante. O custo "real" é **pessoal (50% do SG&A) + nuvem (32%)** |
| **Qual o custo que mais cresce?** | **MDR/adquirência: +56% em 2025** — escala com Pagamentos e comprime a margem |
| **Quanto deve?** | **R$41,2 mm** de dívida bancária (BNDES, TR+2,20%) + **R$172,8 mm** de earn-outs = obrigações totais de R$214,0 mm contra R$328,0 mm de caixa |
| **Quanto paga de juros?** | **R$1,27 mm/ano** — cobertura de ~188x. **É a base da tese de alavancagem ociosa** |
| **Como paga os executivos?** | **68% em ações** (3 planos de ILP, um deles liquidado **em caixa**) |
| **Onde está o ativo?** | **R$510,8 mm de intangível**: 54% ágio, 27% software desenvolvido em casa |
| **Qual o risco escondido?** | **R$102,4 mm de contingências sem provisão** (auto de infração de R$52,6 mm sobre o ágio + arbitragem M4U) |
| **Qual o moat provado?** | **acesso/distribuição** (dentro de 7/10 telcos) e **licença ITP**. ❌ *Switching cost é plausível mas NÃO provado — não há NRR divulgado* |
| **Qual a variável mais sensível?** | **take rate: 3,2% (2023) → 2,4% (2T26)** |
| **Onde está o valor preso?** | payout de 100% + dívida de 0,17x + float financiado com equity = **~R$600-900 mm de capacidade ociosa** |

---

# PARTE X — O QUE A SÉRIE TRIMESTRAL REVELOU (e que a análise anual escondia)

> **Por que esta parte existe.** Tudo até aqui foi construído sobre números **anuais** e sobre o último
> trimestre. Quando montamos a série **trimestre a trimestre de 2019 até o 2T26** (está em
> `DADOS_BMOB3.md`, séries trimestrais nas §3, §6 e §9–§11), três coisas apareceram que **não são visíveis no
> anual**. Duas delas mudam como
> você deve pensar no negócio.

## 10.1 O legado não está "perdendo participação" — está morrendo

Até aqui eu te disse que o legado (Assinaturas + Microfinanças) era ~30% da receita e estava "em declínio
relativo". **Isso estava certo para 2025 e está errado para 2026.**

| Crescimento YoY | 1T25 | 2T25 | 3T25 | 4T25 | 1T26 | 2T26 |
|---|---|---|---|---|---|---|
| **Assinaturas** | +25,9% | +12,2% | +11,5% | **−7,1%** | **−9,0%** | **−5,5%** |
| **Microfinanças** | −5,0% | +27,1% | +11,9% | +6,1% | +18,3% | **−4,2%** |

**Traduzindo:** "declínio relativo" significa que a linha cresce menos que o resto, mas **cresce**. O que está
acontecendo agora é diferente: **entram menos reais do que entravam um ano atrás**. As Assinaturas viraram no
4T25 e já acumulam três trimestres de queda; as Microfinanças viraram no 2T26.

**Por que isso importa tecnicamente.** Lembra que as Assinaturas são cobradas **na conta do celular** (DCB —
*Direct Carrier Billing*)? Esse canal depende de duas coisas: (a) o número de assinantes pré-pagos ativos nas
operadoras parceiras e (b) o *billing* da operadora conseguir descontar o valor. Nos mercados emergentes onde
essa linha vive — Nigéria, Egito, Paquistão, Bangladesh —, os dois estão piorando ao mesmo tempo: base
migrando para pós-pago/dados e taxa de sucesso de cobrança caindo. **O modelo tem de projetar contração
absoluta, não crescimento baixo.**

## 10.2 A operação internacional está encolhendo — em reais, não só em percentual

Eu te disse que a fatia internacional caiu de ~38% para 29% porque "a Paytime é 100% Brasil e diluiu o resto".
**Isso é só metade da verdade.**

| | 1T26 | 2T26 |
|---|---|---|
| Receita internacional YoY | **−0,3%** | **−5,7%** |
| Receita Brasil YoY | +56,0% | +53,5% |

Se fosse **só** diluição, a receita internacional ficaria estável em reais e apenas perderia peso. Mas ela
**caiu**. São duas causas somadas:
1. **Câmbio** — o Real se fortaleceu, e receita em naira/libra egípcia/rupia vale menos em reais.
2. **O derretimento do legado** — porque os negócios internacionais **são** o legado. Apps Club e microfinanças
   são internacionais; Pagamentos e SaaS são Brasil. **A geografia e o mix são a mesma coisa vista de dois
   ângulos.** Quando o legado cai, o internacional cai junto — não é coincidência.

> **A implicação para a tese:** a exposição cambial da Bemobi vai **diminuir sozinha** com o tempo, porque o
> pedaço em moeda estrangeira é justamente o que está encolhendo. Isso é bom para a previsibilidade — e ruim
> para a receita.

## 10.3 A alavancagem operacional é real, mas a janela importa

Este é o ponto onde é fácil enganar a si mesmo (e eu quase fiz).

| Como % da receita | 2021 | 2022 | 2023 | 2024 | 2025 | 2T26 |
|---|---|---|---|---|---|---|
| **SG&A** | 32,3% | 39,7% | **40,6%** | 38,6% | 39,2% | **33,2%** |
| **CPV** | 30,8% | 28,0% | 26,8% | 28,5% | 27,2% | **31,9%** |
| Margem bruta | 69,2% | 72,0% | 73,2% | 71,5% | 72,8% | **68,1%** |
| **Margem EBITDA** | 36,9% | 32,4% | 32,6% | 33,0% | 33,6% | **34,9%** |

**A história verdadeira, em três atos:**
- **Ato 1 (2021→2023):** a empresa compra M4U, Tiaxa, 7aZ e Agenda Edu. O SG&A **sobe** de 32,3% para 40,6% —
  integrar custa caro: times duplicados, sistemas para unificar, consultoria.
- **Ato 2 (2023→2T26):** a integração amadurece e o SG&A **cai** para 33,2%. **7,5 pontos percentuais de
  diluição** — este é o número honesto.
- **Ato 3 (o que está acontecendo agora):** ao mesmo tempo, o **CPV sobe** de 26,8% para 31,9%, porque Paytime
  e Pix têm margem bruta menor. A margem bruta cai 473 bps.

**O resultado líquido:** a margem EBITDA **sobe** (33,6% → 34,9%) porque a diluição do SG&A foi maior que a
compressão da bruta. **É alavancagem operacional de verdade — mas só desde 2023.**

> ⚠ **A armadilha:** se você comparar o SG&A de hoje (33,2%) com o de **2021** (32,3%), conclui que **não houve
> diluição nenhuma** — os dois são praticamente iguais. Usar "o SG&A caiu desde 2021" seria falso. **Sempre
> declare a janela: do pico de 2023 (−7,5 p.p.) ou desde 2022, primeiro ano cheio pós-M4U (−6,5 p.p.).**

**E a pergunta que decide a tese de margem:** o SG&A já voltou ao nível de 2021. **Quanto mais dá para
diluir?** Se o CPV continuar subindo (mix de Pix e Paytime) e o SG&A não tiver mais espaço, a margem EBITDA
para de subir. *É a sensibilidade número um do modelo, ao lado do take rate.*

## 10.4 A transformação do mix foi **comprada**, não construída

| Pagamentos como % da receita | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2T26 |
|---|---|---|---|---|---|---|---|---|
| | 2,1% | 2,8% | 10,5% | **31,9%** | 34,4% | 34,8% | 39,2% | **49,3%** |

Olhe os dois saltos: **10,5% → 31,9% em 2022** e **34,8% → 49,3% em 2026**. Eles coincidem exatamente com a
consolidação da **M4U** (4T21) e da **Paytime** (dez/2025). **Entre um salto e outro — de 2022 a 2024 — o mix
ficou praticamente parado** (31,9% → 34,8%).

Isso **não invalida** a tese: o motor orgânico de Pagamentos cresce +34% ao ano de verdade, sem aquisição. Mas
**desmonta a narrativa de "transformação orgânica"** que a empresa comunica. Como analista, você precisa saber
diferenciar as duas coisas — e é a primeira pergunta de quem avalia a tese.

> **A linha que ninguém elogia e devia:** o **SaaS** cresce ~20% ao ano de forma estável, **sem depender de
> aquisição nenhuma**. É o único motor genuinamente orgânico e previsível da companhia. Está em 20,3% da
> receita e some no meio da história de Pagamentos.

---

# PARTE XI — TRÊS ARMADILHAS NA PLANILHA DA PRÓPRIA EMPRESA

> **Por que um estudante de computação vai gostar desta parte:** é literalmente um bug de dados em produção.
> A planilha oficial de RI da Bemobi tem **três inconsistências internas**. Duas são pequenas; uma é grave o
> bastante para fazer você errar o CAGR em 10 pontos percentuais. *Detalhamento completo em
> `DADOS_BMOB3.md` §22.*

## 11.1 🔴 O mesmo ano, dois lucros diferentes, no mesmo arquivo

A planilha tem duas abas relevantes: `KPIs` (os indicadores) e `DRE | IS` (a demonstração de resultados). Para
**2023**, elas discordam:

| Indicador (2023) | aba `KPIs` | aba `DRE \| IS` | Diferença |
|---|---|---|---|
| Lucro líquido **ajustado** | **R$120.348,7 mil** | **R$101.853,4 mil** | **−15,4%** |
| Lucro líquido **contábil** | R$86.932,4 mil | R$91.539,0 mil | +5,3% |

**A causa, reconstruída célula a célula na fonte** *(e ela é diferente da explicação intuitiva — vale reparar,
porque é uma lição sobre não aceitar a primeira hipótese que "explica" o dado)*:
- A linha `Resultado atribuído aos não-controladores` (L21) **não está vazia em 2023**: traz **+53**. Ela existe e
  é preenchida em todos os anos (+53 · −696 · −4.602).
- As linhas `Amortização de Intangíveis de M&A` (L26) e `Resultado do swap` (L27) estão vazias em **2023 e também
  em 2024** — só aparecem em **2025**.
- 🚨 **O gap de R$18,5 mm não fecha com as células visíveis.** As linhas de ajuste da própria aba somam −10.314,4
  e levam o ajustado ao **contábil** (101.853,4 − 10.314,4 = 91.539,0 ✓) — **não** ao valor da aba `KPIs`.

**Em linguagem de programação:** não é um *backfill* parcial de colunas novas, como parecia à primeira vista. É
pior — **as duas abas calculam a mesma métrica por definições diferentes, e a definição usada na `KPIs` não está
documentada em lugar nenhum do arquivo.** É o equivalente a duas funções com o mesmo nome e corpos diferentes,
sem nenhum teste que as compare. *A `KPIs` é a internamente consistente; a `DRE | IS` só é confiável de 2024 em
diante.*

**O estrago se você não perceber:**

| Como você calcula o crescimento 2023→2025 | Resultado | CAGR de 2 anos |
|---|---|---|
| Misturando as bases (2023 da aba `DRE`) | +67,0% | **29,2%** |
| Base consistente (tudo da aba `KPIs`) | +41,4% | **18,9%** |
| **Erro embutido** | +25,6 p.p. | **+10,3 p.p.** |

> **A regra:** para qualquer série histórica de lucro, **use a aba `KPIs`** — é a única internamente
> consistente de 2019 a 2T26. A aba `DRE | IS` só é confiável de **2024 em diante**.

## 11.2 🟠 Em 2024 a conta não fecha por causa dos minoritários

A DRE tem um encadeamento: `lucro operacional − imposto − minoritários = lucro líquido ajustado`. Testamos
isso nos 11 períodos. Em **2025 fecha na casa decimal**; em **2024 sobra exatamente R$696 mil** — que é
precisamente o valor dos não-controladores. Ou seja: **em 2024 a dedução não foi aplicada**.

Efeito: o crescimento reportado de 2024 para 2025 sai como **+31,6%**; na mesma base, é **+32,3%**. Pequeno,
mas o sinal importa — a linha de minoritários **explodiu** (R$696 mil → R$4.602 mil) por causa da Paytime, e é
o item que mais cresce na DRE.

## 11.3 🟡 R$2,8 milhões de custo sem endereço

No **4T25**, o total do CPV ajustado é **R$2.810 mil maior** que o único componente aberto — e a linha "Outros
custos" está **zerada**. Os outros três trimestres de 2025 fecham perfeitamente. É 4,3% do EBITDA do trimestre
entrando no modelo sem origem identificada.

---

> ### 🎯 O que fazer com tudo isso
> Estas três armadilhas viraram **regras de higiene de dados** no blueprint do modelo
> (`Roteiro_analise_bmob3_PEP.md` §11.5) e **três perguntas diretas para o RI** (§12.B). É assim que se trata
> um dado inconsistente numa diligência de verdade: **não se conserta em silêncio nem se ignora — documenta-se,
> pergunta-se à companhia, e enquanto não há resposta, usa-se a base conservadora.**

---

# PARTE XII — O *FLOAT*: O CONCEITO MAIS IMPORTANTE E MENOS EXPLICADO DO NEGÓCIO

> Se você entender só uma coisa desta parte, entenda esta: **a Bemobi movimenta R$3,9 bilhões por trimestre
> que não são dela.** O que acontece com esse dinheiro enquanto ele está "em trânsito" define metade da tese
> de investimento.

## 12.1 O que é *float*, com uma analogia de sistema

Imagine que você mantém um servidor que recebe requisições de pagamento e as encaminha adiante. Entre o
`recebe()` e o `repassa()` existe uma **fila**. Enquanto a mensagem está na fila, ela ocupa memória — memória
que **você** precisa ter alocado, mesmo que a mensagem não seja sua.

O *float* é essa fila, só que com dinheiro. A sequência real:

```
1. Cliente final paga a conta de água        →  o dinheiro sai do banco dele
2. Adquirente/arranjo processa                →  D+0 (Pix) até D+30 (cartão parcelado)
3. Adquirente credita a Bemobi                →  vira "Valores a RECEBER das adquirentes" (ATIVO)
4. Bemobi repassa à Aegea                     →  era "Valores a REPASSAR a parceiros" (PASSIVO)
```

Entre os passos 3 e 4 há um descasamento de prazo. **Se a Bemobi recebe em D+30 e repassa em D+2, ela precisa
adiantar o dinheiro do próprio bolso por 28 dias.** Multiplique isso por milhões de transações e você tem uma
linha de balanço.

## 12.2 Os números reais, e por que são maiores do que você imagina

| R$ milhões — 2T26 | Valor | O que é |
|---|---|---|
| **A receber das adquirentes** (ativo) | **768,0** | dinheiro que já é da Bemobi, mas ainda não chegou |
| **A repassar a parceiros** (passivo) | **567,9** | dinheiro que está com a Bemobi, mas não é dela |
| **= *Float* líquido** | **200,1** | **o que a Bemobi financia do próprio caixa** |

**Repare no tamanho.** Os R$768 milhões a receber são **maiores que a receita anual da companhia**
(R$728,8 mm em 2025). O balanço de uma empresa de pagamentos não se parece com o de uma empresa de software —
parece com o de um banco pequeno.

**E em 2021 essas duas linhas eram ZERO.** Todo esse capital de giro apareceu em quatro anos, junto com o
negócio de pagamentos.

## 12.3 Por que isso é simultaneamente o maior risco e a maior oportunidade

**O risco.** R$200 milhões de capital próprio estão presos nessa fila. Isso é dinheiro que **não** paga
dividendo, **não** compra empresa, **não** rende. E ele **cresce com o TPV** — quanto mais a Bemobi vende,
mais capital fica preso. É crescimento que **consome** caixa em vez de gerar.

**A oportunidade — e aqui está a tese.** Esse ativo tem uma característica que quase nenhum outro capital de
giro tem: **ele é excelente colateral**. Não é estoque que pode encalhar nem recebível de cliente duvidoso —
é **crédito contra adquirentes e operadoras**, contrapartes grandes, reguladas e com risco de crédito baixo.

**Bancos financiam exatamente esse tipo de ativo, com desconto pequeno.** É o produto mais commoditizado do
mercado de crédito corporativo brasileiro.

> **A pergunta que resume a tese de PE:** *por que uma empresa financia com **capital próprio** (o mais caro
> que existe) um ativo que o mercado financia com **dívida barata**?*
>
> **A resposta, dada pela própria gestão no call do 2T26:** é *"decisão da companhia"*. Ou seja — **não é
> restrição, é escolha.** E escolhas se mudam quando o dono muda.

## 12.4 🚨 O sinal amarelo que a série trimestral revelou

Nós definimos, antes de olhar os dados, um critério de falsificação: *"se o float crescer mais rápido que o
TPV, o consumo de caixa é estrutural e não cíclico — e a tese enfraquece"*.

| | 1T25 | 2T25 | 3T25 | 4T25 | 1T26 | 2T26 |
|---|---|---|---|---|---|---|
| *Float* líquido (R$ mm) | 80,3 | 94,2 | 148,0 | 160,1 | 185,6 | 200,1 |
| TPV (R$ bi) | 2,4 | 2,5 | 2,9 | 3,1 | 3,5 | 3,9 |
| ***Float* / TPV** | **3,3%** | 3,8% | **5,1%** | 5,2% | 5,3% | 5,1% |

**O critério foi atingido: o float subiu de 3,3% para 5,1% do TPV.**

**Mas leia a forma da curva, não só os extremos.** Houve um **salto** entre o 2T25 e o 3T25 (3,8% → 5,1%) e,
desde então, **três trimestres praticamente estáveis** em 5,1–5,3%. Isso é o padrão de uma **mudança de
patamar**, não de uma deterioração progressiva.

**Duas explicações plausíveis para o degrau**, ambas compatíveis com os fatos:
1. **A Paytime** entrou na consolidação e tem ciclo de liquidação diferente (B2B2B, com mais intermediários).
2. **O mix de Pix aumentou.** Pix liquida em D+0 do lado do recebimento, mas os acordos de repasse com
   clientes enterprise têm prazos próprios — o descasamento pode ter mudado.

> **O que fazer com isso, na prática:**
> - **O modelo tem de projetar o float em ~5% do TPV**, não nos 3,3% de 2025. A ~5%, um TPV anual de R$20 bi
>   implica **~R$1,0 bilhão** de capital de giro a financiar — cinco vezes o de hoje.
> - **Isso torna a alavanca de dívida colateralizada MAIS valiosa, não menos** — há mais capital a liberar.
> - **Mas encarece o caso-base**, porque o comprador herda uma necessidade de giro maior.
> - **Novo gatilho de alerta: *float*/TPV acima de 5,5% por dois trimestres.** Aí a hipótese de "mudança de
>   patamar" cai e vira deterioração de verdade.

---

# PARTE XIII — DUAS ARMADILHAS DE LEITURA QUE VALEM UMA VIDA DE ANALISTA

## 13.1 A demonstração de fluxo de caixa é **acumulada**, não trimestral

Esta é a pegadinha mais fácil de cair e a mais cara.

Na planilha de RI da Bemobi, as colunas trimestrais da DFC **não são o trimestre** — são o **acumulado do ano
até ali** (o que em inglês se chama *year-to-date*):

| Coluna da planilha | O que ela realmente contém |
|---|---|
| `31/03/2025` | só o 1º trimestre |
| `30/06/2025` | **1º + 2º** trimestres |
| `30/09/2025` | **1º + 2º + 3º** |
| `31/12/2025` | **o ano inteiro** |

**Para obter o trimestre isolado:** `trimestre_n = YTD_n − YTD_(n−1)`. Em código, é um `diff()` sobre a série.

**Por que isso importa tanto:** olhe a diferença entre ler direto e descumular.

| FCF (R$ mil) | 1T25 | 2T25 | 3T25 | 4T25 | 1T26 | 2T26 |
|---|---|---|---|---|---|---|
| **Lendo direto (errado)** | 16.197 | 29.630 | 40.161 | 60.998 | −24.618 | 15.246 |
| **Descumulado (certo)** | 16.197 | **13.433** | **10.531** | **20.837** | −24.618 | **39.864** |

Lendo direto, você conclui que o FCF **cresce todo trimestre** — uma trajetória linda. Descumulado, você vê
que o FCF **caiu** três trimestres seguidos em 2025 (16,2 → 13,4 → 10,5) e que o **1T26 queimou R$24,6 mm**.

**São histórias opostas a partir do mesmo arquivo.**

> **A regra geral:** sempre que abrir uma DFC ou DRE trimestral no Brasil, **teste se é acumulada** somando os
> quatro trimestres e comparando com o ano. Se der o dobro, é acumulada. Leva 10 segundos e evita um modelo
> inteiro errado.

## 13.2 Um número que cai 80% e ninguém comenta

O **caixa líquido ajustado** (caixa + aplicações − dívida − earn-outs) é o número que um comprador olha
primeiro, porque define quanto de cheque ele precisa dar.

| | 2023 | 2024 | 1T25 | 2T25 | 3T25 | 4T25 | 1T26 | **2T26** |
|---|---|---|---|---|---|---|---|---|
| Caixa líquido ajustado (R$ mm) | 478,3 | **578,0** | 509,8 | 456,7 | 438,6 | 179,4 | 138,4 | **114,0** |

**Caiu 80% em 18 meses.** As três causas, todas rastreáveis:
1. **R$288,0 mm** devolvidos ao acionista em 2025 (dividendos + recompra);
2. **R$164,5 mm** de earn-out da Paytime reconhecidos no 4T25 (por isso o degrau entre 3T25 e 4T25);
3. o **capital de giro** crescendo (a Parte XII).

E o **patrimônio líquido** acompanhou: R$1.170,0 mm (2024) → **R$968,6 mm** (2T26).

> **Por que isso é decisivo e não aparece em lugar nenhum:** todo relatório de sell-side e o próprio case do
> grupo descrevem a Bemobi como "empresa com caixa líquido robusto". **Era verdade em 2024.** Quem usar aquele
> balanço como referência hoje **superestima a folga em quase meio bilhão de reais**.
>
> Para a tese, isso tem um efeito duplo e vale entender os dois lados:
> - **Contra:** encarece a entrada. O *sources & uses* parte de R$114 mm, não de R$578 mm.
> - **A favor:** **cria urgência**. Enquanto a empresa distribuir 100% do lucro, ela continua consumindo a
>   própria folga que a tese de PE quer capturar. **A janela não é permanente** — e esse é um argumento
>   legítimo de *timing* para o comitê de investimento.

---
---

# PARTE XIV — APROFUNDAMENTO TÉCNICO: o que dá para conversar de igual para igual com o RI

> **Por que esta parte existe.** As Partes I–XIII explicam *o que* a Bemobi faz. Esta aprofunda **três mecanismos**
> que mudam o nível da conversa com o RI e o management. São os três lugares onde a técnica encontra a tese: **a economia da
> sub-adquirência** (de onde vem o take rate), **o stack de Open Finance / Pix Automático** (a ameaça e a defesa)
> e **o descasamento de liquidação** (de onde nasce o *float*). Tudo aqui é `[TÉCNICA]` (mecânica geral do setor)
> ou `[INFERÊNCIA]`, salvo onde marco `[FATO BEMOBI]` com fonte — a Bemobi **não abre** a decomposição do próprio
> take rate, então nada de número inventado.

## 14.1 De onde vem o take rate — a cascata do MDR, em números

**`[TÉCNICA]`** Quando você paga R$100 no crédito, o lojista recebe ~R$97,5. A diferença — o **MDR** — se divide,
grosso modo, assim (valores *ilustrativos do mercado brasileiro*, não da Bemobi):

```
R$100 pagos no cartão de crédito
  (−) Interchange (vai para o BANCO EMISSOR) ........ ~1,10   ← a maior fatia, definida por bandeira/BCB
  (−) Bandeira (Visa/Master/Elo) ................... ~0,10
  (−) Adquirente (Cielo/Rede/Stone) ................ ~0,80   ← margem do credenciador
  (−) Sub-adquirente (a camada da Paytime) ......... ~0,50   ← ONDE A BEMOBI ENTRA
  = lojista recebe ................................. ~97,50
```

**`[INFERÊNCIA]`** A Bemobi, como **sub-adquirente**, captura a última fatia (a de agregação/tecnologia) — e é por
isso que o **take rate de 2,4%** é *muito menor* que o MDR cheio de 2,5–3%: ela não fica com o interchange (é do
banco) nem com o spread do adquirente; fica com o pedaço de **orquestração + sub-adquirência + tecnologia**. Agora
some o Pix: no Pix **não existe interchange nem MDR gordo** — o custo é de frações de %. Então, quando o mix migra
de cartão para Pix, **a base sobre a qual a Bemobi tira sua fatia encolhe**. *É esta a mecânica, em números, da
compressão do take rate de 3,2% (2023) para 2,4% (2T26)* — o mesmo fenômeno da §7.1, agora com a cascata à mostra.

> **A pergunta que isso arma para o RI** *(ver §17)*: *"do take rate de 2,4%, quanto vem de sub-adquirência de
> cartão (que o Pix comprime) e quanto vem de tarifa fixa de tecnologia/orquestração (que o Pix não comprime)?"*
> A resposta separa "erosão estrutural" de "mix temporário" — e a Bemobi nunca divulgou isso.

## 14.2 O stack Open Finance → ITP → Pix Automático (a ameaça e a defesa, tecnicamente)

**`[TÉCNICA]`** Três camadas que costumam ser confundidas — e a diferença entre elas **é** a tese de risco #2:
- **Pix comum:** o pagador inicia, no app do próprio banco, uma transferência instantânea. Custo baixo, mas **é
  ele quem age** a cada vez.
- **Open Finance / ITP (Iniciador de Transação de Pagamento):** um terceiro **licenciado** pode *iniciar* um Pix
  em nome do usuário, com consentimento — sem o usuário abrir o app do banco. É o que habilita o **Pix por
  biometria** e a **JSR** (Jornada Sem Redirecionamento, Res. BCB 406): pagar sem sair do app do lojista.
- **Pix Automático (lançado em jun/2025):** **débito recorrente** via Pix — o usuário autoriza uma vez e as
  cobranças mensais rodam sozinhas. **É o trilho que compete diretamente com o motor de recorrência da Bemobi**:
  se uma Aegea pode debitar a conta de água todo mês via Pix Automático nativo do banco, para que precisa da
  régua de recorrência da Bemobi?

**`[FATO BEMOBI + INFERÊNCIA]`** A defesa da Bemobi é **não competir contra o trilho, e sim operar sobre ele**:
ela comprou a licença **ITP** (via *Friday*, 2024 — confirmada no balanço pelo ágio de R$8 mil da "Bemobi
Finance", §8.6) e detém **49% da Bemobi Finance IP**, pré-operacional, sujeita ao BCB. *(Fonte: FRE §1.6/§4.2;
`DADOS_BMOB3.md` §20.)* **`[INFERÊNCIA]`** Ser ITP significa que a Bemobi pode *iniciar* o Pix Automático **como
orquestradora** — cobrando pela camada de tentativa/roteamento/conciliação que o banco não faz. O risco é
**bilateral**: mais trilhos para orquestrar (bom) × comoditização da recorrência simples (ruim). E é
**embrionário**: o Pix Automático era **~0,03% das transações Pix** em mai/26 *(`DADOS_BMOB3.md` §18)* — ainda não
precificado pelo mercado, o que é exatamente por que vale mapear antes dos outros.

## 14.3 O descasamento de liquidação — a mecânica que cria o *float*

**`[TÉCNICA]`** O *float* (Parte XII) não é uma escolha contábil; ele nasce de um **descasamento de prazos de
liquidação** entre o que a Bemobi *recebe* e o que ela *repassa*:

| Trilho | Quando a Bemobi RECEBE do arranjo | Quando ela REPASSA ao cliente |
|---|---|---|
| **Pix** | D+0 (segundos) | conforme o contrato com o cliente (pode ser D+0 a D+30) |
| **Cartão à vista** | ~D+1 a D+2 | idem |
| **Cartão parcelado** | **D+30, D+60… por parcela** | conforme contrato |
| **DCB (conta de celular)** | no ciclo de fatura da operadora (até ~30–60 dias) | conforme contrato |

**`[INFERÊNCIA]`** O sinal do *float* depende de quem "espera" mais. Quando a Bemobi **recebe depois** e **repassa
antes** (adianta ao cliente/parceiro), ela imobiliza capital — é o caso hoje (float líquido **positivo** de
R$200 mm, §11). O degrau de 3,8% → 5,1% do TPV no 3T25 *(`DADOS_BMOB3.md` §11.1)* é consistente com **mais Pix
(recebe D+0 mas o repasse contratual não encurtou) + a Paytime (B2B2B, com mais intermediários no ciclo)**. Para
o modelo, o que importa é: **o descasamento é contratual e renegociável** — encurtar o prazo de repasse ou
alongar o de recebimento move o float, e essa é uma das alavancas operacionais que um dono de PE mexeria.

---

# PARTE XV — O MAPA DE RISCOS DO FORMULÁRIO DE REFERÊNCIA (mineração completa)

> **Por que esta parte existe.** O objetivo é **minerar de verdade os fatores de risco do
> FRE** e amarrá-los à tese. As Partes VII e VIII trataram os riscos *tecnicamente*; aqui cada risco vira uma
> **ficha de diligência**: fonte na fonte primária (com página), **mecanismo**, **KPI de alerta observável** (o
> gatilho que dispara o monitoramento) e **qual tese ele ataca**. Os 5 primeiros são declarados **pela própria
> empresa** (FRE §4.2, p.128); os demais são acréscimos da nossa auditoria (DFP/ITR/planilha) que a empresa **não
> lista** — e é essa diferença que separa nossa leitura da ingênua.

### 15.1 Os 5 riscos declarados pela empresa (FRE §4.2, p.128)

| # | Risco (palavras da empresa) | Mecanismo técnico | KPI de alerta (o gatilho a monitorar) | Tese que ataca |
|---|---|---|---|---|
| **R1** | **Cibersegurança**, proteção de dados, imagem/reputação *(o nº 1 da empresa)* | processa ~R$15,6 bi/ano de TPV e guarda dados de pagamento de milhões; um vazamento/fraude em escala destrói a confiança enterprise. Defesas padrão: tokenização, PCI-DSS, ISO 27001, segregação de ambiente — a empresa **não detalha as dela** | incidentes divulgados; certificações (PCI-DSS/ISO 27001); gasto em segurança; multas LGPD | o **moat de acesso** — um incidente com Claro/Vivo/Aegea pode custar a conta inteira |
| **R2** | **Inovação tecnológica** e **disrupção nos meios de pagamento** | **Pix Automático** comoditiza a recorrência simples (§14.2); se o banco debita nativamente, a régua da Bemobi vira opcional | adoção do Pix Automático (% das transações Pix — hoje ~0,03%); share de recorrência iniciada por banco vs. por orquestrador | a receita de **Pagamentos** e o **take rate** |
| **R3** | **Concentração em determinados clientes** | Claro e Vivo **cada >10%** da receita; **121 das 162** contas enterprise são telecom (herança do DCB) — perder uma atinge >10% de uma vez | renovação/prazo dos contratos Claro/Vivo (FRE §1.15, não aberto); % exato de Claro+Vivo (**não divulgado — pedir ao RI**) | a **estabilidade da receita** e o **valuation de entrada** |
| **R4** | Regulatório como **subcredenciador no SPB** | está no perímetro do **BCB**; mudanças em regras de subcredenciamento (capital, liquidação, limites) atingem o modelo de sub-adquirência e o *float* | normas do BCB sobre arranjos de pagamento; status/licenciamento da **Bemobi Finance IP (49%)** | o modelo de **sub-adquirência** (Paytime) e a **alavanca do float** |
| **R5** | **Crédito e remessa de divisas** em emergentes + **variação cambial** | 38,1% da receita é internacional (naira, libra egípcia, rupia…); a **PDD subiu +163,5%** em 2025 por dilatação de prazos internacionais | PDD / receita internacional; prazo médio de recebível; controles cambiais nos países do legado | a **qualidade do recebível** e a **receita internacional** (que já encolhe, §10.2) |

**Risco de mercado (FRE §4.3):** a exposição cambial vem **apenas da operação internacional**; a **Bemobi
International AS (Noruega)** é a entidade com maior presença internacional. **`[INFERÊNCIA]`** Como o pedaço em
moeda estrangeira é justamente o legado que **encolhe**, a exposição cambial **diminui sozinha** com o tempo — bom
para previsibilidade, ruim para a receita.

### 15.2 Os riscos que a empresa NÃO lista, mas a fonte primária revela

| # | Risco (achado da nossa auditoria) | Fonte | KPI de alerta | Tese que ataca |
|---|---|---|---|---|
| **R6** | **Contingências sem provisão — R$102,4 mm (+375%, = 10,5% do PL)**: auto de infração de R$52,6 mm sobre a dedução do ágio Opera↔Bemobi + arbitragem do earn-out da M4U | DFP Nota 30 *(`DADOS` §13)* | Nota 30 a cada tri; desfecho da arbitragem M4U; andamento do auto de infração | o **equity value** — em DD de PE vira escrow / ajuste de preço |
| **R7** | **Diluição por minoritários** — Paytime é 50,1%; minoritários já são **13,2%** do lucro consolidado (2T26) e crescem | DFP DRE *(`DADOS` §7.5)* | % de minoritários na DRE; exercício das opções da Paytime (2029/2031) | o **lucro atribuível aos controladores** (base do P/E) |
| **R8** | **Consumo de capital pelo *float*** — float/TPV subiu de 3,3% para ~5,1% | *(`DADOS` §11.1)* | **float / TPV > 5,5% por 2 trimestres** = deterioração estrutural | a **alavanca III** (a folga que a tese quer liberar) |
| **R9** | **Compressão de take rate** — 3,2% (2023) → 2,4% (2T26), −25% | planilha `KPIs` L12 *(`DADOS` §6.1)* | take rate trimestral; mix Pix vs. cartão | a **receita de Pagamentos** e a **margem** |
| **R10** | **Risco contábil / de base** — receita e EBITDA existem em várias bases; add-backs "não recorrentes" **+132%** num serial acquirer de 8 aquisições | DFP Notas 23/24; FRE §2.5 *(`DADOS` §7)* | crescimento dos "não recorrentes"; distância EBITDA ajustado (245) vs. normalizado (213) | o **múltiplo de entrada** (usar R$213 mm, não R$245 mm) |
| **R11** | **Erosão do colchão de caixa** — caixa líquido ajustado caiu **80% em 18 meses** (R$578→114 mm) | *(`DADOS` §10.2)* | caixa líquido ajustado por tri; manutenção do payout de 100% | a **folga de balanço** (o *sources & uses* parte de R$114 mm) |
| **R12** | **Key-person (Ripper)** — CEO concentra estratégia, rosto do mercado e 2º maior acionista (6,12%), com 3 conselhos externos; diretoria enxuta (2–4) para quem integrou 8 aquisições | FRE §7.3 *(`DADOS` §14.1)* | mudanças na diretoria; existência de plano de sucessão; profundidade da 2ª linha | a **continuidade da execução** que sustenta a tese operacional |

> **`[INFERÊNCIA]` A leitura que amarra tudo:** os riscos **declarados** pela empresa são os *de mercado e
> tecnologia* (cyber, disrupção, concentração, regulação, FX) — os que qualquer leitor de release já conhece. Os
> riscos que **movem a tese de PE** (R6–R11) são **contábeis e de estrutura de capital**, e a empresa **não os
> lista** porque não são "riscos do negócio" — são consequências da **política de capital** (payout de 100% +
> float com equity). *É exatamente por isso que a tese é de realocação de capital, não de operação.*

### 15.3 📦 O cruzamento com a matriz do Roteiro §8 — ✅ **integrado**

*Estes 12 riscos **já foram integrados** à matriz do `Roteiro_analise_bmob3_PEP.md` §8, que hoje tem **16 riscos**
(o R12, key-person, entrou como o #16). A tabela de reconciliação R1–R12 ↔ #1–#16 está no próprio §8. Esta lista
permanece aqui porque organiza os riscos **pela origem da evidência** (declarados pela empresa × revelados pela
auditoria), enquanto a do Roteiro os ranqueia **por materialidade para a tese** — duas lentes, os mesmos riscos.*

- **R1 Cibersegurança** *(nº 1 da empresa; hoje na matriz)* — KPI: incidentes/certificações/gasto em segurança →
  ataca o moat de acesso. **Confirmar se está na matriz com KPI.**
- **R2 Disrupção/Pix Automático** — KPI: % do Pix que é Automático → ataca take rate/Pagamentos. **Ligar à defesa
  ITP (§14.2).**
- **R3 Concentração Claro/Vivo** — KPI: % de Claro+Vivo (pedir ao RI) + prazo de contrato (FRE §1.15) → ataca
  receita/entrada.
- **R4 Subcredenciador/SPB** — KPI: normas do BCB + status Bemobi Finance IP → ataca sub-adquirência/float.
- **R5 Crédito+FX emergentes** — KPI: PDD/receita internacional → ataca qualidade de recebível.
- **R6 Contingências R$102,4 mm** — KPI: Nota 30 + desfecho arbitragem/auto de infração → ataca equity value
  (escrow). **Item de negociação obrigatório numa DD.**
- **R7 Minoritários Paytime** — KPI: % de minoritários na DRE + opções 2029/2031 → ataca lucro dos controladores.
- **R8 Float/capital de giro** — KPI: **float/TPV > 5,5% por 2 tri** → ataca a alavanca III.
- **R9 Take rate** — KPI: take rate trimestral + mix Pix → ataca receita/margem.
- **R10 Base contábil / add-backs** — KPI: crescimento dos "não recorrentes" → ataca o múltiplo (usar EBITDA
  normalizado R$213 mm).
- **R11 Erosão do caixa** — KPI: caixa líquido ajustado por tri → ataca a folga do *sources & uses*; **é também um
  argumento de *timing*** (a janela se fecha enquanto o payout for 100%).
- **R12 Key-person (Ripper)** — KPI: sucessão/2ª linha → ataca a continuidade da execução.

> **Mapeamento tese ↔ risco (para o P4):** a **tese central** (valor preso na estrutura de capital) é *reforçada*
> por R8, R10 e R11 e *atacada* por R6 (contingência pode consumir a folga que a tese libera). A **tese
> operacional** (crescer via *wallet penetration*) é atacada por R9 (take rate) e R2 (desintermediação). A **tese
> de estrutura de deal** (Otello como vendedor) é independente destes — depende da governança (§15 do DADOS).

---

# PARTE XVI — DRIVERS DE VALOR, BARREIRAS DE ENTRADA E AVENIDAS DE CRESCIMENTO

> **Por que esta parte existe.** Entender o risco é metade; a outra metade é entender **de onde vem o valor** e
> **por que ele é defensável**. Aqui sintetizo, com cada afirmação ancorada num número do `DADOS_BMOB3.md`, os
> *drivers*, as *barreiras* e as *avenidas* — a matéria-prima das teses de apoio do P4.

### 16.1 Os drivers de valor (o que faz o número crescer)
1. **Wallet penetration de 3,8%** *(`DADOS` §6.3)* — a Bemobi captura só 3,8% do TPV dos clientes que **já
   atende**. O crescimento não depende de conquistar clientes novos, e sim de **aprofundar** os existentes
   (cross-sell de Pagamentos sobre a base de SaaS/telecom). É o driver mais limpo, porque a distribuição já está
   feita.
2. **O motor orgânico de Pagamentos (+34% a.a.)** *(`DADOS` §3.4/§3.5)* — mesmo tirando a Paytime, Pagamentos
   cresce ~34% ao ano. É o único segmento em aceleração estrutural.
3. **SaaS estável (~20% a.a., sem aquisição)** *(`DADOS` §3.4)* — a linha mais previsível e genuinamente orgânica;
   cria o "grude" que traz Pagamentos por cima (a tese "entrar via SaaS, vender pagamentos").
4. **O *float* como capital liberável** *(`DADOS` §11)* — R$200 mm hoje, ~R$1,0 bi num TPV de R$20 bi, financiável
   com dívida colateralizada barata em vez de equity. **É driver de valor por realocação, não por operação.**
5. **Novas verticais com TPV grande e recente** *(`DADOS` §6.4)* — Aegea (+R$16 bi), Qualicorp (~R$10 bi),
   condomínios (TAM +R$190 bi). O guidance 2027 diz que **50–60% do crescimento** virá das contas recém-assinadas.

### 16.2 As barreiras de entrada (por que é defensável)
- **Integração profunda ao backoffice do cliente** *(Parte VI)* — ERP/billing/conciliação plugados; trocar exige
  refazer integração e migrar tokens de milhões sem quebrar cobranças. **Switching cost logicamente forte, mas não
  provado** (não há NRR divulgado — a lacuna honesta).
- **Acesso/distribuição já conquistado** — dentro de **7/10 telcos, 8/10 utilities, 16/20** maiores recorrentes
  *(`DADOS` §6.3)*. Um concorrente novo teria de deslocar quem já está integrado.
- **Moat regulatório** — a licença **ITP** (via Friday) posiciona a Bemobi *sobre* o Pix Automático em vez de
  contra ele (§14.2).
- **Especialização setorial** *(`DADOS` §1)* — conhecimento das regras de cada vertical; barreira **média**
  (replicável com tempo).

> ⚠ **A honestidade que fortalece a tese:** a barreira é de **acesso**, não de **preço**. O take rate caindo 25%
> em 3 anos *(`DADOS` §6.1)* mostra **pricing power fraco** — um moat de acesso segura o cliente, mas não impede a
> erosão da monetização pelo mix. *Dizer isso no deck antecipa a pergunta da banca.*

### 16.3 As avenidas de crescimento (para onde o valor pode ir)
1. **Aprofundar a carteira (3,8% → mais)** — a maior e mais barata avenida; é a matemática da tese operacional.
2. **B2B2B / PaaS (Paytime)** *(`DADOS` §16)* — vender via parceiros que já têm milhares de PMEs; alavancagem de
   distribuição, mas dilui margem (Paytime ~20% vs. núcleo ~36,8%).
3. **Novas verticais** — condomínios (APSA), saúde (Qualicorp/Hapvida), educação (Vitru/FMU).
4. **Monetização de IA (Grace)** *(Parte III)* — reduz custo de call center e melhora recuperação; **ainda no
   começo**, não quantificado pela empresa.
5. **Realocação de capital** — o *upside* que independe de crescimento: trocar equity ocioso por dívida barata e
   devolver/reempregar a folga. **É a avenida que só um dono de PE percorre.**

---

# PARTE XVII — O DIFERENCIAL: perguntas técnicas para o RI e o management

> **Por que esta parte existe.** Para entrar na conversa com o RI preparado: Estas são as
> perguntas que só quem entendeu a mecânica (Partes XIV–XVI) consegue formular — e cada uma ataca uma lacuna real
> do `DADOS_BMOB3.md` §23. Elas são o seu diferencial: um RI reconhece na hora quem leu a Nota 30 da DFP e quem
> leu só o release. *(As perguntas de dado "puro" — as 3 inconsistências da planilha — estão no `DADOS` §22; estas
> são as técnicas/estratégicas.)*

1. **Take rate:** *"do take rate de 2,4%, quanto é sub-adquirência de cartão (que o Pix comprime) e quanto é
   tarifa de tecnologia/orquestração (que o Pix não comprime)?"* → separa erosão estrutural de mix temporário.
2. **Pix Automático:** *"como a licença ITP monetiza o Pix Automático? Vocês cobram por iniciar/orquestrar a
   recorrência, ou o Pix Automático canibaliza a régua de recorrência atual?"* → o risco R2 vs. a defesa.
3. **Retenção (a lacuna nº 1):** *"qual a retenção líquida de receita (NRR) das contas enterprise? E o churn de
   grandes contas nos últimos 3 anos?"* → o único dado que **provaria** o switching cost.
4. **Concentração:** *"qual o % exato de Claro e Vivo na receita, e qual o prazo e as cláusulas de change-of-control
   dos contratos?"* → dimensiona o risco R3 (o FRE só diz ">10% cada").
5. **Float:** *"o float subiu de 3,3% para 5,1% do TPV — é mudança de patamar (mix Pix + Paytime) ou tendência? E
   por que financiá-lo com equity em vez de uma linha colateralizada?"* → a alavanca III, direto da boca da gestão.
6. **Contingências:** *"qual o cronograma esperado da arbitragem da M4U e da defesa do auto de infração do ágio
   Opera? Há provisão ou escrow previsto?"* → o risco R6, que não está em nenhum release.
7. **Paytime:** *"qual o gatilho e a fórmula das opções de 2029/2031 sobre os 49,9%? Qual a trajetória de margem
   da Paytime rumo aos ~30%?"* → dimensiona a diluição R7.
8. **Capital:** *"com o caixa líquido ajustado em R$114 mm e payout de 100%, qual a política de estrutura de
   capital para financiar o crescimento do capital de giro?"* → a pergunta que **é** a tese.

> **Como usar:** estas 8 + as 3 de dado do `DADOS` §22 + as demais do Roteiro §12.B formam o roteiro de contato com
> o RI (`ri@bemobi.com.br`). Nenhuma é respondível com material público — é isso que as torna valiosas.

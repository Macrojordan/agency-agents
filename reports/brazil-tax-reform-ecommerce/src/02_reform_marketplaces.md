<div class="pagebreak"></div>

# Parte I — Reforma Tributária 101: de Cinco Tributos a um IVA Dual, no Tempo de Criar um Filho

*Leitores fluentes em EC 132/LC 214 podem pular para a Parte II. Para os demais, esta seção é o entendimento mínimo viável para modelar qualquer coisa em consumo/internet no Brasil pelos próximos oito anos.*

## 1.1 O que exatamente está sendo substituído — e por que isso sufocava justamente o comércio on-line

A pilha tributária de consumo vigente no Brasil é um acidente histórico em cinco camadas: **ICMS** (um quase-IVA estadual com 27 legislações diferentes, alíquotas internas de 17-22%, interestaduais de 4/7/12% e uma indústria de regimes especiais), **ISS** (tributo municipal sobre serviços de 2-5% em 5.570 municípios), **PIS e Cofins** (contribuições federais com dois regimes coexistentes — cumulativo a 3,65% e não cumulativo a 9,25% — e jurisprudência espessa o bastante para ter produzido a maior disputa tributária da história mundial, a "tese do século" do ICMS na base de PIS/Cofins) e **IPI** (excise federal sobre a manufatura). Juntos, arrecadam cerca de **R$1,5 trilhão por ano — aproximadamente 13% do PIB** — por mecanismos que tributam exportação, tributam investimento, cascateiam pelas cadeias e mudam na divisa de cada estado.

![Figura 7 — Receita de tributos sobre consumo substituída](figures/fig04_taxes_replaced.png)

*Fonte: contas nacionais e dados da Receita Federal, 2024, nossa compilação*

Três patologias do sistema antigo pesam desproporcionalmente sobre o e-commerce:

- **ICMS Substituição Tributária (ST).** Em dezenas de categorias (beleza, eletrônicos, autopeças, bebidas), o estado cobra o ICMS *antecipadamente* do fabricante/importador sobre um preço de varejo presumido (a margem MVA). Sellers on-line — cujos preços realizados costumam ficar abaixo da margem presumida — sistematicamente pagam a mais e depois brigam por ressarcimento. A ST também é a razão pela qual, em muitos casos, o tratamento fiscal da categoria, e não a logística, ditou o sortimento dos sellers.
- **DIFAL e o labirinto interestadual.** Como o e-commerce cruza divisas estaduais por padrão, toda venda B2C interestadual dispara o cálculo do diferencial de alíquota (DIFAL) devido ao estado de destino, com inscrições, guias e prazos próprios — multiplicados por até 27 estados. É a maior queixa de compliance dos sellers de médio porte.
- **A guerra fiscal.** Estados disputam centros de distribuição com créditos presumidos e diferimentos de ICMS (FUNDAP e benefícios de importação no Espírito Santo, TTDs de Santa Catarina, regimes de e-commerce de Minas Gerais). Resultado: uma geografia de armazéns que otimiza imposto, não prazo de entrega — e uma vantagem de custo acessível apenas a quem tem porte para negociá-la.

O peso agregado do sistema é bem documentado: ~1.501 horas/ano de compliance para uma empresa média (Figura 1), um estoque estimado de **mais de R$5 trilhões em litígios tributários (~75% do PIB)** e uma perda de eficiência que as estimativas correntes (Ministério da Fazenda, estudos acadêmicos) colocam entre **+4% e +12% do PIB de longo prazo** quando a reforma amadurecer. Seja qual for o número verdadeiro, a direção é incontroversa — e é exatamente por isso que a reforma passou depois de 30 anos de tentativas fracassadas.

## 1.2 O que entra no lugar: CBS + IBS + IS, e as características de desenho que importam

A Emenda Constitucional **EC 132/2023** (dezembro de 2023) e sua primeira regulamentação, a **Lei Complementar 214/2025** (janeiro de 2025), criam um IVA dual de manual:

![Figura 8 — De cinco tributos sobrepostos a um IVA dual + seletivo](figures/fig08_old_vs_new.png)

*Fonte: EC 132/2023, LC 214/2025, nossa ilustração*

- **CBS** (Contribuição sobre Bens e Serviços): a perna *federal*, substituindo PIS, Cofins e (na prática) o IPI. Alíquota de referência estimada hoje em torno de **9,3%**.
- **IBS** (Imposto sobre Bens e Serviços): a perna *estadual + municipal*, substituindo ICMS e ISS, administrada por um **Comitê Gestor nacional (CGIBS)** criado em definitivo pela **LC 227/2026** (sancionada em 13 de janeiro de 2026, junto com as regras do contencioso administrativo do IBS e da distribuição da arrecadação). Alíquota de referência estimada hoje em torno de **18,7%**.
- **IS** (Imposto Seletivo): excise federal sobre bens/serviços prejudiciais à saúde ou ao meio ambiente (tabaco, álcool, bebidas açucaradas, mineração, apostas…), a partir de 2027.

Alíquota de referência combinada: a estimativa técnica do Ministério da Fazenda em 2024 era de **26,5%** (IBS 17,7% + CBS 8,8%); estimativas mais recentes orbitam **~28%**, refletindo as exceções adicionadas no Congresso. De um jeito ou de outro, o Brasil aterrissa no **topo do ranking mundial de IVA** (Figura 3) — com uma "trava de revisão" constitucional que obriga propostas de redução caso a carga supere o patamar de 2024 quando medida em 2031.

As características de desenho — mais do que a alíquota — são o que reconfigura o comércio:

1. **Crédito de insumo integral, imediato e financeiro.** Tudo que uma empresa compra com IBS/CBS destacado gera crédito (exceção principal: itens de uso pessoal). O crédito é vinculado ao *imposto efetivamente recolhido* — e é isso que faz do split payment (abaixo) a pedra angular do sistema.
2. **Princípio do destino.** A receita pertence a onde está o *comprador*, não onde estão o vendedor ou o armazém. Combinado a regras nacionais uniformes, mata a razão de ser da guerra fiscal — e do CD alocado por imposto.
3. **Imposto "por fora", visível em cada nota.** Preço e tributo se separam; os documentos fiscais eletrônicos (NF-e/NFC-e/NFS-e) carregam campos próprios de IBS/CBS — obrigatórios nos leiautes desde **janeiro de 2026** (NT 2025.002 e sucessoras).
4. **Split payment.** Na liquidação financeira, o arranjo de pagamento pode segregar a fatia do imposto e remetê-la diretamente — ver Seção 1.4.
5. **Regimes diferenciados.** Alíquota zero na cesta básica nacional; **redução de 60%** para saúde, educação, medicamentos, insumos agropecuários etc.; **redução de 30%** para profissões regulamentadas; regimes específicos para combustíveis, serviços financeiros, imóveis, hotelaria; **cashback** de CBS (100%) e IBS (mínimo de 20%) em contas de luz, água e gás para famílias do CadÚnico; a figura do **"nanoempreendedor"** (pessoas físicas abaixo de R$40,5 mil/ano não são contribuintes de IBS/CBS); e a continuidade do Simples Nacional e da Zona Franca de Manaus com mecânicas adaptadas.

## 1.3 O cronograma: uma migração ao vivo de oito anos com três penhascos

A transição (Figura 2) é deliberadamente gradual, mas não é suave — tem três degraus discretos que importam para a modelagem:

**Figura 9 — Cola da transição para fins de modelagem**

| Ano | O que muda | Por que importa para o e-commerce |
|---|---|---|
| **2026** (agora) | "Alíquotas-teste" de CBS 0,9% + IBS 0,1%; valores destacados em toda nota eletrônica (recolhimento dispensado para quem cumpre as obrigações acessórias); compensável com PIS/Cofins | Obriga todo seller, plataforma e ERP a *rodar a nova matemática em produção* — o ano de homologação de facto da camada de software |
| **2027** | **Penhasco nº 1.** CBS em alíquota cheia; PIS/Cofins extintos; IPI zerado (exceto ZFM); IS estreia; **split payment entra em operação (opt-in, Pix/boleto primeiro)**; opções pelo Simples híbrido (feitas em set-26) entram em vigor | A perna federal (~9,3%) vira da noite para o dia; serviços e tarifas de plataforma sentem primeiro; o float começa a drenar |
| **2029-2032** | **Penhasco nº 2 (uma rampa).** ICMS/ISS encolhem 10% ao ano (para 90/80/70/60% do atual), IBS sobe proporcionalmente; benefícios da guerra fiscal derretem no mesmo ritmo (fundo de compensação paga benefícios certificados) | O desmonte de interestadual/ST/incentivos — reotimização de CDs, repricing de categorias de ST, dinâmica de crédito B2B dominam |
| **2033** | **Penhasco nº 3.** ICMS e ISS extintos; IBS em alíquota cheia; princípio do destino completo | Regime permanente: IVA dual de ~28%, o sistema de arrecadação mais digitalizado do mundo |

*Fonte: EC 132/2023, LC 214/2025, orientações da Receita Federal para 2026, nossa estruturação*

![Figura 10 — Os incentivos da guerra fiscal somem junto com o próprio ICMS](figures/fig16_fiscal_war.png)

*Fonte: EC 132/2023 (regras de transição), nossa ilustração*

Uma sutileza que vale destacar: **2026 não é "nada acontecendo".** O ano-teste obriga cálculo e destaque corretos de IBS/CBS em cada documento, com a dispensa de recolhimento condicionada ao compliance. O fisco está, na prática, rodando um teste de integração nacional — e construindo, transação a transação, o mapa mais granular de comportamento de sellers que o Brasil já teve. A assimetria de enforcement de 2027 em diante começa com os dados coletados em 2026.

## 1.4 Split payment: a mudança mais consequente no sistema de pagamentos desde o Pix

A LC 214/2025 (arts. 31 e seguintes) introduz o **split payment**: na liquidação, o prestador de serviços de pagamento segrega o valor de IBS/CBS indicado no documento fiscal da transação e o remete diretamente ao fisco, com o seller recebendo o líquido. As orientações da Receita Federal e o regulamento de 2026 confirmam **início em 2027, opt-in e faseado**: inicialmente via Pix, boleto e transferências; cartões e demais arranjos em fases seguintes (~2030-31 em nosso cenário-base); três modalidades de operação ("inteligente" — conciliada com a nota em tempo real, "simplificada" — percentual fixo com ajuste posterior, e recolhimento manual pelo comprador no B2B).

Três propriedades fazem do split payment o centro de gravidade da reforma:

- **Fecha o ciclo da fraude de crédito.** O crédito do comprador passa a depender do imposto *efetivamente recolhido* — o split payment é como o seller garante que suas notas geram créditos utilizáveis, o que significa que **compradores B2B vão exigir fornecedores habilitados no split**. O "opt-in" é juridicamente verdadeiro e comercialmente enganoso: a mecânica do crédito torna a adoção autoexecutável cadeia acima.
- **Elimina o float** (Figura 4). Hoje o seller recebe o preço cheio e recolhe os tributos por volta do dia 20-25 do mês seguinte — em média **~38 dias de float sobre ~28% do tíquete**. O split payment leva isso a ~zero nos trilhos cobertos. Quantificamos o choque de capital de giro no nível do seller na Parte III.
- **Atravessa a pilha do marketplace.** Em transações de marketplace, a regulamentação contempla splits multipartes — fatia do imposto, comissão da plataforma, tarifas de subadquirência e líquido do seller, todos separados na liquidação. A entidade operacionalmente posicionada para orquestrar isso é a plataforma/PSP, não o seller. Essa é a fundação técnica da tese de plataforma-como-infraestrutura-tributária que atravessa este relatório.

<div class="pagebreak"></div>

# Parte II — Por Que os Marketplaces Estão no Epicentro

## 2.1 Rota de colisão: um mercado de R$380 bi construído em parte sobre as costuras do sistema antigo

O e-commerce brasileiro fechou 2025 em cerca de **R$380 bi de GMV (+15% a/a)**, tendo composto ~23% ao ano desde 2019. Marketplaces intermedeiam cerca de 75-80% disso. O Mercado Livre lidera com ~47% do GMV entre os players domésticos (~36% incluindo as plataformas cross-border), seguido de Shopee (~14%), Amazon (~10%), Magalu (~9%), Shein (~5%) e uma cauda longa que inclui Casas Bahia, Americanas e o TikTok Shop, entrante de maio de 2025.

![Figura 11 — GMV do e-commerce Brasil, 2019-2028E](figures/fig05_ecommerce_gmv.png)

*Fonte: compilações ABComm/Conversion/NeoFeed, nossas estimativas para 2026-28*

![Figura 12 — Participação no GMV por plataforma, 2025E](figures/fig06_market_share.png)

*Fonte: estimativas de BTG Pactual e Conversion conforme imprensa, nossa triangulação — tratar como aproximado*

É impossível entender o impacto da reforma sem reconhecer um fato desconfortável: **parte da vantagem de preço on-line de que o consumidor brasileiro desfrutou na última década tinha formato de imposto.** Quatro costuras do sistema antigo desaguavam direto na economia dos marketplaces:

1. **Arbitragem de regime na cauda longa.** Uma grande parcela dos sellers opera no Simples/MEI (estimamos ~80% dos sellers ativos, embora só ~35% do GMV 3P; Figura 15 na Parte III), pagando alíquotas efetivas de consumo bem abaixo do regime regular — economicamente racional, legalmente desejado, mas também a fundação para a *subdeclaração* disseminada e para o *fracionamento de CNPJs* que prosperaram onde fiscalizar era difícil.
2. **Informalidade pura.** Sellers não registrados (contas em CPF, sem nota) historicamente responderam por uma fatia relevante do GMV de cauda longa em categorias como acessórios de celular, cosméticos e vestuário — as estimativas variam muito; as plataformas vêm apertando desde 2023-24, mas o enforcement era *escolha da plataforma*, não obrigação.
3. **De-minimis do cross-border.** Até meados de 2024, encomendas abaixo de US$50 entravam praticamente sem imposto, alimentando o salto de share de ~6%→~20% de Shein/Shopee/AliExpress. A "taxa das blusinhas" de agosto de 2024 (20% de imposto de importação + 17% de ICMS) comprimiu mas não fechou o gap — e, notavelmente, as plataformas asiáticas seguiram crescendo através dele.
4. **Logística otimizada por imposto.** Benefícios de importação (ES, SC) e regimes de ST/diferimento (MG e outros) subsidiavam as malhas de CDs tanto dos grandes players quanto dos sellers importadores.

![Figura 13 — Participação das plataformas cross-border no e-commerce brasileiro](figures/fig22_crossborder.png)

*Fonte: Conversion, NeoFeed, divulgações de companhias, nossas estimativas*

A reforma fecha sistematicamente as costuras 2, 3 e 4, e reprecifica a costura 1. Por isso chamamos esse processo de grande *replatforming*: a linha de base competitiva do varejo on-line no Brasil está sendo zerada por lei, em cronograma publicado.

## 2.2 A plataforma passa a integrar juridicamente a cadeia tributária (LC 214 arts. 22+, LC 227/2026)

A novidade conceitual da LC 214/2025 para o nosso setor é definir a **plataforma digital** como ator tributário. Uma plataforma está no escopo quando intermedeia vendas não presenciais **e controla ao menos um elemento essencial da operação** — cobrança/pagamento, termos e condições, ou entrega. (Veículos puramente publicitários e comparadores de preço ficam fora.) Uma vez no escopo, a plataforma tem duas frentes de responsabilidade:

![Figura 14 — Árvore de decisão da responsabilidade da plataforma](figures/fig10_liability_tree.png)

*Fonte: LC 214/2025 arts. 22 e seguintes, ajustes da LC 227/2026, nossa ilustração*

- **Substituta dos fornecedores estrangeiros.** Em vendas cross-border intermediadas pela plataforma, a própria plataforma responde pelo IBS/CBS — ponto final. Isso formaliza e estende a lógica do Remessa Conforme: o marketplace é o agente tributário do importador, e "o seller está em Shenzhen" deixa de ser um problema de cobrança para o fisco brasileiro.
- **Solidariamente responsável por sellers nacionais não conformes.** Se um seller nacional deixa de emitir o documento fiscal ou não é contribuinte registrado quando deveria, a plataforma responde pelo IBS/CBS não pago. **A LC 227/2026 refinou a redação** para ancorar a exposição da plataforma ao compliance documental do seller — um alívio frente a leituras mais amplas do texto original, mas a consequência comercial permanece: *seller sem nota limpa agora é passivo contingente no balanço da plataforma.*

Somem-se as **obrigações de reporte** da plataforma (dados por operação ao fisco, inclusive em transações pelas quais não responde) e seu papel central na **orquestração do split payment**, e o resultado é uma reatribuição estrutural: **o marketplace deixa de ser intermediário neutro e vira infraestrutura tributária corresponsável.** Internacionalmente, isso rima com o pacote DAC7/IVA do e-commerce na UE e com as leis de marketplace facilitator dos EUA — mas a versão brasileira é mais musculosa, porque acopla responsabilidade à captura em tempo real na liquidação.

## 2.3 Consequências de primeira ordem para a operação dos marketplaces

Vemos cinco consequências operacionais diretas, todas começando antes de 2027:

1. **O onboarding endurece.** Venda em CPF acima do limite nano, CNPJs faltantes e anúncios sem nota migram de "alavanca de crescimento" para "risco não segurável". Esperem KYC documental em escala de e-commerce: situação de regime, capacidade de emissão de nota e habilitação no split payment como pré-requisitos de listagem.
2. **A plataforma precisa ler regimes tributários.** Crédito do IVA sobre comissões (Parte IV), mecânica do split e responsabilidade variam com o regime do seller (regular / híbrido / Simples / MEI / nano). A inteligência de regime do seller vira dataset central da plataforma — e fosso competitivo de quem modelá-la melhor.
3. **Serviços fiscais viram produto.** Emissão de nota, assessoria de regime, conciliação do split, gestão de créditos: as plataformas podem construir/comprar isso (aprofundando lock-in e adicionando ARPU) ou empurrar sellers para softwares de terceiros (alimentando o ecossistema da Parte V). As grandes farão as duas coisas.
4. **O mix de categorias passa por novo screening.** Categorias cuja economia de cauda longa dependia de informalidade ou de esquisitices de ST (acessórios, revenda de cosméticos, eletrônicos de mercado cinza) entram em revisão de GMV em risco; categorias que ganham com a mecânica de crédito (tudo que é B2B-adjacente: MRO, escritório, material de construção) recebem investimento.
5. **Compliance vira arma competitiva.** Quando a responsabilidade é simétrica entre plataformas, o diferencial é quem mantém *mais* cauda longa viva com *menos* fricção — um problema de dados/software/fintech. Escala vence.

As duas próximas partes percorrem a mecânica financeira de cada lado da plataforma: primeiro os sellers (Parte III), depois as próprias plataformas (Parte IV).

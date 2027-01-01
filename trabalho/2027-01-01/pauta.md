# Pauta da série: Split payment em partes (01/01/2027)

## Origem e decisão
- Origem: **primeira ideia de `pauta/ideias.md`** (prioridade sobre `pauta/temas.md`): "Refazer o Split payment no
  padrão novo (explicação completa, em parte 1/2/3 se o analista decidir), DEPOIS que as 4 partes do Crédito forem
  postadas." As 4 partes do Crédito (ep06 a ep09) já estão como rascunho no Metricool, a última para 01/01 18:00.
  Então **a parte 1 do split é produzida hoje e agendada a partir de 02/01/2027**, uma parte por dia.
- O ep05 antigo (`episodios/ep05-split-payment.json`, pasta `trabalho/2026-12-29/`) teve o rascunho apagado pelo
  Joaquim em 31/12/2026. Serve só de base: o `fatos.md` dele (26 fatos, pesquisa de 29/12/2026) já tem muita coisa
  conferida (definição, meios de pagamento, fase 1, crédito, caixa, cronograma). O pesquisador reaproveita e completa
  o que falta, principalmente **para quem vale** (regime regular, Simples híbrido, Simples no DAS, MEI), que o ep05
  deixou de fora de propósito e agora é obrigatório.
- Não tem roteiro pronto: o roteirista escreve roteiros novos (o ep05 não é reaproveitado como roteiro).
- A linha de `pauta/ideias.md` **não foi apagada** (isso é do publicador, quando a parte 1 for agendada).
- Proposta: **4 partes** (o analista fecha a divisão depois da pesquisa; pode juntar 3 e 4 se couber, ou abrir uma 5ª).

| parte | nº | slug sugerido | arquivo | selo sugerido |
|---|---|---|---|---|
| 1 | 10 | `ep10-split-parte1` | `episodios/ep10-split-parte1.json` | SPLIT · PARTE 1 |
| 2 | 11 | `ep11-split-parte2` | `episodios/ep11-split-parte2.json` | SPLIT · PARTE 2 |
| 3 | 12 | `ep12-split-parte3` | `episodios/ep12-split-parte3.json` | SPLIT · PARTE 3 |
| 4 | 13 | `ep13-split-parte4` | `episodios/ep13-split-parte4.json` | SPLIT · PARTE 4 |

Hoje sai a **parte 1**. As partes 2, 3 e 4 foram colocadas no topo dos `[ ]` de `pauta/temas.md`. Cada parte diz
"PARTE N" na tela e na capa e termina chamando a próxima (`cta` com `proximo`).

## Público
Pequeno empresário e quem trabalha com fiscal/contabilidade. Já ouviu "split payment" e "imposto no Pix" nas redes,
não sabe se isso já vale, se vale pra empresa dele (Simples? MEI?), o que acontece com o dinheiro quando o cliente paga
nem o que isso tem a ver com o crédito que viu na série anterior.

---

## MAPA COMPLETO DO ASSUNTO
Tudo o que alguém da área precisa saber para não errar com o split payment. Cada item diz em que parte entra (ou em que
episódio próprio, quando é assunto vizinho). Referências "ep05 fato N" = `trabalho/2026-12-29/fatos.md`; "créd. fato N"
= `trabalho/2026-12-30-credito/fatos.md`. Nada aqui é número ou data para o roteiro: tudo passa pelo pesquisador.

### A. O que é → parte 1
- A1. Split = "dividir". Na liquidação financeira do pagamento, o banco/instituição de pagamento separa a parte do IBS
  e da CBS e manda pro governo (CBS pra Receita Federal, IBS pro Comitê Gestor). O vendedor recebe o valor líquido.
  (ep05 fatos 1, 2, 3)
- A2. Quem separa é quem processa o pagamento (banco, instituição de pagamento), não a empresa. (ep05 fato 2)
- A3. É uma das formas de quitar o IBS/CBS, ao lado de: compensação com créditos, pagamento pelo próprio contribuinte
  (guia), recolhimento pelo adquirente e pagamento por responsável. (ep05 fato 1) → cita na P1, detalha na P3.
- A4. Só IBS e CBS. ICMS e ISS continuam na transição e não passam pelo split. (ep05 fato 4)
- A5. Não é imposto novo, nem "imposto sobre o Pix": é o mesmo IBS/CBS da venda, quitado em outro momento e por outro
  caminho. (ep05 fato 7) Combate a fake news mais comum sobre o tema.
- A6. O valor separado é o IBS/CBS da nota, menos o que já tiver sido quitado de outro jeito; não é "sempre o imposto
  inteiro". (ep05 fato 5) → P3 (detalhe do procedimento padrão); na P1 basta "a parte do IBS e da CBS da nota".
- A7. Venda parcelada: separação proporcional em cada parcela; a empresa segue responsável por saldo que faltar.
  (ep05 fato 6) → P4 (caixa).
- A8. Separação a mais volta ao vendedor (prazo da lei). (ep05 fato 20) → legenda da P3 ou P4, no máximo.
- A9. O pagamento precisa estar ligado à nota fiscal (como o banco sabe qual imposto separar? identificação do
  documento fiscal no boleto/Pix/TED). **Pesquisador confirmar** no Manual de Operações → P2 ou P4 (o que a empresa
  precisa fazer na emissão da nota e da cobrança).

### B. Por que existe → parte 1 (1 frase) e parte 3 (detalhe)
- B1. Reduzir sonegação, inadimplência e fraude ("fechar brechas para o mau pagador"), segundo o governo.
  (ep05 fato 16) Sempre atribuído: "a ideia é", "segundo o governo".
- B2. Ligar o crédito de quem compra ao imposto efetivamente pago (base na Constituição). (ep05 fatos 12, 13) → P3.
- B3. Argumento do governo de que menos sonegação permite alíquota menor: só atribuído, nunca promessa. (ep05 fato 16)

### C. Em quais pagamentos → parte 2
- C1. Lista do regulamento: boleto, Pix (dinâmico, automático, estático, chave/conta), TED, TEF, cartão de crédito,
  débito e pré-pago, voucher e outros. (ep05 fato 8)
- C2. **Fase 1**: só entre empresas (fornecedor e comprador com CNPJ), comprador do regime regular, procedimento
  padrão, **facultativa**, e só boleto, Pix, TED e TEF. (ep05 fatos 9, 10)
- C3. Fora da fase 1: cartões, vouchers/benefícios, Pix via Open Finance, procedimento simplificado, venda para
  consumidor/pessoa física. Cartão **não** está fora para sempre: fica para etapa posterior. (ep05 fatos 8, 10)
- C4. "Facultativa ao originador da transação": **quem decide usar o split na fase 1?** (o pagador? o vendedor ao
  emitir a cobrança?) **Pesquisador confirmar** em linguagem simples. → P2
- C5. Quando chegar o varejo (venda para quem não é contribuinte), o split deve entrar ao mesmo tempo nos principais
  meios do varejo. Sem data. (ep05 fato 11) → P4
- C6. Reconferir o escopo na **versão 1.1.0 do Manual de Operações** (21/12/2026), que o ep05 não conseguiu abrir.

### D. PARA QUEM VALE (o centro do padrão novo) → parte 2
Olhar os **dois lados** da venda: quem vende (de quem o imposto é separado) e quem compra (quem paga e quem toma
crédito). Tudo abaixo é pergunta para o pesquisador, com artigo; nada de presumir.
- D1. **Vendedor do regime regular** (lucro real, presumido, arbitrado): é o caso principal; IBS/CBS da nota separado
  no pagamento, recebe líquido.
- D2. **Vendedor do Simples "híbrido"** (recolhe IBS/CBS por fora, resto no DAS): o split se aplica como no regime
  regular? **Confirmar.**
- D3. **Vendedor do Simples no DAS**: o IBS/CBS dele vai dentro do DAS. Existe split para ele? Se existe, como (parte
  do DAS separada no pagamento? percentual? só em fase futura?). **Confirmar** na LC 214/2025, LC 123/2006 alterada e
  resoluções do CGSN. Não dizer nada que não tenha fonte.
- D4. **Vendedor MEI**: imprensa diz que MEI fica fora do split; o ep05 não achou fonte oficial (ep05, "NÃO USAR").
  **Confirmar com fonte oficial** ou o roteiro diz só o que a fonte permitir.
- D5. **Comprador do regime regular e do Simples híbrido**: na fase 1 o comprador precisa ser do regime regular
  (ep05 fato 9). O híbrido conta como "regime regular" para isso? **Confirmar.** Com split no procedimento padrão,
  o crédito do comprador corresponde ao valor recolhido. (ep05 fato 13)
- D6. **Comprador do Simples no DAS, MEI e consumidor final**: não tomam crédito (série Crédito, parte 1). Na fase 1
  não entram como compradores no split. Para eles o efeito prático é outro (quando o varejo entrar, quem paga não muda
  nada no bolso: o preço é o mesmo). **Confirmar** a frase com fonte antes de usar.
- D7. Quadro-resumo para a tela: "VENDE" x "COMPRA" por regime, com o que o pesquisador confirmar (verde = vale,
  terracota = não vale na fase 1, cinza = ainda sem regra/sem data).

### E. As modalidades e a ligação com o crédito → parte 3
- E1. **Procedimento padrão**: o banco consulta a plataforma e separa o IBS/CBS da nota menos o que já foi quitado.
  Dá ao comprador do regime regular crédito do valor recolhido. (ep05 fatos 5, 13)
- E2. **Procedimento simplificado** (percentual fixo): para quais operações/contribuintes vale (**confirmar**; a lei
  liga ao varejo/consumidor?) e **não gera crédito** ao comprador do regime regular. (ep05 fato 14)
- E3. **Recolhimento pelo adquirente**: o próprio comprador recolhe o IBS/CBS da compra, em vez do split. O Comunicado
  RFB/CGIBS de 24/12/2026 recomenda usá-lo, para quem vai se creditar, até o split estar disponível. (ep05 fato 23;
  créd. fato 49) Explicar em linguagem simples e **confirmar** como funciona e se é opcional.
- E4. "Split inteligente / super inteligente" são nomes de mercado/de etapa: **confirmar** se aparecem em fonte
  oficial; se não, no máximo "o mercado chama de...".
- E5. Regra do art. 48: enquanto nem split nem recolhimento pelo adquirente estiverem implantados, o crédito fica
  condicionado ao destaque correto na nota; ponto em aberto (STF, proposta de lei complementar). Só no formato seguro
  já usado na série Crédito: "a regra liga o teu crédito ao imposto pago na compra; é pra isso que existem o split e o
  recolhimento pelo próprio comprador". (ep05 fatos 14, 26; créd. fatos 49, 58) Reconferir novidade depois de 30/12.
- E6. Ponte com a série Crédito (parte 4: "imposto pago"): citar em 1 frase, sem repetir.

### F. Efeito no caixa → parte 1 (ideia geral) e parte 4 (prático)
- F1. Hoje: a empresa recebe o valor cheio e paga o IBS/CBS depois, pela guia, no prazo da apuração. (ep05 fato 18)
- F2. Com split: o IBS/CBS sai no dia da liquidação; não fica mais no caixa até a guia. Quem usa esse dinheiro como
  capital de giro precisa se planejar. O imposto é o mesmo: muda o MOMENTO. (ep05 fatos 17, 19)
- F3. Só nas vendas que passarem pelo split (fase 1: opcional, só entre empresas). (ep05 fato 19a)
- F4. Parcelado: separação por parcela. (ep05 fato 6)
- F5. Sobra de crédito / devolução em dinheiro: episódio próprio ("Ressarcimento de créditos"); só citar o nome.

### G. Cronograma (situação a reconferir no dia) → parte 4
- G1. Testes técnicos entre bancos e a Plataforma do Split começaram em outubro de 2026, sem transação definitiva.
  (ep05 fato 22)
- G2. Em 24/12/2026 o split ainda não estava disponível (Comunicado Conjunto recomenda o recolhimento pelo adquirente
  até lá). (ep05 fato 23)
- G3. Nenhuma lei, decreto ou ato fixa data de início nem de obrigatoriedade; implementação gradual, em no mínimo duas
  etapas, por ato conjunto RFB/CGIBS. (ep05 fatos 9, 21)
- G4. Previsão da Receita à imprensa (não é ato oficial): fase 1 no 2º semestre de 2027, gradual e facultativa, entre
  empresas; sem data de obrigatoriedade; "não é correto" dizer que ficou para 2028. (ep05 fato 24) Regra do ep05: no
  vídeo, sem mês nem semestre, a não ser que o pesquisador ache ato oficial novo.
- G5. Varejo/consumidor: depois, com entrada simultânea nos principais meios; sem data. (ep05 fato 11)
- G6. Não confundir com o começo da cobrança da CBS em 2027 (data ligada a acordo no STF; a série usa só "em 2027").
  Nunca na mesma cena que qualquer data do split. (ep05 fato 25)
- G7. **Pesquisador: buscar novidade de 29/12/2026 em diante** (ato conjunto com cronograma, Manual 1.1.0, comunicados
  da RFB/CGIBS, proposta de lei complementar anunciada em nov/2026).

### H. O que a empresa faz agora → parte 4
- H1. Revisar fluxo de caixa e capital de giro pensando nas vendas para outras empresas. (F2)
- H2. Nota fiscal com IBS/CBS destacados certo (é dela que sai o valor separado e o crédito do comprador). (A6, E1)
- H3. Cobrança (boleto/Pix) ligada à nota: o que o sistema/ERP e o banco precisam ter. **Confirmar** (A9).
- H4. Quem compra e vai tomar crédito: conversar com o contador sobre o recolhimento pelo adquirente enquanto o split
  não chega. (E3) Sem aconselhar além do que a fonte diz.
- H5. Não cair em fake news: não é imposto sobre o Pix, não taxa pessoa física, não está valendo ainda. (A5, G2)

### I. Assuntos vizinhos (episódio próprio; citar no máximo o nome)
- Escolha DAS x híbrido → "Simples Nacional: continuar no DAS ou pagar IBS/CBS por fora".
- MEI em geral → "MEI na reforma".
- Nota fiscal nova, campos de IBS/CBS → "A nota fiscal nova: os campos de IBS e CBS".
- Sobra de crédito → "Ressarcimento de créditos".
- Transição 2027/2028 e alíquotas de teste → ep03 (não repetir).
- Sugestão (sem tema na pauta): "Recolhimento pelo adquirente: o comprador pagando o imposto do fornecedor", se a
  pesquisa mostrar que é assunto grande demais para 1 ideia da parte 3. Quem decide é o analista.

---

## PARTE 1 (ep10) — HOJE: O que é o split payment (e por que mexe no teu caixa)
**Pergunta que o vídeo responde:** quando o cliente paga, o IBS e a CBS ainda passam pela conta da empresa ou já saem
separados no caminho?

**3 ângulos de gancho**
1. "Teu cliente vai pagar, e o IBS e a CBS nem vão passar pela tua conta." (curiosidade)
2. "Não, isso não é imposto sobre o Pix. Mas mexe com o teu caixa." (quebra a fake news e cria medo de perder o
   controle do caixa)
3. "Sabe o imposto que fica no teu caixa até o dia da guia? Com o split, ele sai na hora." (medo de perder capital de
   giro; obrigatoriamente com "quando o split estiver valendo", sem data)

**Ideias centrais (máx. 3)**
1. **O que é** (A1, A2): na hora em que o pagamento é liquidado, o banco separa o IBS e a CBS da nota e manda pro
   governo; a empresa recebe o valor sem esse imposto. Exemplo só com valores redondos e selo EXEMPLO, sem percentual
   (o ep05 fato "Exemplo com valores" tem um modelo já conferido).
2. **O que NÃO é** (A4, A5): não é imposto novo nem imposto sobre o Pix; é o mesmo IBS/CBS da venda, quitado em outro
   momento. E só IBS e CBS: ICMS e ISS não passam por ele. Por que existe, em 1 frase atribuída (B1).
3. **O que muda no caixa** (F1 a F3): hoje o imposto fica no caixa até a guia; com o split, sai no pagamento. O imposto
   é o mesmo, muda o momento. Ressalva obrigatória: só nas vendas que passarem pelo split, e ele ainda não começou
   (quem, quando e em que pagamento é a parte 2 e a parte 4).

**Visual sugerido:** pagamento chegando e se dividindo em dois caminhos: "IBS E CBS → GOVERNO" (terracota) e
"O RESTO → SUA EMPRESA" (verde). Carimbo "NÃO É IMPOSTO NO PIX" (vermelho riscando a fake news). Capi `susto` ou
`duvida` no gancho, `apontando` na divisão, `errado` na fake news, `real`/`prazo` no caixa, `atencao` na ressalva.

**Ligação com a parte 2:** "Mas vale pra tua empresa? Simples, MEI, Pix, cartão... Isso é a parte 2."
(`proximo`: "PARTE 2: PRA QUEM VALE")

**O pesquisador precisa confirmar (parte 1)**
- Reaproveitar ep05 fatos 1 a 7, 12, 16 a 19 e o exemplo com valores; reconferir se algo mudou depois de 29/12/2026.
- Frase segura sobre "ainda não começou" para a ressalva da ideia 3 (ep05 fatos 21 a 23), sem data.

---

## PARTE 2 (ep11): Pra quem vale e em que pagamento
**Pergunta:** o split vale para a minha empresa, nas minhas vendas, em qualquer forma de pagamento?

**3 ganchos**
1. "Tá no Simples ou é MEI? O split é igual pra você?" (depende do que o pesquisador confirmar em D3/D4)
2. "Pix e boleto entram. E o cartão?"
3. "Vendeu pra consumidor? No começo, o split nem passa por aí."

**Ideias centrais (máx. 3)**
1. **Fase 1: só entre empresas e opcional** (C2, C4): fornecedor e comprador com CNPJ, comprador do regime regular;
   quem escolhe usar.
2. **Em que pagamento** (C1 a C3): boleto, Pix, TED e TEF na fase 1; cartão, voucher e venda ao consumidor ficam para
   depois (não "nunca").
3. **Quadro por regime** (D1 a D7): vendedor e comprador do regime regular, do Simples híbrido, do Simples no DAS e
   MEI, cada um com o que a fonte confirmar.

**Ligação com a parte 3:** "E o que o split tem a ver com o teu crédito? Parte 3." (`proximo`: "PARTE 3: SPLIT E
CRÉDITO")

**O pesquisador precisa confirmar (parte 2):** C4, C6, D2, D3, D4, D5, D6, A9 (todos com artigo/fonte oficial).
Se D3 ou D4 não tiverem resposta oficial, dizer isso claramente em `fatos.md` para o analista decidir o texto.

---

## PARTE 3 (ep12): Split e crédito (e as outras formas de pagar o imposto)
**Pergunta:** por que o split importa para quem toma crédito, e o que existe além dele?

**3 ganchos**
1. "Teu fornecedor não pagou o imposto. E o teu crédito?"
2. "Tem jeito de o comprador pagar o imposto do fornecedor. Sabia?"
3. "Split 'padrão' e 'simplificado': um dá crédito, o outro não."

**Ideias centrais (máx. 3)**
1. **Por que o split liga ao crédito** (B2, E1): com o procedimento padrão, o comprador do regime regular/híbrido toma
   crédito do imposto recolhido. Ponte de 1 frase com a série Crédito parte 4.
2. **Padrão x simplificado** (E2): o simplificado não dá crédito ao comprador do regime regular; para quem ele vale.
3. **Recolhimento pelo adquirente e o ponto em aberto** (E3, E5): a outra porta enquanto o split não chega; art. 48 só
   no formato seguro.

**Ligação com a parte 4:** "Tá, mas quando isso começa e o que eu faço agora? Parte 4." (`proximo`: "PARTE 4: QUANDO
COMEÇA")

**O pesquisador precisa confirmar (parte 3):** E2, E3, E4; reconferir E5 (novidade no art. 48, STF, lei complementar).

---

## PARTE 4 (ep13): Quando começa e o que fazer agora (fecha a série)
**Pergunta:** o split já está valendo, quando vai ser obrigatório e o que a minha empresa precisa fazer desde já?

**3 ganchos**
1. "O split já começou? Não. E não tem data pra ser obrigatório."
2. "Split payment: a data que todo mundo fala não existe. Ainda."
3. "Três coisas pra fazer antes de o split chegar no teu caixa."

**Ideias centrais (máx. 3)**
1. **Onde estamos** (G1 a G4, G7): testes, ainda não disponível, começo gradual e opcional entre empresas, sem data
   de obrigatoriedade; varejo depois (G5). Datas só no formato que o pesquisador/analista liberar.
2. **O caixa na prática** (F2 a F4, A7): vendas a prazo e parceladas, capital de giro, preço e prazo.
3. **Checklist** (H1 a H5): caixa, nota certa, cobrança ligada à nota, conversa sobre recolhimento pelo adquirente,
   não cair em fake news.

**Fechamento da série:** recapitular em 1 linha ("o que é, pra quem vale, o crédito, quando começa") e citar episódios
vizinhos sem prometer data.

**O pesquisador precisa confirmar (parte 4):** G4, G7, A9/H3 e qualquer ato ou comunicado novo; reconferir no dia da
produção dessa parte, porque o cronograma pode mudar entre hoje e a publicação.

---

## O que NÃO falar em nenhuma parte (regras herdadas do ep05 e da série Crédito)
- Data de início ou de obrigatoriedade do split sem ato oficial ("janeiro", "março", "julho", "2º semestre", "2028").
- "O split já está valendo" / "todo Pix vai ter imposto separado" / "imposto sobre o Pix" / "o Pix vai ser taxado".
- "Todo imposto sai separado" (ICMS e ISS não passam pelo split).
- "Vale para cartão/consumidor" na fase 1; nem "cartão nunca vai ter split".
- Promessas ou alarmes: "vai pagar menos/mais", "o imposto vai baixar", "você vai perder dinheiro".
- "Sem split você perde o crédito" (art. 48 em aberto; usar só o formato seguro).
- Conselho "vale a pena ir pro híbrido" (episódio do Simples).
- Número de ato sem fonte oficial localizada (ex.: o "Ato Técnico Conjunto nº 17/2026" citado por site de contabilidade).

Esta pauta não traz número, alíquota nem data nova de propósito: tudo isso é do pesquisador. As datas citadas no mapa
são só referências aos fatos já levantados em 29 e 30/12/2026, para o pesquisador reconferir.

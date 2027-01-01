# Revisão: ep10-split-parte1 (Split payment, parte 1), 01/01/2027

Conferido contra `trabalho/2027-01-01/fatos.md` (fatos 1-6, 9, 20, 21, 40, 42, 45, 46, 49) e as ressalvas obrigatórias
da parte 1 em `trabalho/2027-01-01/analise.md`. Revisados a fala, os textos de tela, a capa e o campo `legenda`.

## VEREDITO: APROVADO COM CORREÇÕES (obrigatórias)

A versão atual NÃO vai ao ar como está: o gancho, a capa e a legenda afirmam sem condição que o IBS e a CBS "vão sair"
antes da conta (simplificação que vira erro: na 1ª etapa o split é opcional e só entre empresas, e venda a consumidor
fica fora, fatos 20 e 21), a frase "Hoje, você recebe tudo..." põe um "hoje" que não se sustenta em janeiro de 2027
(item C), e a fala passa de 60 s. Aplicando as 8 correções abaixo **exatamente como estão**, o episódio está aprovado
sem nova revisão. Qualquer outro texto diferente do daqui volta para revisão.

---

## Respostas aos pontos pedidos

**(a) Legenda "É uma das cinco formas de quitar o IBS e a CBS".** TEM FONTE: fato 1 (OK), LC 214/2025, art. 27, I a V;
o Comunicado Conjunto RFB/CGIBS de 30/12/2026 repete ("uma das cinco modalidades de extinção"). O analista liberou
para a legenda. Problema só de redação: o sujeito "É" fica solto (a frase anterior fala do banco). Correção 6.

**(b) "Cem vão pro governo" (exemplo).** OK. Bate com o fato 42 (R$ 1.100 - R$ 100 = R$ 1.000, conferido): "exemplo"
está na fala ("Num exemplo, o cliente paga mil e cem reais"), a tela tem o selo EXEMPLO, o título "Venda de exemplo" e
a nota "valores de exemplo"; sem percentual. O "cem" fica ligado ao IBS/CBS pela frase anterior e pela linha da tela
"IBS E CBS - R$ 100". Nada a corrigir.

**(c) "Hoje, você recebe tudo, e paga o imposto depois, na guia."** PRECISA DE CORREÇÃO. O fato 40 (ep05-18) sustenta a
comparação "sem split: recebe cheio e paga o IBS/CBS depois, pela guia". Mas "hoje", dito em 01/01/2027, não serve:
- a cobrança da CBS/IBS está prevista só para 1º/03/2027, por acordo homologado no STF ainda pendente de referendo
  (fato 49, ⚠️). Então "hoje" ninguém está pagando IBS/CBS na guia, e o "imposto" de "hoje" seria lido como
  PIS/Cofins/ICMS/ISS, que não têm nada a ver com o split;
- obs. sobre a premissa: 2027 não é o "ano-teste" da CBS; o ano-teste foi 2026. Pela Constituição a CBS passa a ser
  cobrada em 2027 e o PIS/Cofins é extinto (trabalho/2026-12-28-ep01/fatos.md, fato 22). O que está em 0,1% de teste em
  2027 é o IBS. Isso não entra no vídeo (fato 49: nunca junto com o split);
- por regime: no Simples pelo DAS o IBS/CBS vai dentro do DAS, e o MEI paga valor fixo no DAS; "na guia" cobre os dois
  de forma genérica, mas o "hoje" não.
A saída é trocar "Hoje" por "Sem o split": descreve a forma normal de pagar (o próprio contribuinte, art. 27, II),
sem afirmar nada sobre o que está sendo cobrado neste mês, e continua verdadeira para regime regular, híbrido, DAS e
MEI (todos pagam por guia). Correção 2. Não precisa de outra ressalva: o regime é tratado na parte 2, chamada no CTA.

**(d) "o banco separa o IBS e a CBS da nota, pro governo".** OK. Fatos 2, 3 e 6: quem separa são bancos e instituições
de pagamento ("o banco" é simplificação aceitável), o valor vem do IBS/CBS destacado na nota (o analista liberou
"da nota", sem "sempre o imposto inteiro"), CBS vai para a Receita e IBS para o Comitê Gestor ("pro governo" aceitável).
"Na hora do pagamento" = "na data da liquidação financeira" (fato 9), aceitável. Nada a corrigir nessa frase; o
alcance (só vendas com split) fica garantido pela correção 1 e pelas cenas 4 e 5.

**Outras conferências (OK, sem correção):** "Não é imposto novo, nem imposto sobre o Pix" (fato 5); "o governo não cobra
taxa" (fato 5: é a frase segura, sem "custo nenhum"); "ICMS e ISS não passam pelo split" e card "FORA DO SPLIT" (fato
4); "Ainda não começou, e não tem data pra ser obrigatório" e card "OBRIGATÓRIO? SEM DATA" (fatos 45, 46); "só em venda
de empresa pra empresa, e opcional" e "venda pra consumidor fica pra depois" (fatos 20, 21); nenhum "comprador do
regime regular", nenhum ano/semestre/2028; CTA com os 4 regimes (ressalva "pra quem vale" da análise cumprida); selo
"VENDAS COM SPLIT", "IMPOSTO NO CAIXA ATÉ A GUIA" riscado, "MESMO IMPOSTO / OUTRO MOMENTO / PLANEJA O CAIXA" (fato 40).
"PARTE 1" na tela: o cabeçalho (`make_header`, kit/engine.py) mostra o selo "SPLIT · PARTE 1" em todas as cenas, então
a fala pode deixar de dizer "parte 1".

---

## Correções (texto atual → texto novo)

### Fala (corte para 836 caracteres, medido com `kit/produzir.py --texto-elevenlabs | wc -m`, ~56 s; atual: 892)

1. Cena 1 (gancho), `fala` inteira (as duas frases viram uma):
   - atual: `"Teu cliente vai pagar, e o IBS e a CBS vão sair antes da tua conta."`, `"É o split payment, parte 1."`
   - novo: `"Teu cliente paga, e o IBS e a CBS podem sair antes da tua conta: é o split payment."`
   - motivo: "vão sair" é afirmação para todo mundo; na 1ª etapa é opcional, só B2B, e não começou (fatos 20, 21, 46).
     Mantém o nome "split payment" na fala (sem ele, a palavra "split" só apareceria na cena 3). "Parte 1" fica na tela.

2. Cena 4 (passos), 1ª frase:
   - atual: `"Hoje, você recebe tudo, e paga o imposto depois, na guia."`
   - novo: `"Sem o split, você recebe tudo e paga o imposto depois, na guia."`
   - motivo: item (c) acima (fatos 40 e 49).

3. Cena 4 (passos), 2ª frase:
   - atual: `"Com o split, nas vendas que passarem por ele, o imposto sai no pagamento."`
   - novo: `"Nas vendas com split, o imposto sai no pagamento."`
   - motivo: corte de caracteres; a condição "só nas vendas com split" continua (fato 40).

4. Cena 4 (passos), 3ª frase:
   - atual: `"Mesmo imposto, outro momento, então se planeja."`
   - novo: `"Mesmo imposto, outro momento: se planeja."`

5. Cena 3 (frase), 3ª frase, e cena 5 (frase), 1ª frase, e cena 6 (cta), 2ª frase:
   - atual: `"E o ICMS e o ISS não passam pelo split."` → novo: `"ICMS e ISS não passam pelo split."`
   - atual: `"Calma, ainda não começou, e não tem data pra ser obrigatório."` → novo:
     `"Ainda não começou, e não tem data pra ser obrigatório."`
   - atual: `"É a parte 2."` → novo: `"Parte 2."`
   - motivo: só corte de caracteres; nenhuma ressalva sai.

   Texto final da fala para o ElevenLabs depois das correções 1 a 5 (conferido, 836 caracteres):
   "Teu cliente paga, e o I-B-S e a C-B-S podem sair antes da tua conta: é o split payment. Na hora do pagamento, o banco
   separa o I-B-S e a C-B-S da nota, pro governo. Num exemplo, o cliente paga mil e cem reais. Cem vão pro governo, e
   mil caem na tua conta. Não é imposto novo, nem imposto sobre o Pix. É o mesmo I-B-S e C-B-S da venda, e o governo não
   cobra taxa. I-C-M-S e I-S-S não passam pelo split. Sem o split, você recebe tudo e paga o imposto depois, na guia. Nas
   vendas com split, o imposto sai no pagamento. Mesmo imposto, outro momento: se planeja. Ainda não começou, e não tem
   data pra ser obrigatório. No começo, só em venda de empresa pra empresa, e opcional. Venda pra consumidor fica pra
   depois. Vale pra tua empresa? Regime regular, Simples híbrido, Simples no DAS, MEI, cada um tem sua resposta. Parte 2."
   Ressalvas obrigatórias da análise presentes: não começou + sem data de obrigatoriedade; só empresa pra empresa,
   opcional; consumidor depois; só IBS/CBS (ICMS/ISS fora); pra quem vale (4 regimes, parte 2); EXEMPLO.

### Tela e capa

6. Cena 1 (gancho), `pequeno`:
   - atual: `["O cliente paga e"]` (tela: "O CLIENTE PAGA E / IBS E CBS / SAEM NO CAMINHO")
   - novo: `["No split payment"]` (tela: "NO SPLIT PAYMENT / IBS E CBS / SAEM NO CAMINHO")
   - motivo: a tela atual afirma para todo pagamento; assim vira definição do split e mostra o nome, que a fala só diz
     no fim da frase.

7. Capa, `destaque`:
   - atual: `"Antes da conta"` (capa: "PARTE 1: / IBS E CBS SAEM / ANTES DA CONTA")
   - novo: `"Antes da conta?"`
   - motivo: mesma afirmação sem condição do gancho; como pergunta fica correta e mantém o gancho.

### Legenda do post

8. Campo `legenda`, trocar as linhas 2 e 3 e incluir o alcance (o resto igual):
   - atual linha 2: `Quando o cliente pagar, o banco vai separar o IBS e a CBS da nota e mandar pro governo.`
   - novo: `No split payment, na hora do pagamento, o banco separa o IBS e a CBS da nota e manda pro governo. A empresa recebe o resto.`
   - atual linha 3: `É uma das cinco formas de quitar o IBS e a CBS.`
   - novo: `O split é uma das cinco formas que a lei prevê pra quitar o IBS e a CBS (LC 214/2025, art. 27).`
   - atual linha 5: `O split ainda não começou e não tem data pra ser obrigatório.`
   - novo: `O split ainda não começou e não tem data pra ser obrigatório. No começo, vai ser opcional e só em venda de empresa pra empresa; venda pra consumidor fica pra depois.`
   - motivo: a legenda é lida sozinha; "quando o cliente pagar, o banco vai separar" sem o alcance vira "vale pra toda
     venda" (fatos 20, 21). Fonte da linha 3: fato 1.

### Opcional (não bloqueia)
- `fontes`: o item "Ministério da Fazenda, Bernard Appy, maio/2025" pode sair (a frase do "por que existe" não entrou
  no roteiro). Se ficar, não causa erro.

---

## Observação para o analista / partes seguintes
- Nas partes 2 a 6, evitar "hoje você paga na guia" enquanto a cobrança da CBS/IBS não começar (fato 49); usar
  "sem o split".

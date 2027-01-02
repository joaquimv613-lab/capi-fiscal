# Revisão: ep11-split-parte2 (Split payment, parte 2), 02/01/2027

Conferido contra `trabalho/2027-01-02/fatos.md` (R1, R2, F20, F21/F31, F23, F24, F25, F26-A/B, F27, F28, F30, F32a, F32b,
quadro da seção 5 e lista "não dizer" da seção 6), `trabalho/2027-01-02/analise.md` (núcleos obrigatórios e teto de
caracteres) e, para os fatos herdados, `trabalho/2027-01-01/fatos.md` e `trabalho/2026-12-30-credito/fatos.md` (créd-12,
19, 20, 21). Revisados: fala (texto do `--texto-elevenlabs`), todos os textos de tela das 6 cenas, capa, `legenda`,
`titulo_tiktok` e `fontes`.

## VEREDITO: REPROVADO (5 trocas obrigatórias, todas pequenas)

A FALA está quase toda certa: todos os núcleos do analista estão lá, a frase do DAS é a nova (F26-B), "pela regra" está
no Simples por fora, nada de data, ano, percentual ou "obrigatório". O problema principal é a TELA, que em três cenas
afirma mais (ou algo diferente) do que a fala e os fatos, e uma frase da fala do MEI que ficou contraditória depois do
corte. Aplicando as trocas 1 a 5 abaixo **exatamente como estão**, o episódio está aprovado sem nova revisão. Qualquer
outro texto diferente do daqui volta para revisão.

---

## Trocas OBRIGATÓRIAS (atual → novo)

### 1. Cena 3 (`conta`, "QUEM VENDE"): "VALE" afirma mais que a fala e os fatos
- `linhas[0].valor`: "Vale" → **"Caso principal"**
- `linhas[1].valor`: "Vale" → **"Caso principal"**
- Acrescentar na cena: **`"selo": {"texto": "1ª fase: opcional, B2B", "cor": "tinta"}`**
  (alternativa aceita, se o animador preferir sem sigla: "Opcional, entre empresas"; nada além dessas duas)

Por quê: "LUCRO REAL - VALE" / "PRESUMIDO - VALE", num print isolado, diz que o split vale para essas empresas sem
condição, como se fosse regra geral. A fala diz "caso principal" (F23; quadro da seção 5: "VALE, caso principal") e,
na 1ª fase, o uso é "opcional e restrito às operações entre empresas (B2B)" (F20, Comunicado Conjunto RFB/CGIBS de
30/12/2026, reconferido hoje). "B2B" é a palavra do próprio comunicado.

### 2. Cena 3: "PELA REGRA" sozinho não diz o quê
- `linhas[2].valor`: "Pela regra" → **"Pela regra, igual"**

Por quê: o quadro do `fatos.md` (seção 5) é "PELA REGRA, igual ao regime regular". Na tela atual "SIMPLES POR FORA -
PELA REGRA" fica sem conteúdo (pela regra o quê?). Com "igual", a linha fica ligada às de cima e mantém o "pela regra"
exigido pelo F24 (INTERPRETAÇÃO forte).

### 3. Cena 4 (`passos`): "MEI: NADA ESPECÍFICO" e "DAS: A LEI PREVÊ" ficaram ambíguos
- `passos[2].texto`: "MEI: nada específico" → **"MEI: sem regra específica"** (25 letras)
- `passos[0].texto`: "DAS: a lei prevê" → **"DAS: lei prevê o split"** (22 letras)

Por quê: "MEI: NADA ESPECÍFICO" pode ser lido como "pro MEI não muda nada" / "nada de especial", que o F27 proíbe
("NÃO dizer: MEI está fora do split", e não há base para dizer que nada muda). O quadro da seção 5 diz "SEM REGRA
ESPECÍFICA". "DAS: A LEI PREVÊ" fica sem objeto; o F25 sustenta "a lei prevê que o IBS e a CBS possam ser quitados pelo
split" ([LC 123/2006], art. 21, § 3º-A, I). O passo do meio ("Separação: sem detalhe") passa, ver recomendação R2.

### 4. Cena 4, fala do MEI: devolver "sobre o split"
- "Pro MEI, que paga IBS e CBS em valor fixo, as regras publicadas até agora não trazem nada específico."
  → **"Pro MEI, que paga IBS e CBS em valor fixo, as regras publicadas até agora não trazem nada específico sobre o split."**

Por quê: sem "sobre o split", a frase se contradiz: acabou de citar uma regra específica do MEI (valor fixo,
[LC 123/2006], art. 18-A, § 3º, IV e V; créd-21) e diz que as regras "não trazem nada específico". Um contador ouve isso
como erro. O analista deixou cortar "sobre o split" só se faltasse espaço; não falta (ver contagem abaixo). Frase segura
do F27, literal.

### 5. Cena 5 (`conta`, "QUEM COMPRA"): "CREDITA" afirma mais que a fala
- `linhas[0].valor`: "Credita" → **"Credita o recolhido"**
- `linhas[1].valor`: "Credita" → **"Credita o recolhido"**

Por quê: a fala diz "creditam o que foi recolhido" (F28: o crédito "corresponderá ao valor integral do recolhimento
efetuado", Decreto 12.955/2026, art. 26, § 4º, II; LC 214/2025, art. 47). "CREDITA" sozinho sugere crédito cheio em
qualquer compra, e a regra do Joaquim (30/12/2026) é justamente que o crédito muda conforme o fornecedor (regime regular
x Simples no DAS). "O recolhido" segura essa condição até a parte 4.

---

## Contagem de caracteres

| versão | fala crua (JSON) | texto do `--texto-elevenlabs` | tempo estimado (ep10: 820 car. = 55,7 s) |
|---|---|---|---|
| atual | 833 | 853 | ≈ 58 s |
| com a troca 4 | 847 | **867** | ≈ 59 s |

Dentro de 800 a 900 nas duas medidas e abaixo do teto prático do analista (870, medido no texto do ElevenLabs, que é o
que o ep10 usou: `trabalho/2027-01-01/texto_el.txt` = 820 caracteres). As trocas 1, 2, 3 e 5 são só de tela e não
mexem na contagem. Sobram só 3 caracteres até 870: por isso a recomendação R1 abaixo NÃO entra sem compensar.

---

## Recomendações (não obrigatórias; se aplicar, use exatamente este texto)

- **R1. Cena 5, fala:** "e se entram na primeira fase ainda não foi definido" → "e se compram pelo split na primeira
  fase ainda não foi definido". Deixa claro que o "não definido" é da COMPRA (F32b), não da entrada do DAS/MEI no split
  em geral. Custa +12 caracteres (879 no texto do ElevenLabs, ≈ 60 s): só aplicar se o narrador aceitar passar de 870.
  A cena abre com "Quem compra?", por isso a versão atual passa.
- **R2. Cena 4:** `passos[1].texto` "Separação: sem detalhe" → "Como separa: sem detalhe" (24 letras), mais perto de
  "como o banco vai separar isso ainda não foi detalhado" (F26-B).
- **R3. Cena 2, card:** `valor` "Entre empresas" → "Só entre empresas" (17 letras); repete o "só" da fala (F20).
- **R4. Cena 3:** `nota_cor` "credito" → "imposto". A nota é "IBS E CBS DA NOTA SAEM NO PAGAMENTO" (imposto saindo);
  verde é crédito/certo na paleta. Não é erro de fato, é de leitura de cor.

---

## O que foi conferido e está OK (com o fato que sustenta)

**Fala, frase por frase**
- "Na parte 1, o banco separa o IBS e a CBS da nota no pagamento." R1, R2 (LC 214, arts. 31 e 32, § 3º; Manual 1.0.1,
  7.3.2). OK.
- "No começo, só entre empresas, e só se quiser. Consumidor pessoa física fica fora." F20, F21/F31 (Comunicado
  30/12/2026). Núcleo completo ("no começo" + "só entre empresas" + "só se quiser" + "pessoa física"). O "no começo"
  abre a cena e a tela diz "FORA DA 1ª ETAPA", então não vira "nunca". OK.
- "Quem vende no regime regular é o caso principal: o IBS e a CBS da nota saem no pagamento." F23. OK.
- "Simples que paga IBS e CBS por fora, pela regra, segue o regime regular." F24 (INTERPRETAÇÃO forte, com "pela
  regra"). OK.
- "No Simples pelo DAS, a lei já prevê que o IBS e a CBS possam ser quitados pelo split. Mas como o banco vai separar
  isso ainda não foi detalhado." F25 + F26-B: é a frase NOVA, as duas metades juntas; cortes ("também", "na prática")
  autorizados pelo analista (item 5 da lista de cortes). A frase antiga "ainda não foi definido" NÃO aparece. OK.
- "Pro MEI, que paga IBS e CBS em valor fixo, ..." "Valor fixo" TEM FONTE: [LC 123/2006], art. 18-A, § 3º, IV e V
  (redação da reforma, art. 517 da LC 214 compilada), créd-21 (OK), repetido no F27 de hoje. Sem valor em reais. OK
  (só falta "sobre o split", troca 4).
- "Quem compra? O split mexe no dinheiro de quem vende." F32a, literal (limite máximo permitido). OK.
- "Regime regular e Simples por fora creditam o que foi recolhido." TEM FONTE: F28 (Decreto 12.955/2026, art. 26, § 4º,
  II; LC 214/2025, art. 47, caput; Comunicado 30/12/2026: a extinção "por qualquer das modalidades previstas permite ao
  adquirente sujeito ao regime regular" apropriar créditos) + créd-12 para o híbrido (LC 214, arts. 41, § 3º, e 47, caput
  e § 9º). "Detalhe na parte 4" foi para a tela (corte 4 autorizado). OK.
- "Simples no DAS e MEI não tomam crédito, e se entram na primeira fase ainda não foi definido." F30 (créd-19: LC 214,
  art. 47, § 9º, I; créd-20: art. 41, §§ 1º e 2º, e art. 47, caput) + F32b (EM ABERTO, dito como não definido). OK
  (ver R1).
- "Em que pagamento, e quem decide usar? Parte 3." Chamada da próxima parte, sem afirmação. OK.
- Nada da lista "não dizer" (seção 6): sem "MEI está fora", sem "Simples no DAS está fora", sem "abate do DAS", sem "só
  quando o comprador é do regime regular", sem "pra quem compra não muda nada", sem "obrigatório", sem data/ano/percentual.
  Sem promessa de resultado.

**Tela (além das trocas)**
- Gancho: "SPLIT · PARTE 2", "VALE PRA", "TUA EMPRESA?". OK ("PARTE 2" na tela, regra de 30/12/2026).
- Cena 2: selo "NO COMEÇO", card "SÓ SE QUISER / ENTRE EMPRESAS", "CONSUMIDOR PESSOA FÍSICA" + "FORA DA 1ª ETAPA". OK.
- Cena 3: rótulos "LUCRO REAL", "PRESUMIDO", "SIMPLES POR FORA" (16 letras, no limite) e nota "IBS E CBS DA NOTA SAEM
  NO PAGAMENTO" (F23). "Lucro real/presumido" só na tela é permitido pelo analista (item 6 dos cortes).
- Cena 4: selo "QUEM VENDE", título "SIMPLES NO DAS E MEI", "SEPARAÇÃO: SEM DETALHE" (F26-B). OK.
- Cena 5: "DAS E MEI - SEM CRÉDITO" (F30), "DAS/MEI 1ª FASE - NÃO DEFINIDO" (F32b, sob o título "QUEM COMPRA"), nota
  "CRÉDITO: DETALHE NA PARTE 4". OK.
- CTA: "PARTE 3", "EM QUE PAGAMENTO?", "QUEM DECIDE USAR?", próximo "PARTE 3: EM QUE PAGAMENTO". OK.

**Capa:** "PARTE 2: SPLIT / VALE PRA TUA / EMPRESA?", Capi "duvida". Tem "PARTE 2". Pergunta, sem afirmação. OK.

**`titulo_tiktok`:** "Split parte 2: vale pra tua empresa? Regime por regime". OK.

**`legenda` (post):** cada linha bate com a frase segura do fato correspondente, por extenso: alcance (F20/F21, com
"dessa primeira etapa"), regime regular com "lucro real ou presumido" (F23), híbrido com "pela regra" (F24), DAS com a
frase nova completa ("também", "na prática") (F25/F26-B), MEI com "sobre o split" (F27), comprador (F32a, F28, F30,
F32b, "as compras deles"), chamada da parte 3. Uma frase por linha, linha em branco antes das 8 hashtags, com
#reformatributaria e #capifiscal. OK, sem troca.

**`fontes`:** cobrem tudo o que vai ao ar: LC 214 (arts. 31, 32 § 3º, 41 § 3º, 47), LC 123 (arts. 13 § 9º, 18-A § 3º,
21 § 3º-A), Decreto 12.955 (art. 26, § 4º, II), Res. CGSN 140 art. 45-B (redação das Res. 190 e 199), Manual de
Operações 1.0.1 (7.3.2), Comunicado Conjunto de 30/12/2026. OK.

## Ressalvas que continuam valendo (não impedem a aprovação)
- F23/F24: a LC 214 compilada no Planalto não foi reaberta hoje (pedido de permissão sem resposta); vale a leitura de
  01/01/2027, e nenhuma LC nova alterando a LC 214 foi localizada.
- Res. CGSN 199/2026 lida na cópia do DOU do clipping do STJ, não na versão certificada. Na P2 ela só sustenta a troca
  da frase do DAS (não vai à fala como citação).
- Ordem de publicação: a P2 abre retomando a P1; só vai ao ar depois do ep10.

## 02/01/2027: trocas aplicadas
As 5 trocas obrigatórias e R2, R3, R4 foram aplicadas com o texto exato desta revisão (conferido por grep). R1 não aplicada. Pela regra desta revisão, o episódio fica APROVADO. Fala: 867 caracteres.

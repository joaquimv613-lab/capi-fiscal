# Análise do todo: série "Split payment" (01/01/2027)

Analista: leu `CLAUDE.md`, `pauta.md` (propõe 4 partes, ep10 a ep13) e `fatos.md` (50 fatos + fato 51 acrescentado
hoje pelo analista: os arts. 31-35 da LC 214 não excluem regimes específicos nem setores; não vai à fala).
Regra usada: só fato (OK) ou com frase segura do `fatos.md`; (INTERPRETAÇÃO forte) só com "pela regra"; (EM ABERTO) só
como "ainda não foi definido" / "as regras publicadas até agora não trazem nada específico", ou fica fora.

## DECISÃO: 6 PARTES

A pauta propôs 4. Com a pesquisa de hoje, duas das partes propostas não cabem em 900 caracteres sem cortar condição:

1. **A parte 2 da pauta (pra quem vale + em que pagamento + quadro por regime) estoura.** Só o quadro por regime,
   dito direito, já gasta ~850 caracteres, porque 3 das células exigem frase longa e cuidadosa (Simples no DAS: "a lei
   prevê, mas como funciona ainda não foi definido"; MEI: "as regras publicadas não trazem nada específico"; comprador
   do DAS/MEI na fase 1: "ainda não foi definido"). Somar meios de pagamento, "quem decide usar" (vendedor no boleto e
   no QR, comprador na TED e no Pix pela chave, fato 22) e "sem as informações do imposto, segue sem split" (fato 12)
   dá ~1.500. Cortar qualquer um desses faz alguém agir errado (ex.: achar que o Simples no DAS está fora; achar que o
   cliente sempre escolhe; achar que cartão nunca terá split). Vira **parte 2 (pra quem vale, por regime)** +
   **parte 3 (em que pagamento e quem decide)**.
2. **A parte 3 da pauta (crédito + simplificado + recolhimento pelo adquirente + art. 48) estoura.** O recolhimento
   pelo adquirente (RAD) tem regra própria que muda a ação de quem compra: só para comprador do regime regular (DAS e
   MEI não podem, fato 33), opcional, recomendado oficialmente enquanto o split não chega (fato 37), vale também na
   compra de fornecedor do Simples (fato 36) e tem um ponto que a fonte oficial não detalha (como paga e quanto paga ao
   fornecedor). Espremido em 1 ideia, alguma dessas ressalvas cai. O pesquisador sugeriu o mesmo. Vira **parte 4
   (split e crédito: padrão x simplificado)** + **parte 5 (recolhimento pelo adquirente)**. Com isso a sugestão de
   episódio próprio "Recolhimento pelo adquirente" (pauta, item I) vira a parte 5 da série; não precisa de tema à parte.
3. **A parte 4 da pauta (quando começa + caixa prático + checklist) cabe**, como parte 6, no limite (~880). Se passar de
   900, o roteirista tira primeiro o "excesso volta em até 3 dias úteis" (vai pra legenda) e encurta o recap; nunca tira
   "não tem data pra ser obrigatório", nem "previsão/expectativa", nem "2028 é o fim previsto da primeira etapa".

Não há assunto para uma 7ª parte: o resto do todo é episódio vizinho (lista no fim).

| parte | nº | slug | selo | pergunta |
|---|---|---|---|---|
| 1 | 10 | `ep10-split-parte1` | SPLIT · PARTE 1 | O que é o split e o que ele muda no teu caixa? |
| 2 | 11 | `ep11-split-parte2` | SPLIT · PARTE 2 | Vale pra minha empresa? (regime por regime) |
| 3 | 12 | `ep12-split-parte3` | SPLIT · PARTE 3 | Em que pagamento, e quem decide usar? |
| 4 | 13 | `ep13-split-parte4` | SPLIT · PARTE 4 | O que o split tem a ver com o meu crédito? |
| 5 | 14 | `ep14-split-parte5` | SPLIT · PARTE 5 | O comprador pode pagar o imposto no lugar do fornecedor? |
| 6 | 15 | `ep15-split-parte6` | SPLIT · PARTE 6 | Quando começa e o que eu faço agora? |

Hoje só a parte 1 (ep10). As partes 2 a 6 ficam no topo dos `[ ]` de `pauta/temas.md` (ajustado hoje pelo analista).
O cronograma (fatos 45-49) e a situação do art. 48 (fato 39) podem mudar até a parte 6: o pesquisador reconfere no dia.

---

## MAPA DO TODO (cada ponto com o fato e a parte)

**A. O que é**
- A1. Na liquidação do pagamento, banco/instituição de pagamento separa o IBS e a CBS e manda pro governo (CBS → Receita,
  IBS → Comitê Gestor); o vendedor recebe o líquido (fatos 2, 3, 9) → P1
- A2. Quem separa é o banco; ele é obrigado a estar preparado; a EMPRESA não é obrigada a usar na fase 1 (fatos 2, 20, 22)
  → P1 (o banco separa) / P3 (quem decide)
- A3. Uma das 5 formas de quitar IBS/CBS (fato 1) → P4 (1 frase, "o split é só uma das formas") ou legenda
- A4. Só IBS e CBS; ICMS e ISS não passam pelo split e seguem até 2032/2033 (fato 4) → P1
- A5. Não é imposto novo, nem imposto sobre o Pix; governo não cobra taxa (não "sem custo nenhum") (fato 5) → P1
- A6. Valor separado = IBS/CBS da nota menos o que já foi quitado (fato 6) → P1 só "o IBS e a CBS da nota"
- A7. Parcelado, antecipação de recebíveis, empresa responde por saldo que faltar (fato 7) → P6
- A8. Excesso volta em até 3 dias úteis (fato 8) → P6 ou legenda

**B. Como o banco sabe o imposto (vínculo pagamento x nota)**
- B1. Quem origina o pagamento informa IBS, CBS e a nota (fatos 10, 12) → P3
- B2. Sem essas informações, "a transação prossegue sem split" (fato 12) → P3
- B3. Campos da NF-e já existem, sem obrigatoriedade; grupo YC/evento: NÃO na fala (fato 13) → P6 só "cobrança ligada à
  nota"
- B4. Regra futura "sem valores = simplificado" (fato 14) → NÃO USAR

**C. Por que existe**
- C1. Reduzir sonegação, inadimplência, fraude, "segundo o governo" (fato 15) → P1 (1 frase, a primeira a sair se passar
  de 900)
- C2. Argumentos da Fazenda "garante o crédito", "reduz a alíquota" (fato 16) → P4 só o "garante o crédito", atribuído;
  "reduz a alíquota" fora
- C3. Base constitucional: crédito ligado ao recolhimento (fato 17) → P4 (sem citar artigo na fala)

**D. Em que pagamento e quando entra (fase 1)**
- D1. Lista completa do regulamento (fato 18) → P3 (cartão e voucher estão na lista: "depois", nunca "nunca")
- D2. Fase 1 = "B2B opcional": entre empresas com CNPJ, opcional; boleto, Pix (dinâmico, automático, estático/chave),
  TED, TEF; fora: cartões, vouchers, Pix via Open Finance, simplificado (fatos 19, 20) → P1 (resumo) / P3 (detalhe)
- D3. CORREÇÃO: NÃO é "comprador do regime regular", é "de empresa pra empresa" (fato 20) → todas as partes
- D4. Venda a consumidor pessoa física fora da 1ª etapa; varejo depois, simultâneo, sem data (fatos 21, 47) → P1, P2, P6
- D5. Quem decide: o originador (vendedor no boleto/QR dinâmico/Pix Automático; comprador no Pix pela chave/QR
  estático, TED, TEF) (fato 22) → P3

**E. Para quem vale (os dois lados)**
- E1. Vendedor do regime regular (real, presumido, arbitrado): caso principal (fato 23) → P2
- E2. Vendedor do Simples híbrido: segue a regra do regime regular (INTERPRETAÇÃO forte, "pela regra") (fato 24) → P2
- E3. Vendedor do Simples no DAS: a lei prevê split também (OK); como funciona no DAS, EM ABERTO (fatos 25, 26) → P2
- E4. Vendedor MEI: EM ABERTO, nada específico nas regras (fato 27) → P2
- E5. Comprador regime regular/híbrido: crédito do valor recolhido; pode originar na TED/Pix chave (fatos 28, 29) → P2
  (1 frase), P4 (crédito)
- E6. Comprador DAS/MEI: sem crédito, sem RAD; participação na fase 1 EM ABERTO (fatos 30, 32, 33) → P2, P5
- E7. Consumidor PF: fora da 1ª etapa (fato 31) → P2
- E8. "O split mexe no dinheiro de quem VENDE" (máximo permitido sobre o efeito no comprador, fato 32) → P2
- E9. Regimes específicos e setores com redução: arts. 31-35 não os excluem; como funciona em cada regime não
  conferido (fato 51) → NÃO na fala; não afirmar nem "vale igual" nem "não vale"

**F. Split e crédito**
- F1. Procedimento padrão: crédito do comprador = valor recolhido (fatos 28, 34) → P4
- F2. Procedimento simplificado: percentual fixo, opcional, sem relação com o imposto da nota, NÃO dá crédito, fora da
  fase 1, percentual não fixado (fato 35) → P4
- F3. "Inteligente/super inteligente" = nome técnico do manual (fato 38) → NÃO USAR
- F4. Art. 48 em aberto + Comunicado 30/12: "crédito não depende exclusivamente do split" (fato 39) → P4, só formato
  seguro

**G. Recolhimento pelo adquirente (RAD)**
- G1. O que é: comprador do regime regular paga o IBS/CBS da compra direto; quita o débito da operação; sobra vai ao
  fornecedor em até 3 dias úteis (fato 36) → P5
- G2. Só comprador do regime regular (híbrido: "pela regra", fato 29); DAS e MEI não (fato 33) → P5
- G3. Opcional; Receita e Comitê recomendam para quem vai se creditar enquanto o split não chega (fato 37, sem dia) → P5
- G4. Vale também na compra de fornecedor do Simples (LC 123, art. 21, § 3º-A, II) (fato 36) → P5; como fica no DAS
  do fornecedor, EM ABERTO (mesma lacuna do fato 26)
- G5. Como o comprador paga (guia/sistema/prazo) e se paga o líquido ao fornecedor: NÃO localizado em fonte oficial
  (fato 36 ⚠️) → P5 diz "ainda não foi detalhado"

**H. Caixa**
- H1. Hoje recebe cheio e paga na guia; com split sai na liquidação; mesmo imposto, outro momento; só nas vendas que
  passarem pelo split (fato 40) → P1 (ideia) / P6 (prática)
- H2. Exemplo R$ 1.100 / R$ 100 / R$ 1.000 com selo EXEMPLO (fato 42) → P1
- H3. Parcelado e antecipação (fatos 7, 41) → P6
- H4. Sobra de crédito (fato 43) → episódio próprio

**I. Cronograma (situação em 01/01/2027)**
- I1. Testes desde outubro de 2026, sem transação definitiva (fato 44) → P6 (sem dia)
- I2. Comunicado 30/12/2026: 1ª etapa aos poucos a partir de 2027, opcional, só B2B, conclusão prevista em 2028;
  expectativa de bancos aptos no 2º semestre de 2027; sem data de obrigatoriedade (fato 45) → P6 (ver decisão abaixo);
  P1 só "ainda não está funcionando e não tem data pra ser obrigatório"
- I3. Hoje não está disponível (fato 46) → P1, P6
- I4. ATC 17/2026 existe; documentação técnica nova (fato 48) → NÃO na fala
- I5. Cobrança da CBS/IBS (fato 49) → nunca na mesma cena de data do split; P6 pode dizer "o comunicado diz que isso não
  muda o começo da cobrança da CBS", sem data
- I6. Transição ICMS/ISS 2029-2032, extintos em 2033 (fato 4) → só como "ICMS e ISS não passam pelo split" (P1); anos
  fora da fala

**J. O que fazer agora**
- J1. Checklist (fato 50): caixa; nota com IBS/CBS certo; cobrança ligada à nota (sistema e banco); RAD com o contador
  (P5); não cair em fake news (P1) → P6 com os 3 primeiros; os outros 2 já foram ditos nas partes 1 e 5

---

## DECISÃO SOBRE ANO/SEMESTRE (o pesquisador deixou para o analista, fato 45)

**Parte 1: sem ano nem semestre.** Só "ainda não está funcionando" e "não tem data pra ser obrigatório" (fatos 45, 46).
Motivo: estamos em janeiro de 2027; "a partir de 2027" dito sem contexto soa como "já começou", e o espaço da P1 não
comporta a explicação completa (previsão, expectativa, 2028 não é obrigatoriedade).

**Parte 6: pode usar "a partir de 2027", "segundo semestre de 2027" e "previsão de terminar a primeira etapa em 2028"**,
porque agora há fonte oficial (Comunicado Conjunto RFB/CGIBS de 30/12/2026, fato 45). Condições:
- sempre atribuído: "a Receita e o Comitê Gestor dizem / preveem / a expectativa é";
- sempre junto de "opcional e só entre empresas" e de "ainda não tem data pra ser obrigatório";
- "2028" só como fim previsto da PRIMEIRA ETAPA; dizer que a manchete "obrigatório em 2028" está errada;
- nenhum dia nem mês; nunca na mesma cena que a cobrança da CBS (fato 49);
- o pesquisador reconfere no dia da produção da P6.

---

## PARTE 1 (ep10) — HOJE: O que é o split payment (e o que muda no teu caixa)
**Pergunta:** quando o cliente paga, o IBS e a CBS ainda passam pela conta da empresa ou já saem separados no caminho?

**Ideias centrais (3)**
1. **O que é:** na hora em que o pagamento é liquidado, o banco separa o IBS e a CBS da nota e manda pro governo; a
   empresa recebe o resto. EXEMPLO do fato 42 (R$ 1.100 pagos; R$ 100 de IBS e CBS de exemplo pro governo; R$ 1.000 na
   conta), com "exemplo" na fala e selo EXEMPLO na tela, sem percentual.
2. **O que não é:** não é imposto novo nem imposto sobre o Pix; é o mesmo IBS e CBS da venda, e o governo não cobra
   taxa por isso. Só IBS e CBS: ICMS e ISS não passam pelo split. (Opcional, 1 frase atribuída: "segundo o governo, a
   ideia é fechar brecha pra sonegação e inadimplência" — primeira coisa a cortar se passar de 900.)
3. **O caixa + a ressalva de alcance:** hoje a empresa recebe tudo e paga o imposto depois, na guia; com o split, ele
   sai no pagamento. Mesmo imposto, outro momento. Ressalva na mesma cena: ainda não está funcionando; no começo vai
   ser só em venda de empresa pra empresa, e opcional; venda pra consumidor fica pra depois.

**Fatos:** 2, 3, 4, 5, 6 (só "da nota"), 9, 15 (opcional), 20, 21, 40, 42, 45 (só "sem data pra ser obrigatório"), 46.
Legenda (opcional): fato 1 ("é uma das cinco formas de quitar o IBS e a CBS").

**Ressalvas obrigatórias (na fala)**
- "Ainda não está funcionando, e não tem data pra ser obrigatório." (fatos 45, 46)
- "No começo, só em venda de empresa pra empresa, e opcional. Venda pra consumidor fica pra depois." (fatos 20, 21)
  NUNCA "só quando o comprador é do regime regular" (fato 20, correção do pesquisador).
- "Só IBS e CBS: ICMS e ISS não passam pelo split." (fato 4)
- Para quem vale: "Se tua empresa é do Simples ou MEI, a resposta muda: isso é a parte 2." Motivo: o vendedor do
  Simples no DAS e o MEI têm pontos ainda não definidos (fatos 26, 27); a P1 não pode soar como "vale igual pra todo
  mundo" nem como "Simples e MEI estão fora". Essa frase pode ser a própria chamada da parte 2.

**Não dizer:** "a empresa não precisa fazer nada" (quem monta a cobrança informa o imposto, fato 10; isso é P3), "sem
custo nenhum" (só "o governo não cobra taxa"), "o imposto sai inteiro sempre", "todo imposto", "imposto sobre o Pix"
(a não ser negando), qualquer ano/semestre/mês de início, "2028", "obrigatório", "comprador do regime regular",
"Simples/MEI está fora", "você vai perder dinheiro/capital de giro" (no máximo: "o dinheiro do imposto não fica mais no
caixa até a guia"; "capital de giro" é conclusão lógica, fato 40 ⚠️, pode ir como "planeje o caixa").

**Chamada da próxima:** "Mas vale pra tua empresa? Regime regular, Simples, MEI: cada um tem a sua resposta. Parte 2."
(`proximo`: "PARTE 2: PRA QUEM VALE")

Estimativa: ~850 caracteres com a frase do "por que existe"; ~780 sem ela.

## PARTE 2 (ep11): Pra quem vale (regime por regime)
**Pergunta:** o split vale pra minha empresa, do jeito que ela está enquadrada? E se eu for quem compra?

**Ideias centrais (3)**
1. **O alcance da primeira fase (abre a parte, 1 frase):** só venda de empresa pra empresa, opcional; venda pra
   consumidor pessoa física fica fora da primeira etapa (fatos 20, 21, 31).
2. **Quem VENDE, por regime** (quadro D7 do `fatos.md`):
   - regime regular (lucro real, presumido): caso principal; o IBS e a CBS da nota saem no pagamento (fato 23) — verde;
   - Simples que paga IBS e CBS por fora (híbrido): "pela regra, segue o regime regular" (fato 24) — verde;
   - Simples no DAS: "a lei já prevê que o IBS e a CBS também possam ser quitados pelo split, mas como isso vai
     funcionar ainda não foi definido" (fatos 25, 26) — cinza;
   - MEI: "pro MEI, que paga IBS e CBS em valor fixo, as regras publicadas até agora não trazem nada específico"
     (fato 27) — cinza.
3. **Quem COMPRA:** o split mexe no dinheiro de quem vende (fato 32, máximo permitido). O crédito do que foi recolhido
   é de quem toma crédito, regime regular e Simples híbrido (fato 28; detalhe na parte 4). Empresa do Simples no DAS ou
   MEI comprando: se entra na primeira fase ainda não foi definido; e elas não tomam crédito (fatos 30, 32).

**Fatos:** 20, 21, 23, 24, 25, 26, 27, 28, 30, 31, 32. Tela: quadro D7 (verde/cinza/terracota) do `fatos.md`.

**Ressalvas obrigatórias (na fala)**
- "No começo, só de empresa pra empresa, e opcional." (não "comprador do regime regular")
- Híbrido sempre com "pela regra" (interpretação forte, sem frase oficial).
- DAS: as duas metades juntas — "a lei prevê" + "como vai funcionar ainda não foi definido".
- MEI: "as regras publicadas até agora não trazem nada específico". Nada de "fora" nem "vai ter".

**Não dizer:** "MEI está fora do split", "MEI vai ter split", "Simples no DAS está fora", "o DAS vai ser descontado no
Pix", "pra quem compra não muda nada" (regra geral), "vale a pena ir pro híbrido", valor fixo do MEI em reais, percentual.

**Chamada da próxima:** "E em que pagamento isso acontece? Pix, boleto, cartão... e quem decide usar? Parte 3."
(`proximo`: "PARTE 3: EM QUE PAGAMENTO")

Estimativa: ~870 caracteres (se passar, encurtar a ideia 1, que já foi dita na P1; nunca as células do quadro).

## PARTE 3 (ep12): Em que pagamento, e quem decide usar
**Pergunta:** o split acontece em qualquer pagamento? Quem escolhe se aquela venda vai pelo split?

**Ideias centrais (3)**
1. **Em que pagamento, na primeira fase:** boleto, Pix (QR do vendedor, Pix Automático, Pix pela chave) e transferência
   (TED e TEF). Cartão de crédito e débito, vale-benefício e Pix iniciado por Open Finance ficam pra depois — depois,
   não "nunca": estão na lista da regra (fatos 18, 20, 21).
2. **Quem decide:** na primeira fase o split é opcional pra quem monta o pagamento. No boleto, no QR do Pix que o
   vendedor gera e no Pix Automático, decide o vendedor; na TED, na TEF e no Pix pela chave, decide quem paga. O banco
   é obrigado a estar preparado (fatos 2, 22).
3. **Como o banco sabe o imposto:** quem monta o pagamento informa o IBS, a CBS e a nota; sem essas informações, o
   pagamento segue sem split. Por isso a cobrança (boleto/Pix) tem que estar ligada à nota (fatos 10, 11, 12).

**Fatos:** 2, 10, 11, 12, 18, 20, 21, 22. Legenda (opcional): fato 13 ("os campos na nota fiscal já existem, mas ainda
não são obrigatórios").

**Ressalvas obrigatórias (na fala)**
- "Isso na primeira fase, que ainda não está funcionando, e só em venda de empresa pra empresa." (fatos 20, 46)
- "Cartão fica pra depois, não pra nunca."
- Quem decide: dizer os dois lados (vendedor E comprador), nunca só um.

**Não dizer:** "o cliente pode te obrigar a usar", "você pode recusar" (fato 22 ⚠️), "sem vínculo a empresa é multada"
(não achado, fato 14), grupo YC / evento 110300 / "originador" (jargão), "modelo inteligente / super inteligente"
(fato 38), "todo Pix vai ter imposto separado".

**Chamada da próxima:** "E o que o split tem a ver com o crédito de quem compra? Parte 4." (`proximo`: "PARTE 4: SPLIT E
CRÉDITO")

Estimativa: ~760 caracteres.

## PARTE 4 (ep13): Split e crédito (padrão x simplificado)
**Pergunta:** por que o split importa pra quem toma crédito, e todo split dá crédito?

**Ideias centrais (3)**
1. **O split liga o crédito ao imposto pago:** quando o IBS e a CBS da compra saem pelo split padrão (o do imposto da
   nota), o comprador do regime regular ou do Simples híbrido toma crédito do valor que foi recolhido (fatos 17, 28, 34).
   Ponte em 1 frase com a série Crédito (parte 4: "imposto pago"). Opcional, atribuído: "o governo diz que o split
   garante o crédito de quem compra" (fato 16).
2. **Padrão x simplificado:** existe também o split simplificado: o banco separa um percentual fixo, que não é o
   imposto da nota; ele NÃO dá crédito a quem compra, é opcional e não está na primeira fase; o percentual ainda não foi
   fixado (fato 35).
3. **E se a compra não passar pelo split?** O split é só uma das formas de quitar o imposto (fato 1); a Receita diz que
   o crédito não depende só do split (fato 39). Formato seguro: "a regra liga o teu crédito ao imposto pago na compra; é
   pra isso que existem o split e o recolhimento pelo próprio comprador" — e esse recolhimento é a parte 5.

**Fatos:** 1, 16 (opcional), 17, 28, 34, 35, 39.

**Ressalvas obrigatórias (na fala)**
- "Crédito só toma quem é do regime regular ou do Simples híbrido; Simples no DAS e MEI não tomam." (fato 30; série
  Crédito parte 1)
- "O simplificado não dá crédito a quem compra."
- Formato seguro do fato 39, sem "você perde" e sem "basta a nota".

**Não dizer:** "sem split você perde o crédito", "basta a nota", percentual do simplificado, "simplificado é pro
varejo" (interpretação; usar "percentual fixo, que não é o imposto da nota"), "reduz a alíquota", art. 48 / STF na fala
(o ponto em aberto fica no formato seguro; se quiser, legenda: "a regra da transição ainda está em discussão").

**Chamada da próxima:** "Tem um jeito de o próprio comprador pagar o imposto do fornecedor. Quem pode, e quando vale a
pena pensar nisso? Parte 5." (`proximo`: "PARTE 5: O COMPRADOR PAGA")

Estimativa: ~800 caracteres.

## PARTE 5 (ep14): Recolhimento pelo adquirente (o comprador paga o imposto)
**Pergunta:** enquanto o split não chega, quem compra e quer crédito pode pagar ele mesmo o IBS e a CBS da compra?

**Ideias centrais (3)**
1. **O que é:** o comprador paga o IBS e a CBS da compra direto pro governo, em vez de deixar o fornecedor pagar; esse
   valor quita o imposto daquela compra e vira o crédito dele (fatos 28, 36). Se pagar a mais, a sobra vai pro
   fornecedor (fato 36; "3 dias úteis" só na legenda).
2. **Quem pode:** só quem compra e é do regime regular; o Simples híbrido, "pela regra", também (fato 29). Simples no DAS
   e MEI NÃO têm essa opção (fato 33). Vale inclusive comprando de fornecedor do Simples, mas como isso fica no DAS do
   fornecedor ainda não foi detalhado (fatos 26, 36).
3. **É obrigatório? Não:** é opcional; a Receita e o Comitê Gestor recomendam pra quem vai se creditar, enquanto o split
   não estiver disponível (fato 37, sem dia nem mês). Como pagar (guia, sistema, prazo) e quanto pagar ao fornecedor
   ainda não foi detalhado em regra oficial: combinar com o contador e com o fornecedor (fato 36 ⚠️, fato 50).

**Fatos:** 26, 28, 29, 33, 36, 37, 50.

**Ressalvas obrigatórias (na fala)**
- "Só pra quem compra e é do regime regular ou, pela regra, do Simples híbrido. Simples no DAS e MEI não podem."
- "É opcional: é recomendação, não obrigação."
- "Como pagar e quanto fica pro fornecedor ainda não foi detalhado." (sem isso o comprador pode pagar o imposto E o
  preço cheio ao fornecedor, ou deixar de pagar o fornecedor achando que pode descontar)

**Não dizer:** "a partir de 1º de março" / "março" (fato 37; a data está ligada à cobrança da CBS, fato 49), "pague o
fornecedor sem o imposto" (não há fonte oficial; EY diz só "espera-se"), "é obrigatório", "vale pro MEI/DAS", "vale a
pena" (conselho), "RAD" como sigla na fala (dizer "recolhimento pelo próprio comprador").

**Chamada da próxima:** "Fechando: quando o split começa de verdade e o que a tua empresa faz desde já. Parte 6, a
última." (`proximo`: "PARTE 6: QUANDO COMEÇA")

Estimativa: ~820 caracteres.

## PARTE 6 (ep15): Quando começa e o que fazer agora (fecha a série)
**Pergunta:** o split já está valendo? Quando vai ser obrigatório? E o que a minha empresa faz desde já?

**Ideias centrais (3)**
1. **Onde estamos:** os bancos testam desde outubro de 2026, sem transação de verdade (fato 44); hoje não está
   disponível (fato 46). A Receita e o Comitê Gestor dizem que a primeira etapa começa aos poucos a partir de 2027,
   opcional e só entre empresas, com previsão de terminar em 2028; a expectativa é que os principais bancos ofereçam no
   segundo semestre de 2027 (fato 45). Não tem data pra ser obrigatório: "obrigatório em 2028" é manchete errada. Venda
   pra consumidor e cartão vêm depois, sem data (fato 47). Isso não muda o começo da cobrança da CBS (fato 45/49, sem
   data).
2. **O caixa na prática:** nas vendas pra empresas que passarem pelo split, o imposto sai no dia do pagamento; parcelado,
   sai em cada parcela; antecipou recebível, continua saindo; se faltar, a empresa continua responsável (fatos 7, 40, 41).
   (Excesso volta em até 3 dias úteis, fato 8: legenda se faltar espaço.)
3. **O que fazer agora (checklist):** planejar o caixa das vendas pra empresas; nota com IBS e CBS certinho, porque é
   dela que sai o valor; falar com o sistema e com o banco pra cobrança sair ligada à nota (fato 50). Recap da série em
   1 linha e vizinhos sem data.

**Fatos:** 7, 8 (legenda), 40, 41, 44, 45, 46, 47, 49 (só "não muda a cobrança da CBS", sem data), 50.

**Ressalvas obrigatórias (na fala)**
- "É previsão da Receita e do Comitê Gestor" (toda frase com ano/semestre).
- "Ainda não tem data pra ser obrigatório." / "2028 é o fim previsto da primeira etapa, que é opcional."
- "Vale pras vendas de empresa pra empresa que passarem pelo split." (o checklist de caixa não é pra quem só vende a
  consumidor, na primeira etapa)

**Não dizer:** dia ou mês de qualquer coisa, "obrigatório em 2028", "já está valendo", "ficou pra 2028", qualquer data
da cobrança da CBS, "você vai perder dinheiro", "vale a pena ir pro híbrido".

**Fim da série:** sem `proximo` de parte; o `cta` chama os vizinhos sem prometer data ("DAS ou híbrido? MEI na
reforma? Outros vídeos.").

Estimativa: ~880 caracteres (no limite; cortar primeiro o excesso de 3 dias e o recap; nunca as ressalvas).

---

## Episódios vizinhos (citar só o nome, não detalhar)
Já em `pauta/temas.md`: "Simples Nacional: continuar no DAS ou pagar IBS/CBS por fora"; "MEI na reforma: o que muda (e
o que não muda)"; "A nota fiscal nova: os campos de IBS e CBS" (vínculo da cobrança com a nota, campos YC/evento,
NFS-e); "Ressarcimento de créditos" (sobra de crédito); ep03 (transição 2027/2028, não repetir); série Crédito
(ep06 a ep09, ponte na P4).
Sugestão nova para o Joaquim (não entrou em `temas.md`): "Regimes específicos e o split" (combustíveis, serviços
financeiros, imóveis), só se houver fonte; hoje não há pesquisa (fato 51). A antiga sugestão "Recolhimento pelo
adquirente" virou a parte 5.

## Pendências sem fonte (não usar até conferir)
- **Simples no DAS (vendedor):** como o valor é separado e abatido no DAS/PGDAS-D (parágrafos do art. 45-B da Res.
  CGSN 140, incluído pela Res. CGSN 190/2026, não apareceram nas cópias; DOU oficial não aberto). Fato 26. Reconferir
  antes da P2 e da P5.
- **MEI:** nenhuma norma do split sobre MEI; frase inicial do art. 106, § 1º, da Res. CGSN 140 (destacar ou não IBS/CBS)
  não confirmada. Fato 27. Reconferir antes da P2.
- **Comprador PJ do DAS/MEI na fase 1:** se pode originar/entrar no split. Fato 32.
- **RAD:** forma de pagamento (guia/sistema/prazo) e valor pago ao fornecedor (bruto ou líquido). Fato 36. Reconferir
  antes da P5; se sair regra, a P5 troca "ainda não foi detalhado" pela regra.
- **Manual de Operações 1.1.0** (aprovado pelo ATC 17/2026) não aberto; base = 1.0.1. Fato 48. Reconferir escopo da fase
  1 (arranjos, "B2B opcional") antes da P3.
- **NFS-e:** vínculo pagamento x nota não conferido (fato 13). Na fala só "a cobrança ligada à nota".
- **Regimes específicos:** como o split funciona em cada um (fato 51).
- **Cronograma e art. 48:** reconferir no dia da P6 (e da P4) qualquer ato ou comunicado novo; referendo do acordo do
  STF sobre a cobrança (fato 49) sem resultado localizado.

---

## NOTA DE 02/01/2027 (analista): G4 agora tem regra. Leia antes de fazer a PARTE 5 (ep14)

Fonte: `trabalho/2027-01-02/fatos.md`, item F26-A (pesquisador achou em 02/01 as Res. CGSN 196/2026 e 199/2026).
Detalhe em `trabalho/2027-01-02/analise.md`, seção 3. A série continua com 6 partes.

- **G4 deixou de ser EM ABERTO.** Pelo **§ 2º do art. 45-B da Res. CGSN 140**, na redação da **Res. CGSN 199/2026**
  (DOU 22/12/2026, efeitos a partir de 1º/01/2027; revogou o parágrafo único que a Res. CGSN 196/2026 tinha posto), o
  fornecedor do Simples informa no **PGDAS-D do período de apuração da operação** o valor que o comprador recolheu, e
  esse valor é **deduzido do IBS e da CBS devidos nesse período**. Status: OK (cópia do DOU no clipping do STJ; a
  versão certificada do DOU ainda não foi aberta: reconferir no dia da P5).
- **O que muda na PARTE 5:** na ideia 2, sai "mas como isso fica no DAS do fornecedor ainda não foi detalhado (fatos 26,
  36)"; entra o núcleo "o fornecedor do Simples informa esse valor na declaração do Simples do mês da venda e desconta do
  IBS e da CBS que deve" (frase final a cargo do pesquisador no dia). Fatos da P5: acrescentar F26-A (de 02/01).
- **Continua em aberto (não muda a P5):** G5, como o comprador paga (guia, sistema, prazo) e quanto paga ao fornecedor;
  a P5 mantém "ainda não foi detalhado" para isso. E, para o SPLIT (inciso I), como o valor entra no PGDAS-D: o § 1º só
  por interpretação, NÃO USAR; não dizer "o split abate do DAS".
- **Cuidado novo:** o § 2º fala em PGDAS-D (Simples no DAS). Se vale na compra de MEI, e como o MEI desconta, não tem
  fonte: a P5 diz "fornecedor do Simples no DAS", nunca "do Simples e do MEI" (pendência para o pesquisador).
- **Tamanho da P5:** a regra nova ocupa mais espaço que o "ainda não foi detalhado" antigo (uns 50 caracteres a mais);
  a estimativa passa de ~820 para ~870 (no limite; a voz Jonas faz ~14,7 caracteres/s, então 870 ≈ 59 s). Se passar de
  870, sai primeiro da fala a frase "se pagar a mais, a sobra vai pro fornecedor" (vai inteira pra legenda, junto com os
  "3 dias úteis") e encurta-se a definição da ideia 1; nunca as ressalvas "só regime regular / híbrido pela regra; DAS e
  MEI não podem", "é opcional" e "como pagar e quanto fica pro fornecedor ainda não foi detalhado". Se não couber, o
  analista reavalia no dia (não cortar condição).
- **PARTE 2 (ep11), para registro:** a frase do DAS mudou. Em vez de "como vai funcionar ainda não foi definido", usar
  "a lei já prevê (...) mas como o banco vai separar isso na prática ainda não foi detalhado" (F26-B de 02/01).

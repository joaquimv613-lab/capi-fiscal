# Análise do todo: série "Crédito de IBS/CBS" (30/12/2026)

Analista: leu `CLAUDE.md`, `pauta.md` (propõe 3 partes) e `fatos.md` (54 fatos + fato 55 acrescentado hoje).
Pedido do Joaquim: informação completa, sem quebrar; deixar claro (a) que só toma crédito quem é do regime regular ou
do Simples híbrido e (b) que comprar de fornecedor do regime regular dá crédito maior do que comprar de quem está no
Simples pelo DAS. Os dois pontos estão CONFIRMADOS em `fatos.md` ("Conferência dos pontos do Joaquim").

## DECISÃO: 4 PARTES

A pauta propôs 3. As partes 1 e 2 cabem como propostas (estimativa de ~840 e ~790 caracteres de fala). A parte 3 da
pauta NÃO cabe: regra geral + exceções + condições + fechamento da série passa de ~950 caracteres e teria 3 ideias
pesadas, cada uma com várias ressalvas (uso pessoal só "do sócio", operação isenta, redução, nota, imposto pago, ponto
em aberto do art. 48). Cortar qualquer uma dessas ressalvas faz alguém agir errado (ex.: achar que basta ter a nota, ou
que todo carro da empresa fica sem crédito). Por isso a parte 3 vira **parte 3 (o que gera e o que não gera)** +
**parte 4 (as condições para o crédito valer, quando ele pesa e o fechamento)**. Não há assunto para uma parte 5: o
resto do todo é episódio vizinho (lista no fim).

| parte | nº | slug | selo | pergunta |
|---|---|---|---|---|
| 1 | 06 | `ep06-credito-parte1` | CRÉDITO · PARTE 1 | Quem toma crédito? |
| 2 | 07 | `ep07-credito-parte2` | CRÉDITO · PARTE 2 | De quem você compra muda o crédito? |
| 3 | 08 | `ep08-credito-parte3` | CRÉDITO · PARTE 3 | O que gera crédito e o que não gera? |
| 4 | 09 | `ep09-credito-parte4` | CRÉDITO · PARTE 4 | O que precisa pro crédito valer? |

As partes 2, 3 e 4 entram no topo de `pauta/temas.md` (tarefa do publicador, como manda o `CLAUDE.md`).

---

## MAPA DO TODO (cada ponto com o fato e a parte)

**A. O que é crédito**
- A1. IBS/CBS da compra é descontado do IBS/CBS da venda; não é dinheiro de volta (fatos 1, 2) → P1 (1 frase)
- A2. Crédito de IBS abate IBS; de CBS abate CBS (fato 3) → legenda da P1 ou P3 (não muda decisão de ninguém no vídeo)
- A3. "Crédito amplo" é apelido de mercado (fato 4) → P1 gancho / P3
- A4. Só IBS e CBS; ICMS e ISS seguem regras deles até sumirem; PIS/Cofins extintos (fatos 5, 53) → P3 (ressalva)

**B. Quem toma crédito (o comprador)**
- B1. Regime regular = quem não é do Simples nem MEI; inclui lucro real, presumido, arbitrado (fatos 6, 7, 8) → P1
- B1b. Presumido hoje sem crédito de PIS/Cofins; na CBS passa a ter (fato 9) → P1
- B2. Simples híbrido: continua no Simples, paga só IBS/CBS por fora; toma crédito (fatos 10, 11, 12, 13) → P1
- B2b. Quando: quem optou em 2026 começa no híbrido em 2027; prazo de janeiro já passou; próxima janela em março,
  valendo no 2º semestre de 2027; opção continua até renúncia (fatos 14, 15, 17, 55) → P1
- B3. Simples no DAS: não toma; o IBS/CBS da compra vira custo (fato 19) → P1
- B4. MEI: não toma e não tem a opção do híbrido (fatos 20, 21, 22) → P1
- B5. Consumidor final não toma (fato 23) → fora (óbvio; não muda ação)
- B6. Escolher DAS x híbrido é do contribuinte (fato 18) → episódio próprio; P1 só cita

**C. De quem se compra (tamanho do crédito)** — só para regime regular e híbrido
- C1. Crédito = IBS/CBS destacado na nota (fato 24) → P2
- C2. Fornecedor regime regular: crédito cheio (fato 25) → P2 (ponto b do Joaquim)
- C3. Fornecedor Simples híbrido: igual ao regime regular (fato 26) → P2
- C4. Fornecedor Simples no DAS: só o IBS/CBS que ele paga no DAS, informado na nota, menor (fatos 27, 28) → P2
- C4b. Tamanho exato da diferença: depende da faixa e do ano; sem número oficial (fatos 29, 54) → P2 diz só "menor";
  "muda ao longo da transição" vai na legenda
- C5. Fornecedor MEI: em regra, nenhum crédito (fato 30) → P2
- C6. Pessoa física / não contribuinte: nenhum, salvo crédito presumido (fato 31) → P2
- C7. Créditos presumidos: produtor rural, caminhoneiro autônomo, reciclável, usados pra revenda (fatos 33-37) → P2
  só como "tem casos especiais, como..."; detalhe = episódio próprio sugerido
- C8. Importação de bens: IBS/CBS pago na importação vira crédito (fato 38) → legenda da P2 (só afeta importador;
  importação de serviços não conferida)
- C9. Conta do comprador: preço menos crédito; exemplo R$ 1.000 / R$ 100 / R$ 30 (fato 39) → P2
- C10. Para quem está no DAS ou é MEI, o fornecedor muda o preço, não o crédito (cabeçalho da seção C) → P2

**D. O que gera crédito** — só para regime regular e híbrido
- D1. Regra geral: tudo que a empresa adquire, exceto o que a lei tira (fato 40) → P3
- D2. Máquinas e equipamentos: crédito integral e imediato (fato 41) → P3
- D3. Exemplos: luz, internet, material de escritório, serviços da atividade, com IBS/CBS na nota (fato 42) → P3
- D4. Exceção uso e consumo pessoal: joia, obra de arte, bebida alcoólica, tabaco, arma, recreativo/estético; carro,
  casa, seguro e combustível DO SÓCIO/empregado/parente dados de graça (fato 43) → P3
- D5. Contraexemplo: uniforme, EPI, vale-refeição/alimentação/transporte dão crédito (fato 44) → P3
- D6. Compra imune, isenta, alíquota zero, diferimento, suspensão: sem crédito; com redução: crédito menor (fatos 32,
  45) → P3 (sem setores)
- D7. Prazo de 5 anos e estorno por perda/roubo (fato 46) → NÃO USAR no vídeo (legenda da P4 no máximo)

**E. Condições para o crédito valer**
- E1. Documento fiscal eletrônico idôneo, com IBS/CBS destacado (fato 47) → P4
- E2. Imposto da compra pago: pelo fornecedor, pelo split ou pelo próprio comprador (fato 48) → P4 (ponte ep05)
- E3. Ponto em aberto do art. 48 (fato 49) → P4, só no formato seguro

**F. Linha do tempo**
- F1. Hoje: crédito cheio de restrição; presumido e Simples sem crédito de PIS/Cofins (fato 50) → P3 (1 frase)
- F2. 2026 é teste, recolhimento dispensado para quem cumpre obrigações (fato 51) → P4
- F3. 2027: CBS cobrada pra valer, PIS/Cofins extintos; IBS ainda 0,1% em 2027-2028 (fato 52) → P4 ("em 2027")
- F4. Data exata de 2027 depende do STF (fato 16) → NÃO falar dia nem mês da cobrança
- F5. 2029-2032 ICMS/ISS caem, 2033 extintos (fato 53) → P3 (ressalva de ICMS/ISS, só "até 2033" se precisar)

---

## PENDÊNCIA DO PESQUISADOR: a janela de março entra? → SIM, só o mês

**Decisão: USAR "março" (sem dia), sempre como janela da OPÇÃO pelo híbrido, valendo no segundo semestre de 2027.**

Por quê:
1. A regra da série proíbe dia e mês da **cobrança da CBS/IBS** (1º/03/2027), porque essa data vem de um acordo no STF
   ainda sem referendo do plenário (fato 16). A janela de março é outra coisa: é o **calendário da opção** pelo
   regime regular dentro do Simples, que está na lei (LC 123, art. 13, § 10: semestres que começam em janeiro e
   julho) e na Res. CGSN 190/2026, confirmado pela Receita (fatos 14 e 55; reconferi hoje na notícia oficial da RFB
   de 11/08/2026 e na página do CGIBS). Não depende do STF.
2. Sem essa informação a parte 1 fica quebrada e faz gente agir errado: o empresário do Simples ouve "o híbrido toma
   crédito, vai entrar agora" e (a) acha que ainda dá pra optar em janeiro (o prazo acabou em outubro de 2026), ou
   (b) acha que perdeu a chance até setembro. Dizer "a próxima janela é em março, pra valer no segundo semestre"
   resolve os dois erros. É justamente o "vai entrar agora" do Joaquim, explicado direito.
3. Mês sem dia é o limite que o próprio `fatos.md` deixou para o analista decidir (fato 15).

Condições para usar:
- Falar "em março" e "no segundo semestre de 2027"; nunca dia ("1º de março", "31 de março", "1º de julho").
- Nunca na mesma frase nem na mesma cena que o começo da cobrança da CBS (para não parecer que a CBS começa em
  março). A cobrança continua só "em 2027".
- Falar de "quem já está no Simples": empresa abrindo agora tem prazo próprio (fato 55, ⚠️).
- Para quem já optou: "quem fez a opção em 2026 começa no híbrido em 2027" (sem o mês de outubro, não precisa).
- Validade: a frase só é verdadeira se a parte 1 for ao ar antes de março de 2027. O revisor reconfere a janela no
  Portal do Simples no dia de produzir/publicar (o CGSN já mudou prazo uma vez, fato 15).
- Na legenda do post: "Confira o prazo no Portal do Simples Nacional."

---

## PARTE 1 (ep06): Quem toma crédito
**Pergunta:** a minha empresa pode descontar o IBS e a CBS que vêm nas compras, ou depende do regime?

**Ideias centrais (3)**
1. **Quem toma crédito:** regime regular (quem não é do Simples nem MEI: lucro real ou presumido; o presumido, que
   hoje não tem crédito de PIS/Cofins, passa a ter na CBS) e o Simples híbrido (continua no Simples, só IBS e CBS
   saem do DAS e são pagos por fora). Abertura em 1 frase: crédito é descontar o IBS/CBS da compra do imposto da
   venda; não é dinheiro de volta.
2. **Quem não toma:** Simples no DAS (o IBS/CBS da compra vira custo) e MEI (que também não tem a opção do híbrido).
3. **Quando o híbrido vale:** quem fez a opção em 2026 começa em 2027; quem já está no Simples e não optou só tem a
   próxima janela em março, pra valer no segundo semestre de 2027. Se vale a pena optar: vídeo próprio (só citar).

**Fatos:** 1, 2, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20, 21, 22, 55. Legenda: 3 (IBS só abate IBS).

**Ressalvas obrigatórias (na fala)**
- "Crédito de IBS e CBS só toma quem é do regime regular ou do Simples híbrido. Simples no DAS e MEI não tomam."
- "O MEI não tem a opção do híbrido."
- "Quem não optou ainda, a próxima janela é em março, pra valer no segundo semestre de 2027."
- Escrever "toma/aproveita crédito", não "o crédito é gerado para" (fato: conferência do ponto a).

**Não dizer:** "ainda dá tempo pra janeiro", "vale a pena ir pro híbrido", "o MEI pode ir pro híbrido", "lucro presumido
nunca teve" (use "hoje não tem"), dia de qualquer data.

**Chamada da próxima:** "Tua empresa toma crédito? Então a próxima pergunta é de quem você compra, porque o fornecedor
muda o tamanho do crédito. Parte 2." (`proximo`: "PARTE 2: DE QUEM VOCÊ COMPRA")

Estimativa: ~840 caracteres (cabe; se passar de 900, encurtar o gancho, nunca as ressalvas).

## PARTE 2 (ep07): De quem você compra muda o crédito
**Pergunta:** se a minha empresa toma crédito, quanto eu ganho em cada compra, dependendo de quem me vende?

**Ideias centrais (3)**
1. **O crédito é o IBS/CBS que vem na nota** da compra, e isso só vale pra quem toma crédito (regime regular e
   híbrido); pra quem está no DAS ou é MEI, o fornecedor muda o preço, não o crédito.
2. **A escada do crédito:** fornecedor do regime regular → crédito cheio; do Simples híbrido → cheio também; do Simples
   no DAS → só o IBS/CBS que ele paga dentro do DAS, informado na nota, menor; de MEI ou pessoa física → em regra
   nenhum (casos especiais com crédito presumido, como produtor rural e caminhoneiro autônomo).
3. **A conta do comprador:** comparar preço menos crédito. EXEMPLO (fato 39, valores redondos, "exemplo" na fala e
   na tela): compra de R$ 1.000; regime regular, crédito R$ 100, custo R$ 900; Simples no DAS, crédito R$ 30, custo
   R$ 970.

**Fatos:** 24, 25, 26, 27, 28, 30, 31, 33-37, 39. Legenda: 29/54 ("o valor do crédito de quem compra do Simples muda
conforme a faixa do fornecedor e ao longo da transição") e 38 (importação de bens: o IBS/CBS pago na importação
também vira crédito pra quem é do regime regular).

**Ressalvas obrigatórias (na fala)**
- "Isso vale pra quem toma crédito: regime regular e Simples híbrido."
- "Comprar do Simples no DAS dá crédito, mas menor: só o IBS e a CBS que ele paga dentro do DAS."
- "Comprar do Simples híbrido dá o mesmo crédito do regime regular."
- "De MEI, em regra, não tem crédito." (com "em regra", por causa do frete e dos usados, fato 30)
- "Valores de exemplo."

**Não dizer:** "o Simples não dá crédito nenhum" (errado), percentuais reais (do Simples, do produtor rural, do frete),
"só produtor rural e caminhoneiro" (dizer "como"), "o fornecedor mais barato sai mais caro" sem "pode".

**Chamada da próxima:** "Já sabe quem toma e de quem comprar. Agora: o que entra no crédito e o que a lei deixa de
fora. Parte 3." (`proximo`: "PARTE 3: O QUE GERA CRÉDITO")

Estimativa: ~790 caracteres.

## PARTE 3 (ep08): O que gera crédito e o que não gera
**Pergunta:** das coisas que a minha empresa compra, quais viram crédito e quais a lei deixa de fora?

**Ideias centrais (3)**
1. **A regra geral, o "amplo":** quase tudo que a empresa compra gera crédito: luz, internet, material de escritório,
   serviços, e até máquinas e equipamentos, de uma vez (fatos 40, 41, 42). Hoje o crédito vem cheio de restrição;
   no IBS/CBS ele vira a regra (fato 50). Só IBS e CBS: ICMS e ISS seguem as regras deles até sumirem (fatos 5, 53).
2. **Exceção do uso pessoal:** joia, obra de arte, bebida alcoólica, cigarro, arma, coisa recreativa ou estética, e o
   carro, a casa, o seguro e o combustível DO SÓCIO (ou de empregado e parente) dados de graça. Mas uniforme, EPI e
   vale-refeição do funcionário dão crédito (fatos 43, 44).
3. **Exceção da compra sem imposto:** compra isenta, imune, com alíquota zero, diferimento ou suspensão não traz
   imposto na nota, então não dá crédito; compra com alíquota reduzida dá crédito menor (fatos 32, 45). Sem setores.

**Ressalvas obrigatórias (na fala)**
- "Isso vale pra quem toma crédito: regime regular e Simples híbrido."
- "É crédito de IBS e CBS. ICMS e ISS seguem as regras deles."
- "O carro do sócio", nunca "carro" ou "combustível" solto (fato 43).
- "Quase tudo", nunca "tudo" ou "toda compra".

**Não dizer:** setores com redução, cesta básica, prazo de 5 anos, estorno, "toda compra dá crédito".

**Chamada da próxima:** "Comprou, tem nota... e mesmo assim pode ficar sem crédito. As condições pro crédito valer
estão na parte 4." (`proximo`: "PARTE 4: O CRÉDITO VALE?")

Estimativa: ~760 caracteres.

## PARTE 4 (ep09): O que precisa pro crédito valer (e quando ele pesa)
**Pergunta:** comprei, tenho nota: o crédito já é meu? E quando isso passa a valer dinheiro?

**Ideias centrais (3)**
1. **Nota certa:** nota fiscal eletrônica correta, com IBS e CBS destacados (ou, do Simples no DAS, o valor informado
   na nota) (fatos 47, 28).
2. **Imposto da compra pago:** a regra liga o crédito ao imposto pago na compra, pelo fornecedor, pelo split ou pelo
   próprio comprador (fato 48; ponte com o ep05). Ponto em aberto da transição só no formato seguro (fato 49).
3. **Quando pesa + fechamento:** 2026 é ano de teste; o crédito passa a valer dinheiro quando a CBS começa a ser
   cobrada, em 2027 (fatos 51, 52). Recap da série em 1 linha: quem toma, de quem comprar, o que entra, o que
   precisa. Citar os vizinhos sem data: "sobrou crédito? isso é outro vídeo" e "DAS ou híbrido? outro vídeo".

**Ressalvas obrigatórias (na fala)**
- "Vale pra quem toma crédito: regime regular e Simples híbrido."
- "A regra liga o teu crédito ao imposto pago na compra; é pra isso que existem o split e o recolhimento pelo próprio
  comprador." (formato seguro do fato 49: sem "você perde", sem "basta a nota", sem data)
- "Em 2027", nunca dia nem mês da cobrança.

**Fim da série:** sem `proximo` de parte; o `cta` chama os episódios vizinhos (sem prometer data).

Estimativa: ~820 caracteres.

---

## Episódios vizinhos (citar só o nome, não detalhar)
Já em `pauta/temas.md`: "Simples Nacional: continuar no DAS ou pagar IBS/CBS por fora"; "MEI na reforma";
"Ressarcimento de créditos"; "Aluguel e imóveis na reforma"; "A nota fiscal nova: os campos de IBS e CBS";
"Setores com redução de 60%" / "Profissionais liberais com redução de 30%" / "Cesta básica".
Sugestões novas para o Joaquim/publicador acrescentar:
- "Crédito presumido: quando compra sem imposto na nota ainda dá crédito" (produtor rural, frete, reciclável, usados).
- "Créditos antigos de ICMS, PIS e Cofins: o que acontece com o saldo".
- (opcional) "Importação na reforma: IBS e CBS na importação e o crédito".

## Pendências sem fonte (não usar até conferir)
- Importação de SERVIÇOS gera crédito? (não conferido; fato 38)
- Campos exatos da nota do Simples (NT SE/CGNFS-e 008/2026 e NT 2026.005 não abertas; fato 28): no vídeo só "vem
  informado na nota".
- Percentuais de crédito presumido de 2027 (Portarias Conjuntas 16 e 17/2026 não abertas): não usar.
- Prazo próprio da opção para empresa em início de atividade (só fonte não oficial; fato 55): no vídeo, falar de
  "quem já está no Simples".
- Comparação "hoje quem compra do Simples já tem crédito cheio de PIS/Cofins" (fato 50): não usar.
- Referendo do acordo no STF (fato 16) e situação do art. 48 (fato 49): reconferir antes da parte 4.

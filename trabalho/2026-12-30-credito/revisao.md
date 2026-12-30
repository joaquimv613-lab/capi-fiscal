# Revisão: série "Crédito" (ep06 a ep09), 30/12/2026

Revisor: pesquisador (modo revisão). Base: `fatos.md` (fatos 1 a 55 + fatos 56 a 59 acrescentados hoje nesta revisão)
e `analise.md` (ressalvas obrigatórias de cada parte). Conferi fala, tela, capa e legenda de cada parte.
Reconferi hoje no texto compilado da LC 214 (Planalto, leitor web) os arts. 48, 49 e 57, e a janela de março na Receita.

## Veredito

| parte | arquivo | veredito | fala (`--texto-elevenlabs \| wc -c`) |
|---|---|---|---|
| 1 | `episodios/ep06-credito-parte1.json` | **APROVADO** (com 1 ajuste de tela, já feito) | 888 |
| 2 | `episodios/ep07-credito-parte2.json` | **APROVADO** depois das correções (já feitas) | 894 |
| 3 | `episodios/ep08-credito-parte3.json` | **APROVADO** depois das correções (já feitas). Versão recebida: REPROVADA | 899 |
| 4 | `episodios/ep09-credito-parte4.json` | **APROVADO** depois das correções (já feitas). Versão recebida: REPROVADA | 894 |

Todas as correções foram feitas por mim no JSON (lista abaixo). Nenhuma nova parte é necessária: tudo coube em 600 a 900.
Validade: a parte 1 fala "a próxima janela é em março"; só vale se ela for ao ar antes de março de 2027 (o
publicador confere a data do agendamento). Se for ao ar em março de 2027 ou depois, volta para revisão.

---

## Parte 1 (ep06): quem toma crédito — APROVADO

Conferido e ok:
- "Crédito é descontar o IBS e a CBS da compra do imposto da venda. Não é dinheiro de volta." → fatos 1 e 2 (ressarcimento
  do saldo é outro instituto; a parte 4 cita "sobrou crédito? outro vídeo").
- "Só toma quem é do regime regular ou do Simples híbrido" / "regime regular é quem não é Simples nem MEI, como lucro real
  ou presumido" → fatos 6, 7, 8 (LC 214, arts. 41, § 1º, e 47, caput).
- "O presumido, que hoje não tem crédito de PIS e Cofins, passa a ter na CBS" → fato 9: o lucro presumido (e o arbitrado)
  fica inteiro no regime cumulativo (Lei 10.637, art. 8º, II; Lei 10.833, art. 10, II), sem crédito. A exceção conhecida
  do cumulativo vai no sentido contrário (receitas de empresa do lucro REAL que ficam no cumulativo), não muda a frase.
  "Hoje não tem" (não "nunca teve") está como o analise.md pede. Ok.
- Híbrido: "segue no Simples, só o IBS e a CBS são pagos fora do DAS"; tela "O resto: no DAS" → fato 11.
- "Simples no DAS e MEI não tomam. Pra eles, o imposto da compra vira custo. E o MEI não tem a opção do híbrido."
  → fatos 19, 20, 22.
- "Quem optou em 2026 começa no híbrido em 2027" → fato 15. Sem dia, sem mês da cobrança da CBS, e a cena não fala de
  cobrança da CBS (regra do analise.md cumprida).
- **Janela de março reconferida hoje (fato 59)**: Receita, notícia de 11/08/2026 (Res. CGSN 190/2026): "A opção deverá ser
  realizada entre 1º e 31 de março", efeitos "de 1º de julho a 31 de dezembro"; Portal do Simples (17/04/2026): "no mês de
  março/2027 haverá uma nova oportunidade". Procurei norma ou notícia de nov./dez. de 2026 mudando isso: não há (só o
  prazo de cancelamento até 20/12/2026, já passado). A fala fala só de "quem já está no Simples", mês sem dia: ok.
- Ressalvas obrigatórias do analise.md: as 4 estão na fala ("só toma quem é do regime regular ou do Simples híbrido",
  "Simples no DAS e MEI não tomam", "o MEI não tem a opção do híbrido", "a próxima janela é em março, pra valer no
  segundo semestre de 2027"; usa "toma", não "é gerado para").
- Legenda: fato 3 (IBS só abate IBS) e "Confira o prazo no Portal do Simples Nacional": ok. Capa ok.

Ajuste feito (tela, sem mudar a fala):
- Linha do tempo: "MARÇO · PRÓXIMA JANELA" e "2º SEM. · VALE PRA QUEM OPTAR" não diziam o ano; quem lê só a tela podia
  achar que é março/2º semestre de 2026. Agora: "Março · próxima janela, 2027" e "2º sem. · de 2027, pra quem optar".

## Parte 2 (ep07): de quem você compra — APROVADO depois das correções

Conferido e ok: crédito cheio do regime regular (fato 25); híbrido igual ao regime regular (fato 26); Simples no DAS dá
crédito, mas menor, só o IBS/CBS que ele paga no DAS, informado na nota (fatos 27, 28); MEI/pessoa física "em regra" sem
crédito, com crédito presumido "como" produtor rural e caminhoneiro autônomo (fatos 30, 31, 33, 34, 37); exemplo de
R$ 1.000 / R$ 100 / R$ 900 / R$ 30 / R$ 970 idêntico ao fato 39, com "exemplo" na fala e na tela (selo + nota). Contas
conferidas. Legenda: fatos 29/54 e 38 ok. Ressalvas obrigatórias: as 5 estão na fala.

Corrigido:
1. **Cena `comparacao` trocada por `passos`.** O motor desenha a barra proporcional ao `valor` (`kit/engine.py`,
   `h = maxh * valor / vmax`): 100/100/40 mostrava o crédito do Simples no DAS como 40% do cheio, número sem fonte (fato
   29: não há percentual oficial; depende da faixa e do ano). Pior: o exemplo da cena seguinte usa 30 de 100, então a tela
   se contradizia. Qualquer par de alturas sugere uma proporção, então troquei o modelo: selo "Comprou de quem?", título
   "Fornecedor", passos "Regime regular: cheio / Simples híbrido: cheio / Simples no DAS: menor / Valor vem na nota",
   Capi `apontando` (o `grafico` é de "alta", não combinava mais).
2. "O crédito é o que vem na nota" → "O crédito é o IBS e a CBS que vêm na nota" (o analise.md e o fato 24 dizem IBS/CBS
   destacado; "o que vem na nota" podia ser lido como o valor da nota). Tela: destaque "IBS e CBS da nota".
3. "No DAS ou no MEI, o fornecedor muda o preço, não o crédito" → "Se tua empresa está no DAS ou é MEI, o fornecedor muda
   o preço, não o crédito". A frase original era ambígua: na cena seguinte "no DAS" é o FORNECEDOR, e aqui era o
   COMPRADOR. Card: "Tua empresa no DAS ou MEI · Muda o preço".
4. Para caber em 900: gancho sem "que o outro"; "Comprar do Simples híbrido dá o mesmo crédito" → "Do Simples híbrido, o
   mesmo crédito do regime regular"; "Num exemplo" → "Exemplo"; CTA "o que a lei deixa de fora" → "o que fica de fora".
   Nenhuma ressalva perdida.

## Parte 3 (ep08): o que gera e o que não gera — versão recebida REPROVADA; corrigida, APROVADO

Motivos da reprovação (informação incompleta que muda a resposta; achado ao reconferir o art. 57 hoje, fatos 56 e 57):
1. **Uso pessoal sem a condição do art. 57, § 3º.** Joia, obra de arte, bebida alcoólica e tabaco NÃO são uso pessoal
   quando "comercializados ou utilizados para a fabricação de bens a serem comercializados" (§ 3º, I); arma também não
   quando usada por empresa de segurança (II); recreativo/estético também não quando usado só pelos clientes no
   estabelecimento (III). O gancho "Joia, bebida, carro do sócio, a empresa paga e não vira crédito" e a lista sem
   condição fariam o bar, a joalheria, a tabacaria e a academia acharem que não têm crédito. O fato 43 do fatos.md não
   trazia o § 3º; corrigido no fato 56.
2. **"Vale-refeição dá crédito" sem condição.** O art. 57, § 3º, IV, "h", limita o crédito dos vales ao débito da empresa
   do vale no regime de serviços financeiros (fato 57). Dito solto, faz pensar no imposto da refeição inteira.
3. "Carro, casa, seguro e combustível do sócio [...] dados de graça": a lei diz "de forma não onerosa ou a valor inferior
   ao de mercado" (art. 57, II). Sem o "abaixo do mercado", parece que cobrar um valor simbólico resolve.
4. Tela: "bebida" sem "alcoólica".

Correções feitas:
- Gancho: "Carro do sócio, a empresa paga, e não vira crédito." (tela: pequeno "Carro do sócio").
- Cena "Uso pessoal": "Exceção, uso pessoal, como joia, obra de arte, bebida alcoólica e cigarro. Mas se a empresa revende,
  ou usa pra fabricar o que vende, dá crédito." Tela: "Joia, arte, álcool, cigarro · Sem crédito", card "Revende ou
  fabrica · Dá crédito". Arma e recreativo/estético saíram da fala (a lista é "como", não exaustiva) e foram para a
  legenda com as exceções próprias.
- Cena "Do sócio, de graça": "Carro, casa, seguro e combustível dados ao sócio, empregado ou parente, de graça ou abaixo do
  mercado, não dão. Mas uniforme e EPI do funcionário dão crédito." (uniforme e EPI: art. 57, § 3º, IV, "a" e "b", sem
  condição extra). Tela: "Carro, casa, seguro, combustível · Sem crédito", card "Uniforme e EPI · Dá crédito". As duas
  cenas antigas ("Uso pessoal" e "Do funcionário") viraram estas duas; o vídeo continua com 7 cenas.
- Legenda: + "Joia, obra de arte, bebida alcoólica e cigarro só dão crédito se a empresa revende ou usa pra fabricar o que
  vende." e "Arma e itens recreativos, esportivos e estéticos também são uso pessoal, com exceções próprias, como empresa
  de segurança e uso pelos clientes no estabelecimento."
- Para caber em 900: saiu "Hoje é restrito," (não é ressalva obrigatória; a regra "quase tudo" ficou) e o CTA virou
  "Com nota, ainda pode ficar sem crédito. Veja na parte 4." (a tela do CTA continua igual).
- Fontes do JSON: + art. 57, §§ 1º e 3º.

Conferido e ok: "vale pra quem toma crédito"; "quase tudo" (nunca "tudo"); "É crédito de IBS e CBS, o ICMS e o ISS seguem
as regras deles" (fato 5); luz, internet, material de escritório, serviços, máquina e equipamento "de uma vez", com
imposto na nota (fatos 41, 42); compra isenta/imune/alíquota zero/diferimento/suspensão sem crédito e reduzida com crédito
menor (art. 49 literal + fato 45). Sem setores, sem prazo de 5 anos, sem estorno. As 4 ressalvas obrigatórias estão na fala.
Observação (não reprova): o art. 49, parágrafo único, ressalva os créditos presumidos; a parte 2 já apresenta o crédito
presumido e a fala diz "sem imposto na nota", então não há afirmação errada.

## Parte 4 (ep09): o que precisa pro crédito valer — versão recebida REPROVADA; corrigida, APROVADO

Motivo da reprovação:
- "Segunda condição, o imposto da compra pago", com selo "CONDIÇÃO 2" e legenda "precisa [...] do imposto da compra pago",
  afirma como regra firme algo que o art. 48 (texto literal, fato 58) dispensa "exclusivamente, se não houver sido
  implementada nenhuma" das modalidades (split ou recolhimento pelo adquirente), caso em que basta o "destaque dos
  valores corretos". Como isso fica em 2027 está em aberto (fato 49). É a simplificação que vira erro, e o fato 49 manda
  usar só o formato seguro, sem "você perde" (que é o que "condição" sugere).

Correções feitas:
- Cena 3: selo "Ponto 2", título "Ligado ao imposto pago" (passos iguais). Fala: "Segundo ponto, a regra liga o teu crédito
  ao imposto pago na compra, pelo fornecedor, pelo split, ou pelo próprio comprador. É pra isso que existem o split e o
  recolhimento pelo próprio comprador. Na transição, esse ponto ainda está em aberto." (formato seguro do fato 49 + "em
  aberto", que é a situação descrita nos fatos 49 e 58; sem data, sem "basta a nota", sem "você perde").
- Legenda: "Pro crédito valer, precisa de nota fiscal eletrônica correta, com IBS e CBS destacados." + "E a regra liga o
  crédito ao imposto pago na compra, um ponto que ainda está em aberto na transição."
- Para caber em 900: CTA sem "um pedaço por dia".
- Fontes do JSON: + art. 48.

Conferido e ok: nota fiscal eletrônica correta com IBS e CBS destacados, e do Simples no DAS o valor informado na nota
(fatos 47, 28); "2026 é ano de teste"; "o crédito passa a valer dinheiro quando a CBS começa a ser cobrada, em 2027"
(fatos 51, 52; sem dia nem mês, como manda o fato 16); tela "2026 · ano de teste" / "2027 · CBS cobrada, crédito vale";
CTA cita os vizinhos sem data. As 3 ressalvas obrigatórias estão na fala.

---

## Para o pauteiro / publicador
- O fatos.md ganhou os fatos 56 a 59 (art. 57, § 3º; vales; art. 48 literal; janela de março reconferida).
- Sugestão de episódio vizinho: "Uso pessoal x atividade: quando joia, bebida, arma e academia dão crédito" e "Vales
  (refeição, alimentação, transporte) e o crédito limitado".
- O `ep06-credito-amplo.json` antigo continua na pasta `episodios/`; não foi revisado (o Joaquim pediu para refazer a série).

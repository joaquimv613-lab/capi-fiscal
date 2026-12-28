# Revisão: ep02-precificacao-a-conta (28/12/2026)

## Veredito: APROVADO (com 2 cortes de redação feitos direto no JSON pelo revisor)

Fala conferida via `python3 kit/produzir.py episodios/ep02-precificacao-a-conta.json --texto-elevenlabs`:
846 caracteres depois dos cortes (antes 891). JSON validado.

## Cortes feitos no JSON (para chegar perto de 850 sem perder exatidão)
1. Cena "Exemplo · por fora": "Oitenta de preço, mais vinte somados em cima, separados na nota." ->
   "Oitenta de preço, mais vinte em cima, separados na nota." O sentido continua o mesmo.
2. Cena `comparacao`: "O mesmo valor em reais, sobre uma base menor, dá percentual maior." -> "Base menor, percentual maior."
   A frase anterior já diz "São os mesmos vinte reais", então a ideia do fato 14 (mesma quantia, base menor, percentual
   maior) fica inteira. Continua seguida de "Mas não é imposto maior."

## Matemática (conferida)
- Por dentro: 20/100 = 20%; 100 - 20 = R$ 80. OK (fato 6).
- Por fora: 80 + 20 = R$ 100; 20/80 = 25%; 25% de 80 = R$ 20. OK (fato 7).
- Barras "20% DE 100" = R$ 20 e "25% DE 80" = R$ 20, com a mesma altura (valor 20 e 20). OK.
- Erro: 100 + 25% = 100 + 25 = R$ 125. OK (fato 9).
- Certo: R$ 80 + 25% = R$ 100. OK.

## "EXEMPLO" em toda cena com número
| Cena | Na tela | Na fala |
|---|---|---|
| Gancho (20% / 25%) | `selo_meio` "EXEMPLO" | "Num exemplo, ..." |
| Conta 1 (R$ 100 / 20 / 80) | título "POR DENTRO · EXEMPLO" e nota "IMPOSTO DE EXEMPLO" | "com um imposto de exemplo" |
| Frase por fora (R$ 80 + R$ 20 = R$ 100) | selo "EXEMPLO · POR FORA" | continua o exemplo |
| Comparação (R$ 20 x R$ 20) | selo "EXEMPLO" | continua o exemplo |
| Conta 2, o erro (R$ 100 + 25% = R$ 125) | título "O ERRO · EXEMPLO" | continua o exemplo |
| Frase, o certo (R$ 80 + 25% = R$ 100) | selo "O CERTO · EXEMPLO" | continua o exemplo |
| CTA (2027) | ano real, não é exemplo | Fato 5 (ADCT art. 126) |
| Capa ("EXEMPLO: 20% OU 25%") | tem "EXEMPLO" | — |
Tudo OK, como pede o fato 11a. (Nas cenas `conta` a palavra está no título e não num selo separado, o que atende à regra.)

## Outras regras do fatos.md
- O imposto de exemplo não tem nome de tributo real em nenhum lugar (fala, tela, capa ou legenda). OK (fato 11b).
- "com o mesmo imposto em reais" vem depois de "Vamos supor" e dentro do exemplo; a legenda diz que os números não são
  alíquotas reais. Não dá a entender que o imposto novo custa o mesmo que o antigo. OK (fato 11c).
- O exemplo não está ligado a nenhum ano. OK (fato 11d).
- "Mas não é imposto maior": percentual maior não quer dizer imposto maior. OK (fato 14).
- "imposto contado duas vezes" (fala e tela), em vez de "imposto em cima de imposto". OK (fato 15).
- "O certo é tirar do preço o imposto que saiu", e não "todo o imposto de hoje". OK (fato 16).
- "Na vida real, nem todo imposto sai de uma vez. Na parte 3, a Capi mostra quais saem em 2027.": correto e coerente com o
  ep03, que mostra PIS e Cofins saindo em 2027 (no lugar deles entra a CBS) e o ICMS continuando dentro do preço. "Em 2027",
  sem dia, respeita o adiamento que ainda depende do STF (fato 5). A parte 3 existe e tem o selo "PRECIFICAÇÃO · PARTE 3".
- Sem promessa de resultado ("o erro caro" é um alerta de conta, não uma previsão). Sem alíquota real e sem "ainda não
  tem alíquota". OK (fatos 12, 13, 17).

## Legenda do post
"Num exemplo, 20% de imposto por dentro ou 25% por fora: qual é maior?" /
"A Capi faz a conta e mostra o erro de somar o imposto novo em cima do preço de hoje." /
"Os números são de exemplo, não são alíquotas reais." / linha em branco / 8 hashtags.
OK: uma frase por linha, cada uma terminando em "?" ou ".", linha em branco antes das hashtags, e tem #reformatributaria e
#capifiscal.

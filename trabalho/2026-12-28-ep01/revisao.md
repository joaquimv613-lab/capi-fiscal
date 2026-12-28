# Revisão: ep01-precificacao-por-fora (28/12/2026)

## Veredito: APROVADO (com 4 ajustes de redação feitos direto no JSON pelo revisor)

Fala conferida via `python3 kit/produzir.py episodios/ep01-precificacao-por-fora.json --texto-elevenlabs`:
878 caracteres depois dos ajustes (antes 862). JSON validado.

## Ajustes feitos no JSON
1. Cena `passos`, fala: "junto com custo e lucro" -> "junto com **despesas** e lucro".
   Motivo: no markup entram os percentuais de imposto, despesas e lucro; o custo é a base sobre a qual o markup é
   aplicado, não um item dentro dele. Quem faz precificação percebe. Fato 29.
2. Cena `passos`, fala: "a CBS e o IBS saem do markup" -> "a CBS e o IBS **ficam fora** do markup".
   Motivo: CBS e IBS nunca estiveram no markup, então "saem" estava impreciso. O riscado "CBS E IBS DENTRO DO MARKUP"
   continua certo: mostra o jeito errado, e os passos ("MARKUP SEM CBS E IBS / CHEGA NO SEU PREÇO / SOMA CBS E IBS POR FORA")
   batem com os fatos 14-17 e 30. Os passos não dizem "markup sem imposto", então não sugerem que o ICMS sai do markup
   (coerente com o ep03).
3. Cena "Quando começa": a fala "E quando começa? Esse jeito por fora começa em 2027, com a CBS." virou
   "Esse jeito por fora começa em 2027, com a CBS e um pouquinho de IBS." Na tela, "CBS POR FORA" virou
   "CBS E IBS POR FORA" (18 letras), "EM 2027". A pergunta saiu da fala porque o selo "QUANDO COMEÇA" já faz essa pergunta,
   e assim cabem os caracteres.
   Motivo: a versão antiga não estava errada, mas deixava o IBS sem data, e quem ouvisse podia entender que o IBS
   só vem em 2029 ou 2033. O IBS também entra em 2027, a 0,1% (ADCT art. 127, fato 24), e o ep03 diz isso. "Um pouquinho
   de IBS" não dá percentual (a pauta não quer número no ep01) e segue o ep03. "Em 2027", sem dia nem mês, continua
   certo com o adiamento da cobrança para 1º/03/2027 (homologado em 21/12/2026, ainda sem referendo do Plenário): de
   qualquer forma é 2027 (fato 23).
4. `fontes`: "ADCT arts. 126 e 129" -> "ADCT arts. 126, 127 e 129" (por causa do IBS em 2027).

## Conferência ponto a ponto (depois dos ajustes)
| Trecho | Status | Base |
|---|---|---|
| Gancho: "Tem imposto escondido dentro do seu preço, e a reforma vai tirar ele de lá, aos poucos." | OK, tem "aos poucos" | Fatos 22-25 e lista do que não pode ser dito |
| "Hoje, o ICMS, o PIS e a Cofins vêm embutidos no preço" / "O ICMS entra até no cálculo dele mesmo" | OK, é a frase recomendada; "próprio cálculo" só para o ICMS; não diz "todo imposto" (o IPI fica fora) | Fatos 1-6, 7, 12; LC 87/1996 art. 13 § 1º I; Cartilha CBS |
| Tela "HOJE / ICMS, PIS E COFINS / EMBUTIDOS NO PREÇO" | OK | Fato 4 |
| "A empresa define o valor da mercadoria, e a CBS e o IBS vêm somados em cima, separados na nota." | OK | Fatos 16-21; LC 214/2025 art. 12 |
| "Nenhum dos dois entra no próprio cálculo, nem no do outro." | OK. IBS: CF 156-A § 1º IX (fica fora da própria base e da base da CBS). CBS: CF 195 § 17 (fica fora da própria base e da base do IBS) | Fatos 14, 15, 17 |
| Card "PREÇO VOCÊ DEFINE / + CBS POR FORA / + IBS POR FORA / TOTAL CLIENTE PAGA", nota "SEPARADOS NA NOTA" | OK | Fato 21 |
| Markup: "Hoje, o imposto embutido entra no markup, junto com despesas e lucro" | OK como prática de mercado, sem fórmula | Fato 29 |
| "a CBS e o IBS ficam fora do markup. Você forma o preço sem eles, e soma os dois por fora." | OK, fala só de CBS e IBS (não de "todo imposto") | Fato 30 |
| "começa em 2027, com a CBS e um pouquinho de IBS" | OK, sem dia | ADCT arts. 126 e 127; fatos 22-24 |
| "O ICMS e o ISS continuam embutidos no preço até saírem de vez, em 2033." | OK. ISS "embutido" tem base: o ISS é calculado sobre o preço do serviço (LC 116/2003, art. 7º), então vem dentro dele. O roteiro NÃO diz que o ISS entra no próprio cálculo (fato 13). Extinção em 2033: ADCT art. 129. Coerente com o ep03 ("de 2029 a 2032 vão caindo") | Fatos 13, 24, 25, 28 |
| Tela "ICMS E ISS SÓ SAEM EM 2033" | OK ("saem" = deixam de existir; a fala diz "saírem de vez") | ADCT art. 129 |
| CTA "Na parte 2, a Capi faz a conta com um exemplo. Segue a Capi pra não perder." | OK | — |
| Capa "IMPOSTO ESCONDIDO / NO SEU PREÇO" | OK | — |
| Selo "PRECIFICAÇÃO · PARTE 1" | OK | Pauta |
| Legenda do post | OK: uma frase por linha, pontuação certa, linha em branco antes de 8 hashtags com #reformatributaria e #capifiscal; não promete resultado | Fatos 16-20 |
| Números ou alíquotas | Nenhum (só anos com fonte), como a pauta pede | — |
| Promessa de resultado | Nenhuma | — |

## Observação (não bloqueia, é para o Joaquim saber)
- Simples Nacional: o "por fora" descrito é o regime regular. Empresa do Simples que continuar recolhendo pelo DAS segue
  outra lógica, e esse tema é de outro vídeo (o ep03 já diz "o DAS continua"). Não pus ressalva no ep01 porque a pauta
  deixa o Simples de fora e a frase vale como regra do modelo novo. Se aparecer comentário perguntando, esse é o tema
  de um próximo episódio.

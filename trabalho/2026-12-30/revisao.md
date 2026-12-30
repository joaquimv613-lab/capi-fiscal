# Revisão: ep06-credito-amplo (30/12/2026)

## Veredito: APROVADO COM CORREÇÕES

O roteiro já seguia as frases seguras do `fatos.md` em quase tudo. Não tinha número sem fonte nem data, e não
prometia resultado. Corrigi direto no JSON dois pontos que, para quem trabalha na área, viravam erro por excesso de
simplificação: a frase "hoje o crédito depende de uma lista na lei" (cena 3, fala e tela) e a tela do gancho, que
afirmava sem ressalva que o imposto da compra é jogado fora. Também acrescentei uma ressalva na legenda. As correções
já estão em `episodios/ep06-credito-amplo.json`. O JSON continua válido e a narração
(`kit/produzir.py --texto-elevenlabs`) tem **860 caracteres** (eram 859; a faixa vai de 600 a 900).

## Correções feitas no JSON

1. **Cena 3, fala**: "Hoje, o crédito depende de uma lista na lei. No IBS e na CBS, vira o contrário." passou a ser
   **"Hoje, o crédito vem cheio de restrição. No IBS e na CBS, o crédito vira a regra."**
2. **Cena 3, tela**: o texto riscado "Crédito só da lista" passou a ser **"Crédito restrito"**.
3. **Gancho, tela**: a linha pequena "Imposto da compra" passou a ser **"Tem imposto da compra"**. Na tela fica: TEM
   IMPOSTO DA COMPRA / VOCÊ PAGA E / JOGA FORA. O motor ajusta a largura sozinho (`fit` até CW).
4. **Legenda**: a primeira linha passou a ser "No IBS e na CBS, a regra é: o que a empresa compra pra atividade gera
   crédito." e entrou uma linha nova: "Vale pra quem está no regime regular (o Simples tem regra própria)." O resto
   ficou igual: uma frase por linha, linha em branco antes das 8 hashtags.

### Por que mexi na cena 3 (ponto 1 do pedido)
A frase antiga copiava a redação segura do fato 18, que eu mesmo tinha escrito. Revendo com mais cuidado, ela só vale
por inteiro para o PIS/Cofins do lucro real:
- **PIS/Cofins, lucro real**: aqui o crédito depende mesmo de uma lista, a do art. 3º da Lei 10.637/2002 e da Lei
  10.833/2003. A luz e o aluguel pago a PJ estão nessa lista (fato 18). Nessa parte a frase estava certa.
- **PIS/Cofins, lucro presumido (e Simples)**: não existe crédito nenhum (fato 19, art. 8º, II e III). Dizer que o
  crédito "depende de uma lista" sugere que ele existe.
- **ICMS**: a regra é outra. O crédito é amplo para mercadoria e ativo, com vedações e restrições. A de uso e consumo
  (fato 20, LC 87/1996, art. 33, I, só a partir de 2033) é a mais conhecida. Não é uma lista positiva. Quem é do
  fiscal de ICMS ia apontar o erro.
- **ISS**: não tem crédito (fato 21).

A redação nova se apoia no **fato 3** (OK): a Fazenda diz que hoje há "inúmeras restrições ao creditamento" no ICMS,
no PIS/Cofins e no IPI. Ela vale para todos os casos acima, inclusive o presumido, em que não há crédito. Sobre
"o crédito vira a regra" no IBS e na CBS: a base é a regra geral de não cumulatividade, CF art. 156-A, § 1º, VIII
("excetuadas exclusivamente"), e LC 214/2025, art. 47 (fatos 1 e 5). As exceções aparecem logo depois, na cena 4, e as
condições ficam na mesma cena ("com IBS e CBS na nota") e na cena 5. O "vira o contrário" também saiu porque, sem
o "tudo que é da atividade gera crédito, menos as exceções" do fato 18, não ficava claro o contrário de quê.
O tamanho ficou praticamente igual: 79 caracteres antes e 80 depois.

### Por que mexi na tela do gancho
A fala diz "**Tem** imposto que você paga todo mês, e joga fora", ou seja, uma parte (fatos 18 a 21: ICMS de uso e
consumo, PIS/Cofins do presumido, ISS). A tela dizia "IMPOSTO DA COMPRA / VOCÊ PAGA E / JOGA FORA", que é uma
afirmação geral e está errada para o ICMS da mercadoria e para o PIS/Cofins do lucro real, que já dão crédito hoje.
Com o "Tem", a tela diz o mesmo que a fala.

### Por que mexi na legenda
Pelo fato 5 (LC 214, art. 47, caput), quem apropria crédito de IBS/CBS é o "contribuinte sujeito ao regime regular".
Boa parte do público é do Simples. A fala não tem espaço para essa ressalva (sobram 40 caracteres e cada cena já está
cheia), então ela foi para a legenda, sem entrar na regra do Simples, que é tema de outro episódio. Também troquei
"passa a gerar crédito" por "a regra é: ... gera crédito", para não sugerir que a luz "passa a" dar crédito (fato 18).

## Conferência item a item (versão corrigida)

| Onde | Texto | Confere com | Status |
|---|---|---|---|
| Selo | "CRÉDITO AMPLO" | Fato 5 (apelido de mercado, uso ok) | OK |
| Capa | "Imposto da compra / Vira crédito?" (Capi em dúvida) | É uma pergunta, respondida no vídeo com exceções e condições (fatos 5, 9 e 23) | OK |
| Legenda | "No IBS e na CBS, a regra é: o que a empresa compra pra atividade gera crédito." | Fatos 1 e 5 | OK depois da correção |
| Legenda | "Tem exceções, e o crédito depende de nota certa." | Fatos 9 e 23. Diz "depende de", não "basta" a nota (fato 26) | OK |
| Legenda | "Vale pra quem está no regime regular (o Simples tem regra própria)." | Fato 5 (art. 47, caput) | OK (nova) |
| Legenda | "A Capi explica em um minuto." / 8 hashtags com #reformatributaria e #capifiscal | Não é afirmação fiscal | OK |
| Cena 1, fala | "Tem imposto que você paga todo mês, e joga fora." | Fatos 18 a 21 e a conferência do gancho 1 ("joga fora" ok como figura) | OK |
| Cena 1, fala | "A reforma quer que você desconte isso, no IBS e na CBS." | Gancho 1: usa "desconte" e não "devolver". Diz o que a reforma quer, sem prometer resultado. Fica limitado a IBS e CBS (fato 22) | OK |
| Cena 1, tela | "Tem imposto da compra / Você paga e / joga fora" | Igual à fala | OK depois da correção |
| Cena 2, fala | "Crédito é isso, o imposto da compra é descontado do imposto da venda." | Fato 1, tradução segura | OK |
| Cena 2 | R$ 100 / - R$ 60 / R$ 40 | Fato 31: são os valores sugeridos. A conta fecha (100 - 60 = 40) e não há percentual real. Aparece como exemplo três vezes: selo "EXEMPLO", fala "Num exemplo" e nota "valores de exemplo" | OK |
| Cena 3, fala | "Hoje, o crédito vem cheio de restrição." | Fato 3 (Fazenda: "inúmeras restrições ao creditamento"), com fatos 18 a 21 | OK depois da correção |
| Cena 3, fala | "No IBS e na CBS, o crédito vira a regra." | Fatos 1 e 5 (CF 156-A, § 1º, VIII; LC 214, art. 47). Fica limitado a IBS/CBS, sem "todo imposto" (fato 22) | OK depois da correção |
| Cena 3, fala | "Conta de luz, internet, material de escritório da empresa, com IBS e CBS na nota, geram crédito." | Fato 15 (é a frase segura) e fato 17. Ver ponto 4 abaixo | OK |
| Cena 3, tela | riscado "Crédito restrito"; "No IBS e na CBS"; passos "Comprou pra atividade / IBS e CBS na nota / Gera crédito" | Fatos 3, 5 e 6 (resumo seguro do fato 5) | OK depois da correção |
| Cena 4, fala | "Mas tem exceção, o uso pessoal." | Fato 9 (LC 214, art. 57; conferi no Planalto em 30/12/2026) | OK |
| Cena 4, fala | "Joia, ou o carro do sócio pago pela empresa, não dão crédito." | Fato 9: joia no art. 57, I, "a"; carro do sócio no art. 57, II, e § 1º; vedação no § 5º. Usa "carro do sócio" e não "carro" sozinho | OK. Ver ponto 3 abaixo |
| Cena 4, tela | selo "Uso pessoal" / "Joia, carro do sócio" / "Sem crédito" | Igual à fala | OK |
| Cena 5, fala | "E tem condição, sem nota eletrônica certa, sem crédito." | Fato 23 (LC 214, art. 47, § 1º, II), frase segura | OK |
| Cena 5, fala | "E se o fornecedor não pagar? A regra da reforma liga o teu crédito ao imposto que foi pago na compra. É pra isso que existem o split, e o recolhimento pelo próprio comprador." | Fato 26: é a resposta segura, palavra por palavra. Não diz "você perde o crédito", não diz "basta a nota" e não tem data | OK |
| Cena 5, tela | "Protege teu crédito": "Nota eletrônica certa / IBS e CBS destacados / Imposto pago na compra" | Fato 27 (conclusão prática dos fatos 6, 23 e 24). "Protege" o crédito, sem promessa de pagar menos | OK |
| Cena 6 | "Segue a Capi pra entender a reforma, um pedaço por dia." | Chamado, não é afirmação fiscal | OK |

## Pontos pedidos com atenção

1. **Cena 3, "lista na lei" / "vira o contrário"**: passava do que é seguro. Para o PIS/Cofins do lucro real estava
   certo, mas estava impreciso para o ICMS e errado para o presumido. Corrigido (ver acima).
2. **Cena 5, fornecedor que não pagou**: está igual à frase segura do fato 26. Não tem "você perde o crédito", não tem
   "basta a nota" e não tem data. Aprovado sem mudança.
3. **Cena 4, joia e carro do sócio**: os dois estão no art. 57 (inciso I, "a"; inciso II com § 1º, II). Conferi de novo
   hoje no texto compilado do Planalto, com a LC 227/2026. O § 3º mantém fora da lista o que é usado preponderantemente
   na atividade, mas a exceção não muda nada aqui: "carro do sócio pago pela empresa" é exatamente o caso do inciso II
   (bem fornecido de graça ao sócio). Ressalva menor sobre a joia, que não bloqueia: uma joalheria que compra joia
   para revender tem crédito (fato 10, § 3º, I). A fala está dentro de "o uso pessoal" e o selo da tela diz
   "USO PESSOAL", então o contexto deixa claro que é a joia de uso pessoal. Para um público geral, aceitável.
4. **Cena 3, conta de luz, internet e material de escritório**: nenhuma lei ou regulamento da reforma lista esses
   itens um a um (fatos, seção 4). A base é a regra geral (CF 156-A, § 1º, VIII; LC 214, art. 47), e eles não estão
   entre as exceções do art. 57. A explicação oficial que cita esses exemplos é a do Ministério da Fazenda (Perguntas
   e respostas, pergunta 5: "energia elétrica, material administrativo e serviços de telecomunicação"). É um documento
   da época da PEC, por isso o fato 15 tem ⚠️. A internet entra como "serviços de telecomunicação" e também pelo fato
   17 (serviços em geral). A fala tem as duas travas que o fato 15 pede: "da empresa" e "com IBS e CBS na nota". Não
   diz que esses itens "passam a" dar crédito nem que hoje não dão. Aprovado.

## Checagem dos itens que reprovam
- Número sem fonte: nenhum. Os únicos números são os do exemplo do fato 31.
- Número de exemplo sem aviso: não há. O exemplo aparece três vezes como exemplo.
- Simplificação que vira erro: as duas que havia (cena 3 e tela do gancho) foram corrigidas. O vídeo fala sempre em
  "IBS e CBS", sem "todo imposto" e sem ICMS/ISS virando crédito (fato 22). Não tem "toda compra dá crédito" e não
  tem crédito de IBS abatendo CBS.
- Promessa de resultado: nenhuma. Não tem "vai pagar menos" nem "vai economizar".
- Datas: nenhuma, como pede o fato 30.

## Observações (não bloqueiam)
- O vídeo não diz desde quando vale. É uma escolha da pauta (a transição é outro episódio), e nada na fala diz que
  já está valendo em 2026.
- O regime regular só aparece na legenda. Se um dia sobrar espaço na fala, vale dizer "no regime regular".
- Fonte que não abri hoje: LC 87/1996 no Planalto (https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp87.htm), porque o
  pedido de permissão não foi respondido a tempo. O que digo sobre o ICMS acima vem do fato 20 (LC 171/2019, Senado) e
  da descrição geral da Lei Kandir. Isso não entra no vídeo: a frase nova se apoia só no fato 3.
- O `fatos.md` (fato 18) ainda sugere a frase "hoje o crédito depende de uma lista na lei". Para os próximos
  episódios, use a redação nova ("o crédito vem cheio de restrição") ou deixe claro que se trata do PIS/Cofins do
  lucro real.

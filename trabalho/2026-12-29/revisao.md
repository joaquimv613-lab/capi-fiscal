# Revisão: ep05-split-payment (29/12/2026)

## Veredito: APROVADO COM CORREÇÕES

O roteiro estava correto em quase tudo. A única falha que reprovaria era o ano "2027" na cena 5 (fala e tela): ele
só se apoiava no fato 24 (⚠️), que é uma resposta da Receita à imprensa e não um ato oficial. As correções abaixo
já foram aplicadas em `episodios/ep05-split-payment.json`. O JSON continua válido e a narração tem 879 caracteres
(antes tinha 883; o limite vai de 600 a 900).

## Correções feitas no JSON

1. **Cena 5, fala**: "Em 2027, começa aos poucos, opcional e só entre empresas." passou a ser
   "Vai começar aos poucos, opcional e só entre empresas."
2. **Cena 5, tela**: a linha "2027: opcional" passou a ser "Começa opcional" (15 letras).
3. **Cena 4, tela**: o texto riscado "Imposto parado até a guia" passou a ser "IBS/CBS parado até a guia". Motivo: a
   tela diz "Teu caixa com split" e risca "imposto" sem dizer qual. Isso dava a entender que todo imposto deixa de
   passar pelo caixa, mas ICMS e ISS não entram no split (fato 4). O texto continua com 25 letras.
4. **fontes**: incluí o Comunicado RFB de 30/09/2026 e o Comunicado Conjunto RFB/CGIBS de 24/12/2026, que sustentam
   o "vai começar" (o split ainda não está disponível). O campo só serve de registro, porque o motor não o usa.

### Por que tirei o "2027" (ponto (a) do roteirista)
Procurei em fontes oficiais, em 29/12/2026, algum texto que ligue o início do split a 2027:
- LC 214/2025, art. 35, § 2º: manda fazer uma implementação gradual por ato conjunto e não dá data.
- Decreto 12.955/2026, art. 33: implementação "gradual em, no mínimo, duas etapas", também sem data.
- Ato Técnico Conjunto 5/2026 e Manual de Operações 1.0.1: definem a "Fase 1 (B2B Opcional)", mas não têm cronograma.
- Página Split Payment do CGIBS (atualizada em 21/12/2026): não traz data de início nem de obrigatoriedade.
- Fazenda, abril/2026: implementação "escalonada e opcional, condicionada a ato infralegal posterior", sem ano.
- Fazenda, junho/2026 (publicação da documentação técnica): não traz data de implementação.
- Fazenda, novembro/2026 ("próximos passos"): fala de 2027 só para a reforma em geral, não para o split.
- Comunicado Conjunto de 24/12/2026: recomenda o recolhimento pelo adquirente "até que o split payment seja
  totalmente disponibilizado", sem data.

Conclusão: nenhuma fonte oficial diz que o split começa em 2027. O fato 24 já marcava isso como ⚠️ (só imprensa).
Pela regra da revisão (número sem fonte reprova), o ano saiu. A frase nova ("vai começar aos poucos, opcional e só
entre empresas") tem base no Decreto, art. 33, caput e § 1º, e no Manual, seção 1.2 (fatos 9, 10 e 21). Ela também
deixa claro que o split ainda não está valendo (fatos 22 e 23).

## Conferência item a item (versão corrigida)

| Onde | Texto | Confere com | Status |
|---|---|---|---|
| Título | "Split payment: o IBS e a CBS separados na hora do pagamento" | Fatos 2, 3, 4 e 17 | OK |
| Capa | "Veio menos do que o cliente pagou?" + SPLIT PAYMENT | Seção 6, gancho 3 (a forma recomendada é "do que o cliente pagou", e não "do que você vendeu") | OK |
| Legenda | "Quando o split payment estiver valendo, o IBS e a CBS saem separados na hora do pagamento." | Fato 19a (é a frase segura, sem data) e fatos 4 e 17 | OK |
| Legenda | "Não é imposto novo, muda só o momento." | Fatos 7 e 19b | OK |
| Legenda | hashtags | Não são afirmação | OK |
| Cena 1, fala/tela | "Imagina, você vende pra outra empresa, o Pix cai, e veio menos do que o cliente pagou." / "Venda pra outra empresa", "O Pix caiu", "Veio menos" | Fato 10 (Pix na fase 1, só entre empresas) e fato 3 (o fornecedor recebe o valor líquido). "Imagina" deixa claro que é hipótese, e a cena 5 diz que o split ainda vai começar. Não aparece consumidor nem cartão. | OK |
| Cena 1 | "Isso tem nome, split payment." | Fato 1 (LC 214, art. 27, III) | OK |
| Cena 2 | "Split quer dizer dividir." | Tradução do termo e ideia da pauta | OK |
| Cena 2 | R$ 1.100, R$ 100 de IBS e CBS, R$ 1.000 | Valores fictícios, como sugere a seção 6. Aparecem como exemplo três vezes: no selo "EXEMPLO", na fala ("Num exemplo") e na nota ("valores de exemplo"). A conta fecha: 1.100 - 100 = 1.000. Não tem percentual. | OK |
| Cena 2 | "Na hora, o banco separa ... pro governo" / nota "o banco separa na hora" | Fato 2 (LC 214, art. 31) e fato 17 ("pro governo" é uma simplificação aceita na seção 6) | OK |
| Cena 2 | "Não é imposto novo, é o mesmo IBS e CBS da venda." | Fato 7 (LC 214, art. 4º) | OK |
| Cena 3, fala | "A ideia do governo é fechar brecha pra sonegação e pro mau pagador." | Fato 16 (ver ponto (b) abaixo) e fato 15 | OK |
| Cena 3, fala | "E ligar o imposto pago ao crédito de quem compra." | Fatos 12 e 13 (CF art. 156-A, § 5º, II; LC 214, art. 47). É a formulação que o fato 14 pede. Não diz "sem split perde o crédito". | OK |
| Cena 3, tela | "Por que existe" / "Menos sonegação e mau pagador" / "Liga ao crédito" | O selo "Por que existe" mostra que é objetivo, não resultado garantido. A fala atribui ao governo. | OK |
| Cena 4 | "Sem split, o dinheiro do imposto fica no teu caixa até a guia." | Fato 18 (vale para qualquer tributo apurado por guia) | OK |
| Cena 4 | "Com split, a parte do IBS e da CBS sai na hora." | Fatos 4, 5 e 17 ("a parte" evita dizer que sai sempre o imposto inteiro) | OK |
| Cena 4 | "O imposto é o mesmo, muda o momento." | Fato 19b | OK |
| Cena 4 | "Quem usa esse dinheiro como capital de giro, revisa o fluxo de caixa e o preço." / passos | Fato 19. É uma recomendação, sem promessa de resultado. | OK |
| Cena 4, tela | riscado "IBS/CBS parado até a guia" (corrigido) | Fato 4 | OK depois da correção |
| Cena 5 | "Vai começar aos poucos, opcional e só entre empresas." / "Começa opcional" / "Só entre empresas" (corrigido) | Fatos 9, 10, 21, 22 e 23 | OK depois da correção |
| Cena 5 | "Ainda não tem data pra ser obrigatório." / card "Obrigatório? Sem data" | Fato 21 (nenhum ato fixa data) | OK |
| Cena 6 | "Segue a Capi pra entender a reforma, um pedaço por dia." | É um chamado, não afirmação fiscal | OK |

## Ponto (b): "mau pagador" atribuído ao governo
Pode ficar. A expressão é de Bernard Appy, Secretário Extraordinário da Reforma Tributária do Ministério da Fazenda,
e foi publicada no site oficial da Fazenda: "ao fechar brechas para o mau pagador" (Fazenda, maio/2025, fato 16). O
contexto da fala é reduzir sonegação, inadimplência e fraudes. Quando ele falou, era cargo de governo e a publicação
é oficial, então "a ideia do governo" é uma atribuição correta. A justificativa de abril/2026 vai na mesma linha
(fato 15). O roteiro não usa o "reduz a alíquota para todos" (fato 16 ⚠️), e é por isso que não há promessa de
resultado.

## Checagem dos itens que reprovam
- Número sem fonte: nenhum, depois da retirada do "2027". Os únicos valores são os de exemplo.
- Número de exemplo sem aviso: não há. O exemplo aparece três vezes como exemplo.
- Simplificação que vira erro: corrigida na tela da cena 4. A fala sempre fala em "IBS e CBS". Não há "todo imposto",
  "imposto sobre o Pix", cartão, consumidor final nem data de início.
- Promessa de resultado: nenhuma. O vídeo diz que o imposto é o mesmo e que muda o momento.

## Observações (não bloqueiam)
- O Manual de Operações 1.1.0 (21/12/2026) não foi aberto. A fonte conferida é a 1.0.1 (fato 10). Se a versão nova
  mudar o escopo da Fase 1, a cena 5 teria de ser revista, mas não há sinal disso.
- Narrador: o texto para a ElevenLabs tem "R$ 1.100" e "R$ 1.000". Vale ouvir a prévia para conferir se a leitura
  ficou "mil e cem reais" e "mil reais".

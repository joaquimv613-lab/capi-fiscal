# Pauta: ep02 refeito (28/12/2026)

## Tema
**Precificação parte 2: a conta na prática**

- Origem: pedido direto do Joaquim (não veio de `pauta/ideias.md` nem de `pauta/temas.md`). Refazer do zero, no padrão
  novo, o episódio 2 que tinha sido feito à mão em 21/12/2026. Não existe roteiro antigo no repositório: escrever novo.
- Episódio: **02** (substitui o ep02 feito à mão)
- Slug: **`ep02-precificacao-a-conta`**, arquivo `episodios/ep02-precificacao-a-conta.json`
- Selo: **"PRECIFICAÇÃO · PARTE 2"**
- Encadeamento: pode citar a parte 1 ("na parte 1, a Capi mostrou que o imposto vai pra fora do preço"), mas **tem de
  funcionar sozinho**: repetir em uma frase o que é "por dentro" e "por fora". A parte 3 (transição) já está no perfil,
  então o `cta` pode apontar pra ela (`"proximo": "PARTE 3: A TRANSIÇÃO"`), sem repetir o conteúdo dela.

## Público
Pequeno empresário que forma o próprio preço e quem trabalha com fiscal e contabilidade. Entendeu (ou ouviu falar) que
o imposto vai pra fora, mas quer ver na conta o que acontece com o preço de um produto.

## A pergunta que o vídeo responde
Na prática, com um produto de exemplo, como fica o preço com o imposto por dentro (hoje) e com o imposto por fora
(modelo novo)?

## 3 ângulos de gancho
1. "Somar o imposto novo em cima do preço de hoje é um erro caro." (medo de perder dinheiro / perder venda)
2. "Mesmo produto, mesmo imposto. Por que a alíquota parece maior no modelo novo?" (curiosidade)
3. "Vinte por cento por dentro ou vinte e cinco por fora: qual é maior?" (pegadinha; só funciona se a conta de exemplo
   abaixo for confirmada e dita como exemplo)

## Ideias centrais (máximo 3)
1. **Hoje, por dentro.** Um produto de exemplo com preço redondo (ex.: R$ 100): o imposto já está dentro desse valor,
   então o que sobra pra empresa é menos que R$ 100.
2. **No modelo novo, por fora.** O mesmo produto: o preço sem imposto + o imposto somado em cima = o que o cliente paga.
   Mostrar que a mesma quantia de imposto, calculada por fora, aparece com um percentual maior, porque a base é menor.
   (Isso é matemática do exemplo, não previsão de alíquota.)
3. **O erro comum.** Pegar o preço de hoje (que já tem imposto dentro) e só somar o imposto novo por cima: o preço
   final sobe sem necessidade e o cliente paga imposto em cima de imposto que já estava embutido. Certo: tirar o imposto
   de dentro antes, depois somar por fora.

Sugestão de exemplo para o roteirista (**só ilustração, valores redondos, conta a ser conferida pelo pesquisador**):
um único "imposto de exemplo". Por dentro: preço R$ 100, sendo R$ 20 de imposto (20%) e R$ 80 pra empresa. Por fora:
os mesmos R$ 80 + R$ 20 de imposto = R$ 100; só que R$ 20 sobre R$ 80 é 25%. O erro: R$ 100 + 25% = R$ 125. A vantagem
desse desenho é que **não usa nenhuma alíquota real** e não compara "imposto de hoje x imposto novo" (o que dependeria
de estado, regime e produto e soaria como promessa de "paga mais/paga menos").
Na tela e na fala, deixar claro: **"exemplo"** / **"alíquota de exemplo"** (ex.: selo "EXEMPLO" na cena `conta`).

Dica pro roteiro: duas cenas `conta` com `numero` 1 e 2 (por dentro / por fora), linhas tipo "PREÇO", "IMPOSTO"
(cor imposto), "SOBRA PRA EMPRESA" (cor credito, `total: true`); depois uma `comparacao` ou `frase` com o erro
(destaque_cor alerta). Capi `calculadora` nas contas, `eita` no erro, `piscadinha` na dica certa.

## O que NÃO falar (fica pra outro vídeo)
- **Alíquota oficial "definitiva" da CBS/IBS**: não existe número fechado pra apresentar como "a alíquota". Se aparecer
  algum número real, só como estimativa com fonte e marcado como tal (ver abaixo). Alíquota de referência tem tema próprio.
- **Comparação de quanto o empresário vai pagar a mais ou a menos**: nada de promessa nem previsão.
- **Transição 2027 e 2028** (CBS no lugar de PIS/Cofins, IBS a 0,1%, preço de 2027 em três passos): é a parte 3 (ep03).
- **Crédito na compra** (custo líquido do crédito): mexe muito no preço, mas tem tema próprio ("Crédito amplo").
  Não entrar, pra não passar de 3 ideias.
- **Fórmula completa de markup** com despesas fixas, comissão, frete etc.: grande demais. Só "preço sem imposto + imposto".
- **Alíquotas de ICMS por estado, PIS/Cofins cumulativo x não cumulativo, Simples Nacional, substituição tributária,
  DIFAL, IPI**: fora.
- **Reduções de alíquota (60%, 30%), cesta básica, Imposto Seletivo, split payment**: temas próprios.

## Para o pesquisador (confirmar com fonte oficial)
1. **Que alíquotas podem ir no exemplo sem passar como oficial definitiva.** Recomendação da pauta: um percentual
   redondo e declaradamente fictício (o desenho 20% por dentro / 25% por fora acima). Confirme se isso basta, ou se
   prefere usar um número com fonte. Se usar número real, só com fonte oficial e marcado ⚠️ como estimativa (por exemplo,
   estimativas da alíquota de referência publicadas pelo Ministério da Fazenda, ou o teto/trava previsto na LC 214/2025),
   dizendo na fala que é estimativa e não a alíquota definitiva.
2. **Conferir a matemática do exemplo** (100 = 80 + 20; 20/80 = 25%; 100 + 25% = 125) e se a frase "o mesmo imposto,
   por fora, tem percentual maior porque a base é menor" está correta sem virar erro técnico.
3. Confirmar que, no modelo novo, a CBS e o IBS não entram na própria base (por fora) e que o ICMS entra na própria base
   (por dentro): mesmas fontes da pauta do ep01 (`trabalho/2026-12-28-ep01/pauta.md`). Pode reaproveitar o `fatos.md`
   do ep01.
4. Conferir se a ideia 3 ("somar o imposto novo em cima do preço de hoje faz o cliente pagar imposto em cima de imposto
   embutido") é correta como frase, ou se precisa de ajuste (por exemplo, na transição o ICMS ainda fica dentro do preço:
   o exemplo não pode dar a entender que todo imposto de hoje sai do preço de uma vez; ver ep03).
5. Se a fala citar "hoje" com ICMS, PIS e Cofins juntos dentro do preço, conferir a forma correta de dizer isso pra
   PIS/Cofins (mesmo ponto 2 da pauta do ep01).

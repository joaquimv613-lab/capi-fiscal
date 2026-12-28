# Animação: ep01, precificação parte 1 (28/12/2026)

Comando:
`python3 kit/produzir.py episodios/ep01-precificacao-por-fora.json --narracao trabalho/2026-12-28-ep01/narracao.mp3 --palavras trabalho/2026-12-28-ep01/palavras.json`

Saída: `saida/ep01-precificacao-por-fora/` (mp4 1080x1920, 30 fps, 62,6 s; narração do Jonas com 61,3 s).

## O que conferi
- contato.jpg (o fim de cada cena), capa.jpg, quadros em 8, 17,6, 19, 29,4, 30, 34,2, 40, 44,6, 50 e 61,5 s
  e um close da boca da Capi (2,0 a 2,75 s).
- Giros 3D: o card da conta e os passos entram girando, e a troca de cena gira o quadro inteiro (visto em 17,6 e 30 s).
- Legenda: em maiúsculas, palavra falada em bloco âmbar e sincronizada com a voz.
- Boca da Capi: muda de forma a cada quadro enquanto ela fala.
- Capi: grande e centralizada no gancho e no fim, entra pulando, humores de acordo com o roteiro
  (dúvida, apontando, nota, calculadora, pensando, tchau). Não cobre nenhum texto.
- Nada cortado ou com texto em cima de texto, nada importante abaixo de y≈1500 nem colado na lateral direita.

## Problemas achados na 1ª renderização e o que corrigi
O motor no `main` ainda não aplicava o padrão de 27/12 em todos os modelos. Corrigi em `kit/engine.py`, já que o
CLAUDE.md manda o animador corrigir isso no motor. O `kit/lib.py` não foi mexido e a identidade visual ficou igual.
1. **Layout alinhado à esquerda**: gancho, frase, passos, CTA, cabeçalho e capa saíam encostados à esquerda.
   Agora sai tudo centralizado (inclusive linha do tempo, comparação, selos e cabeçalho). Usei como base o mesmo
   ajuste que está no branch `arte/2026-12-27`, só a parte do `engine.py` (a Capi 3D e as mudanças no `lib.py`
   desse branch ficaram de fora).
2. **Texto em minúsculas**: as linhas da conta ("Preço / você define"), os passos, a nota "separados na nota", os
   itens da linha do tempo e os rótulos das barras saíam com letras minúsculas. Agora sai tudo em MAIÚSCULAS.
3. **Conta, linha do total**: "TOTAL" e "CLIENTE PAGA" ficavam quase encostados. Agora o rótulo e o valor de
   cada linha diminuem juntos até caber com folga (função `par_cabe`).
4. **Nota da conta pequena demais**: "SEPARADOS NA NOTA" passou de 32 para 40 px.
5. **Riscado dos passos**: a linha vermelha (14 px fixa) cobria "CBS E IBS DENTRO DO MARKUP". Agora a espessura
   acompanha o tamanho da letra e dá para ler o texto riscado.

O JSON do episódio não foi alterado: nenhum texto de tela ou fala mudou.

## Outros modelos (confiro se não quebrou nada)
Fiz a prévia do ep02, do ep03 e do ep04 com o motor novo (cópias com outro slug, fora do repositório, sem gastar
crédito do ElevenLabs). Todos os modelos (gancho, frase com card, conta, comparação, passos, linha do tempo e CTA)
saíram centralizados, em maiúsculas e sem texto cortado ou sobreposto.

## Observações (não bloqueiam)
- A fala tem 61,3 s, um pouco acima dos 60 s do padrão. Não dá para ajustar sem gerar outra narração.
- Na cena dos passos, o motor encolhe o conteúdo para caber acima da legenda, então o riscado fica perto de
  y≈430. Isso vem do limite `FIT_TOP` do `lib.py` e acontece igual no ep03 aprovado. O riscado é só apoio visual:
  o título e os passos ficam dentro da faixa.
- Na prévia do ep04, os textos da linha do tempo saem pequenos (o tamanho mínimo é 28 px). Vale o animador do
  ep04 encurtar esses textos.

# Animação — ep05 split payment (29/12/2026)

## Render
`python3 kit/produzir.py episodios/ep05-split-payment.json --narracao trabalho/2026-12-29/narracao.mp3 --palavras trabalho/2026-12-29/palavras.json`
(voz do Jonas reaproveitada, nenhuma narração nova gerada; as 172 palavras bateram com o roteiro, sem AVISO de proporção)

- Vídeo: `saida/ep05-split-payment/ep05-split-payment.mp4`: 1080x1920, 30 fps, 57,4 s (56,1 s de fala + respiro), com áudio
- Capa: `saida/ep05-split-payment/capa.jpg`
- Contato: `saida/ep05-split-payment/contato.jpg`

## O que conferi (contato, capa e quadros em 1,5/2,5/3,5/4/7,6/12/16/20/28/30/33/37/40/41/44/48/50/52/53 s + trocas de cena)
- Texto todo em MAIÚSCULAS e centralizado em todas as cenas, na capa e na legenda: ok.
- Giro 3D: a troca de cena gira o quadro inteiro (borda âmbar, 8,2 s / 23,75 s / 32,3 s) e o card da conta entra girando: ok.
- Legenda palavra por palavra, com a palavra falada no bloco âmbar, sincronizada com a voz: ok.
- Boca da Capi: abre e fecha com a voz (conferido quadro a quadro em 2,0 a 2,4 s) e fica parada no silêncio: ok.
- Capi grande no centro no gancho e no fim, entra pulando em cada cena e reage (susto, calculadora, piscadinha, eita, dúvida, tchau): ok.
- Sem texto cortado ou saindo da tela, sem texto sobre texto e sem cena vazia. A Capi não cobre texto.
- Conteúdo importante entre y≈430 e y≈1450, nada importante colado na direita. O riscado da cena 4 fica em y≈440,
  que é o topo padrão do render (FIT_TOP=430), igual aos episódios anteriores.
- Capa: "VEIO MENOS DO QUE O CLIENTE PAGOU? / SPLIT PAYMENT" + Capi com susto. Legível, ok.

## O que corrigi
1. **"?" da Capi encostando na legenda (cenas 4 e 5)**. O "?" do rosto de dúvida fica acima da cabeça, mais alto do que o
   espaço que o render reserva para a cabeça (250 × escala). Com legenda comprida ele ficava em cima do canto da legenda.
   Aconteceu na cena 5 ("TEM DATA", "OBRIGATÓRIO.") e também na cena 4, porque o "eita" começa com cara de dúvida
   ("IMPOSTO", "MOMENTO."). As bolhas de pensamento do gancho (cara de "pensando" antes do susto) também quase
   encostavam em "VENDE" e "EMPRESA,".
   - Era defeito do modelo de cena, então a correção foi em `kit/engine.py` (`capi_final` + tabela `FX_TOPO`): quando o rosto
     da cena (antes ou depois do momento forte) tem "?" (dúvida) ou bolhas (pensando), a caixa da Capi usada para posicionar
     a legenda sobe o que o efeito ocupa. A legenda sobe junto e, se precisar, o conteúdo encolhe um pouco para caber acima dela.
   - Resultado: folga de uns 20 px entre o "?" ou as bolhas e a legenda. Cenas 4 e 5: legenda em y≈1133 (era 1192). Conteúdo a
     74 % na cena 4 (era 81 %) e 81 % na cena 5 (era 89 %). Gancho: legenda em y≈944 (era 980), texto a 80 % (era 87 %).
     Continua tudo grande e legível. Não mexi em `kit/lib.py`, no JSON, nos textos nem na identidade visual.
   - Outros modelos: medi o layout de ep01 a ep04 com a correção (gancho, frase, conta com dúvida, pensando e eita) e
     renderizei o fim dessas cenas. O "?" e as bolhas agora ficam abaixo da legenda e nada cortou. Cenas sem esses rostos não
     mudam nada. Nos ganchos com "dúvida" (ep01, ep02, ep04) o título ficaria menor (cerca de 74 % a 84 %) se forem
     renderizados de novo. Hoje o "?" desses ganchos cairia em cima da legenda.
2. **Cena 4, riscado acima do título**: é a intenção do modelo `passos`. Primeiro aparece o jeito antigo riscado
   ("IBS/CBS PARADO ATÉ A GUIA", na fala "sem split, o dinheiro fica no teu caixa até a guia"), e quando entra o título
   "TEU CAIXA COM SPLIT" (em vermelho, como o modelo faz quando há riscado) a linha vermelha risca o antigo. A ordem bate
   com a fala, então não alterei.

Nada para commitar (instrução do dia). Os arquivos alterados são `kit/engine.py` e este relatório.

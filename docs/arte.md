# Diário do diretor de arte

## Estado atual (main)
- Desenho vetorial 2D com cairo, 1080x1920, 30 fps, render ~2 min por vídeo de 60s em 2 núcleos.
- Capi desenhada em vetor com gradiente e brilho de "massinha"; fundo papel com grade de pontos em movimento e
  bolhas verde-limão; cards brancos com sombra suave; zoom lento contínuo; cortina limão entre cenas; confete
  nos destaques.

## Fila de ideias
- Capi em 3D de verdade (modelada uma vez em Blender/bpy, renderizada em sprites por pose e reaproveitada).
  Obs.: o `bpy` do PyPI acompanha uma versão fixa do Python (a máquina está em 3.13) e o Cycles em CPU é lento;
  só vale para sprites pré-renderizados. A boca/olhos/sobrancelhas continuariam em vetor por cima.
- Profundidade de campo de verdade no conteúdo (desfocar o que está atrás do card que entrou).
- Números grandes com contagem animada (0 → 0,1%).
- Transição 3D: cena atual "gira" como um cartão para revelar a próxima (simulado com escala + sombra).
- Partículas de poeira/luz flutuando na frente da câmera (bem leves).
- Granulação de filme leve (cuidado: aumenta o tamanho do vídeo no h264).
- Mais objetos na mão da Capi: lupa, carimbo "PAGO", boleto.

## Rodadas

### 2026-12-27 — "Estúdio 3D" + Capi expressiva (branch `arte/2026-12-27`)
Pedido do Joaquim: sair do 2D chapado (profundidade, 3D, luz, reflexo) e deixar a Capi bem mais expressiva.

**Pesquisa**: tendência 2026 de motion vertical = "soft 3D"/massinha (formas arredondadas, luz suave de estúdio,
cenário infinito), chão brilhante com reflexo e materiais com brilho especular. Ferramentas 3D por software
(Blender/bpy, three.js headless) ficaram de fora desta rodada pelo custo em 2 núcleos sem GPU; tudo foi feito
com cairo (vetor) + OpenCV em uint8 (pós-produção por quadro), o que manteve o render rápido.

**O que mudou** (`kit/lib.py`, `kit/engine.py`):
- Cenário de estúdio: parede com luz suave de cima, cantos escurecidos (vinheta), junção parede/chão arredondada,
  chão com linhas em perspectiva. Pré-renderizado uma vez (numpy) e só copiado por quadro.
- Chão espelhado (`FY = 1610`): tudo acima da linha do chão reflete embaixo, com desfoque leve e sumindo com a
  distância (OpenCV, só a faixa de 310 px do chão). A Capi agora pisa no chão (pés em `FY`) e ganha sombra de contato.
- Esferas 3D limão em camadas (fundo desfocado, meio nítido, duas apoiadas no chão com reflexo, primeiro plano
  grande e desfocado) com parallax: a câmera faz um leve movimento "na mão" e cada camada anda numa velocidade.
- Cards, etiquetas e marca-texto viraram blocos 3D: espessura, luz de cima, fio de brilho na borda, sombra suave.
  Marca-texto limão tem brilho (glow). Bolinhas (números, linha do tempo) viraram esferas; barras da comparação
  ganharam lateral e topo em perspectiva. Títulos grandes têm sombra suave; números coloridos grandes têm extrusão.
- Elementos entram "vindo da profundidade" (sobem e crescem de 94% a 100%). Confete gira em 3D. Cortina de
  transição com volume e sombra projetada.
- Capi estilo massinha 3D: gradientes de volume em cada parte, brilhos especulares, sombra da cabeça no corpo,
  bochechas suaves, reflexo que passa pelas lentes dos óculos. Mesma capivara, óculos redondos e gravata limão.
- Capi expressiva: boca sincronizada com a narração (volume do `narr.wav`, com dentinhos de capivara), sobrancelhas,
  piscar (às vezes duplo), olhar que segue o texto que acabou de entrar, cabeça que inclina, reação ("pop") quando
  o humor muda. Humores novos no roteiro: `piscadinha`, `rindo`, `eita`, `duvida`, `bravo`, `estrelinhas`,
  `apontando`, `calculadora`, `nota` (os antigos continuam iguais; tabela em `docs/roteiro.md`).
  `comemora` agora dá pulinhos com brilhos. Folha com tudo: `python3 kit/expressoes.py saida.png`.
- `kit/setup.sh` agora instala `opencv-python-headless`.

**Teste** (ep03-transicao, 65,8 s, 2 núcleos): render completo **109 s antes → 145 s depois**
(limite combinado: ~15 min). Vídeo de teste: `videos/arte-2026-12-27.mp4` (neste branch). Folha de expressões: `docs/capi_expressoes.png`.
A boca lê o `narr.wav`, então funciona igual com a voz ElevenLabs ou com a reserva Kokoro.

**Cuidados/limitações**:
- A Capi continua sendo vetor 2D com sombreamento de massinha, não um modelo 3D de verdade (ver fila).
- O chão ocupa os ~300 px de baixo, onde o TikTok põe a legenda: lá só tem reflexo/decoração, nada importante.
- Esferas de primeiro plano ficam nos cantos (sup. direito e inf. esquerdo) para não cobrir texto.
- Os JSON antigos funcionam sem mudança; `capi_pos` e os humores antigos se comportam como antes.

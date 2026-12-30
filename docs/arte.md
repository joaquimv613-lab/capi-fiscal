# Diário do diretor de arte

## Estado atual
- main: desenho vetorial 2D com cairo, paleta papel/limão, Capi pequena no canto, cortina entre cenas (~2 min de render).
- branch `arte/2026-12-27` (aguardando aprovação do Joaquim): estúdio 3D creme e âmbar com chão espelhado, Capi
  protagonista de massinha com boca sincronizada, legenda estilo TikTok, giros 3D de cards e de cena (~2,5 min de render).

## Paleta "creme e âmbar" (27/12/2026)
| papel | tinta | cinza | destaque (âmbar) | imposto | crédito | alerta | confete |
|---|---|---|---|---|---|---|---|
| #FBF4EA | #23180F | #7A6A5A | #FFB547 | #B8400F | #2E9E6A | #C81D25 | #F28FAD |

Imposto ficou num terracota mais escuro que o #C2410C sugerido, para não se confundir com o âmbar do destaque
(conferido lado a lado nas cenas `conta` e `linha_tempo`). No código, `DESTAQUE` é a cor nova e `LIMAO` virou apelido.
Imagem com a Capi e a paleta: `docs/capi_expressoes.png`.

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
- Esferas 3D (limão, hoje âmbar) em camadas (fundo desfocado, meio nítido, duas apoiadas no chão com reflexo, primeiro plano
  grande e desfocado) com parallax: a câmera faz um leve movimento "na mão" e cada camada anda numa velocidade.
- Cards, etiquetas e marca-texto viraram blocos 3D: espessura, luz de cima, fio de brilho na borda, sombra suave.
  Marca-texto tem brilho (glow). Bolinhas (números, linha do tempo) viraram esferas; barras da comparação
  ganharam lateral e topo em perspectiva. Títulos grandes têm sombra suave; números coloridos grandes têm extrusão.
- Elementos entram "vindo da profundidade" (sobem e crescem de 94% a 100%). Confete gira em 3D. Cortina de
  transição com volume e sombra projetada.
- Capi estilo massinha 3D: gradientes de volume em cada parte, brilhos especulares, sombra da cabeça no corpo,
  bochechas suaves, reflexo que passa pelas lentes dos óculos. Mesma capivara, óculos redondos e gravata.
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

### 2026-12-27 — rodada 2: legenda, giros 3D e Capi protagonista
- **Boca sincronizada com 4 formatos** (fechada, meio aberta, aberta, "o"): volume do `narr.wav` por quadro + brilho
  do som (centróide do espectro) para escolher o "o" nos sons graves; cada formato fica pelo menos 2 quadros.
  Nos silêncios volta a boca da expressão. Funciona com a voz ElevenLabs ou com a reserva Kokoro.
- **Legenda estilo TikTok**: blocos de 2 a 4 palavras (quebra na vírgula/ponto), Inter Black branca com contorno
  marrom e sombra, palavra atual num bloco âmbar 3D que desliza de palavra em palavra e dá um "pulinho".
  Fica logo acima da cabeça da Capi. Tempos reais do ElevenLabs (`--palavras` → `words` no `tl.json`) ou estimados.
  Liga/desliga: `"legenda_na_tela": false` no episódio, `"legenda": false` na cena.
- **Encaixe automático**: antes de renderizar a cena, o kit desenha o fim dela sem a Capi, mede até onde vai o
  conteúdo e, se precisar, encolhe/sobe o conteúdo para caber acima da legenda e da Capi (mínimo 62%).
- **Giros 3D de template**: cards e linhas entram virando como carta (eixo Y nos cards, eixo X nas linhas/títulos),
  com balanço amortecido. O elemento é desenhado numa camada à parte e deformado com `cv2.warpPerspective` (uint8).
- **Troca de cena**: a cortina saiu; agora o quadro inteiro gira em 3D (alternando eixo Y e X) sobre um fundo
  âmbar com "CAPI FISCAL", saída 0,2 s + entrada 0,34 s com balanço.
- **Capi protagonista**: ~1,5x maior (0,74) em pé à direita; no `gancho` e no `cta` fica bem grande no centro (1,2 e 1,1).
  Entra em cada cena com pulo + rodopio (giro no eixo Y) e aterrissa amassando (squash). Luz de contorno âmbar.
- ep03 de teste agora usa humores novos: `apontando` (linha do tempo), `nota` (conta), `calculadora` (passos),
  `piscadinha` (Simples).

### 2026-12-27 — rodada 3: paleta creme e âmbar, Capi e fundo repaginados
- Paleta nova (tabela acima) em todo o kit: gravata, esferas, marca-texto, legenda, transições, confete.
- Capi "mais 100%": cabeça 13% maior (mais chibi), olhos maiores com 3 brilhos e íris em degradê, brilho na armação
  dos óculos, textura de pelo, degradê de massinha mais rico (luz quente, sombra com rebote avermelhado), patinhas e pés
  com dedinhos, oclusão onde perna/corpo e orelhas/cabeça se encostam, orelhas e topete balançando com atraso
  (respiração, pulos, aterrissagem), e de vez em quando ela ajeita os óculos com a patinha (quando está de mãos livres).
- Fundo: luz quente de estúdio, feixe de luz diagonal que cai sobre a Capi com poça de luz no chão, poeira dourada
  subindo, moedas (girando) e notas fiscais desfocadas ao longe, bokeh quente na frente, grade de pontos marrom.
- Render do ep03: com a voz oficial ElevenLabs (`--narracao/--palavras`, 57,7 s de vídeo) **54 s** no total;
  com a voz local Kokoro (65,8 s, inclui gerar a voz) **143 s** (main: 109 s). Limite combinado: ~15 min.
  Folha de expressões: `python3 kit/expressoes.py`. Vídeo de teste no branch: `videos/arte-2026-12-27.mp4` (voz Jonas).

### Próximas ideias
- Capi 3D de verdade em sprites (Blender por software) se o vetor chegar no limite.
- Contagem animada nos números grandes; "cubo" 3D entre cenas como alternativa ao cartão.

### 2026-12-28 — Capi 2.0 (branch `arte/capi-2.0`, aprovada pelo Joaquim em 30/12/2026 e no `main` a partir do ep06)
- Modelo 3D do Joaquim renderizado em sprites (`kit/capi2/gera.py`): 37 humores, 9 bocas em cada um, piscada, tchau e
  comemoração animados e giro 360° de 24 quadros. Luz e cor calibradas pela arte oficial.
- Boca pelo som de cada palavra (tempos do `tl.json`), com siglas soletradas e números por extenso.
- Entrada das cenas com pulo e giro 3D de verdade. Capi antiga: `CAPI=1 python3 kit/produzir.py ...`.

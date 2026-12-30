# Animação: ep06 crédito amplo (30/12/2026)


## VÍDEO FINAL (voz do Jonas), conferência

Rodei `python3 kit/produzir.py episodios/ep06-credito-amplo.json --narracao trabalho/2026-12-30/narracao.mp3 --palavras trabalho/2026-12-30/palavras.json`
(com o `kit/engine.py` já corrigido na prévia, ver abaixo). Saída:
- vídeo: `saida/ep06-credito-amplo/ep06-credito-amplo.mp4`
- capa: `saida/ep06-credito-amplo/capa.jpg`
- contato: `saida/ep06-credito-amplo/contato.jpg`

**Arquivo (ffprobe):** h264 1080x1920, 30/1 fps; áudio AAC 44,1 kHz mono; 58,40 s no total
(0,35 s de entrada + 57,08 s de fala do Jonas + ~1 s de fim). Fala dentro de 40-60 s: ok.
Volume médio -15,6 dB, pico -1,4 dB (sem estourar); fim em silêncio.

**Cenas (tempos do `tl.json`):** gancho 0,35-8,11 | conta 8,11-20,19 | passos 20,19-33,39 | frase 33,39-40,11 |
passos 40,11-54,23 | cta 54,23-58,39. As 161 palavras do `palavras.json` estão todas na linha do tempo.

**Quadros olhados:** contato (fim de cada cena), capa e 14 quadros em tamanho real com as linhas y=480 e y=1500
desenhadas: 1,5 / 5,0 / 8,3 (troca de cena) / 13,9 / 17,0 / 21,5 / 24,2 / 30,0 / 36,0 / 38,5 / 44,0 / 48,0 / 52,0 / 55,5 s,
mais recortes da boca da Capi em 3,25 / 3,55 / 18,0 / 18,95 s.

- **Legenda sincronizada com o Jonas:** em todos os quadros o bloco âmbar está na palavra que o `palavras.json` diz que está
  sendo falada (1,5 "PAGA", 5,0 "DESCONTE", 13,9 "TEM", 21,5 "VEM", 24,2 "CBS,", 36,0 "JOIA,", 44,0 "E", 48,0 "AO",
  55,5 "REFORMA,"; em 30,0 fica em "EMPRESA," na pausa antes de "com"). O áudio do mp4 está deslocado os mesmos 0,35 s
  da legenda (pausa do mp3 em 3,02-3,46 s aparece no mp4 em ~3,42-3,75 s). Legenda grande e legível.
- **Boca da Capi:** aberta em "fora." (3,25 s) e em "quarenta" (18,95 s), fechada na pausa entre as frases (3,55 s). Ok.
- **MAIÚSCULAS e centralizado:** capa, etiquetas, títulos, cards, linhas da conta, passos, selo, cta e legenda. Ok.
- **Giro 3D:** em 8,3 s o quadro inteiro está girando na troca gancho -> conta (borda âmbar), o card da conta entra virando
  e a Capi entra pulando de costas (giro). Passos entram um por um (21,5 / 24,2 / 30,0 e 44,0 / 48,0 / 52,0). Ok.
- **Capi:** grande no centro no gancho (susto, "!" vermelhos abaixo da legenda) e no cta (tchau); nas outras cenas em pé
  no chão, à direita do centro, com calculadora, estrelinhas, gota do eita e bolhas do pensando. Não cobre texto.
- **Zona segura:** conteúdo entre y≈430 e y≈1150 (títulos pequenos em y≈430-450, o topo padrão do render, igual aos
  outros episódios). Abaixo de y=1500 só os pés da Capi e o chão. Legenda mais comprida ("SESSENTA REAIS DE CRÉDITO.")
  vai até x≈1004, o limite padrão.
- **Nada cortado, sem texto sobre texto, sem cena vazia, letra boa.** O "SEM CRÉDITO" em 38,5 s está no meio da
  entrada (marca-texto passando), no fim da cena aparece inteiro (contato).
- **Capa:** "IMPOSTO DA COMPRA / VIRA CRÉDITO?" com marca-texto âmbar, Capi 2.0 grande com o "?" da dúvida. Ok.

**Correções no vídeo final:** nenhuma. Não precisou mexer no JSON nem no motor de novo; vale a correção da prévia
(FX_TOPO/capi_box para a Capi 2.0, abaixo). Pronto para o publicador.

---

# Registro da prévia de layout (antes do mp3 do Jonas chegar)

Na prévia o mp3 oficial do Jonas ainda não chegou (o Joaquim vai mandar), então rodei só
a checagem de layout com a Capi 2.0, usando a voz local (Kokoro). Aquela prévia não era para publicar; o vídeo que vale é o final acima.
Quando o mp3 chegar: copiar para `trabalho/2026-12-30/narracao.mp3` e rodar
`python3 kit/produzir.py episodios/ep06-credito-amplo.json --narracao trabalho/2026-12-30/narracao.mp3 --palavras trabalho/2026-12-30/palavras.json`,
e conferir de novo os quadros com a voz certa (a legenda e a boca passam a usar o tempo real de cada palavra).

## O que rodei
- `python3 kit/produzir.py episodios/ep06-credito-amplo.json --previa`: narração local + `contato.jpg` (62,5 s com a voz local;
  a voz do Jonas tem 57,0 s). Não renderizei o mp4.
- Capa sozinha, sem renderizar o vídeo: `engine.capa(ep, "capa.jpg")` rodado dentro de `saida/ep06-credito-amplo/`.
- Quadros em tamanho real: 35 %, 60 %, 80 % e fim de cada cena, e 0,2/0,4/0,6/0,85 s depois do começo de cada cena
  (entrada com pulo e giro), com as linhas y=480 e y=1500 desenhadas por cima para conferir.
- Saída da prévia: `saida/ep06-credito-amplo/contato.jpg` e `saida/ep06-credito-amplo/capa.jpg`.

## O que conferi
- **Humores do JSON existem na Capi 2.0** (`kit/capi2/estados.json`): susto, calculadora, estrelinhas, eita, pensando
  (cenas), duvida (capa) e tchau (cta, automático). Todos têm sprite. Os rostos de antes do momento forte também:
  pensando (antes do susto), feliz (antes das estrelinhas), duvida (antes do eita), normal (antes do pensando).
- **Capa nova**: Capi 3D grande (escala 1,5) em pé no chão espelhado, com o "?" âmbar da dúvida. Texto "IMPOSTO DA COMPRA /
  VIRA CRÉDITO?" em maiúsculas, centralizado, com marca-texto âmbar, entre y≈580 e y≈745. Etiquetas no topo. Ok.
- Texto todo em MAIÚSCULAS e centralizado em todas as cenas, na capa e na legenda: ok.
- Giro 3D: cards e linhas entram virando, e a troca de cena gira o quadro inteiro (borda âmbar visível na entrada): ok.
- Legenda estilo TikTok com a palavra falada no bloco âmbar, legível: ok. Na prévia os tempos são estimados (voz local).
- Boca da Capi: muda de formato com a voz nos quadros conferidos (na prévia pelo volume; com o mp3 e o `palavras.json`
  ela usa o som de cada palavra).
- Capi entra pulando com giro 360° em cada cena, sem passar por cima da legenda; grande no centro no gancho e no cta.
- Sem texto cortado, sem texto sobre texto, sem cena vazia, a Capi não cobre texto.
- Conteúdo entre y≈430 e y≈1150. O título pequeno do gancho, o "CONTA DE EXEMPLO", o riscado "CRÉDITO RESTRITO" e o
  "PROTEGE TEU CRÉDITO" ficam em y≈430-450, que é o topo padrão do render (FIT_TOP=430), igual aos episódios anteriores
  (ep05 já registrou isso). Nada importante abaixo de y≈1500; ali só a Capi em pé e o chão.
- Lateral direita: a legenda mais comprida ("SESSENTA REAIS DE CRÉDITO.") vai até x≈1004, que é o limite padrão da
  legenda (ela encolhe para caber em 940 px). As bolhas do pensando chegam a x≈1000, mas são decoração.

## O que corrigi
**FX_TOPO/capi_box não batia com os sprites da Capi 2.0** (defeito do motor, corrigido em `kit/engine.py`).
A tabela `FX_TOPO` foi feita para a Capi antiga em vetor e usa os nomes antigos dos rostos ("doubt", "think"). Medindo
os sprites, o topo do que a Capi 2.0 mostra (cabeça + efeitos, em unidades da Capi acima do centro do corpo) é outro:
susto 310 (os "!" vermelhos), pensando 304 (as bolhas), estrelinhas 281, duvida só 279 (o "?" fica ao lado, mais baixo
que no vetor), e fora deste episódio ideia 318, imposto 299, sono 301 e comemora 281. Com a tabela antiga:
- gancho (susto, centro): os "!" ficavam a uns 18 px da legenda e encostavam no "pop" da reação;
- estrelinhas: os brilhos não eram contados (a legenda não subia nada);
- eita e duvida: a legenda subia 43 px a mais do que precisava e o conteúdo encolhia à toa (frase do ep06 ficava a 94 %).

Correção: com a Capi 2.0 (padrão; `CAPI=1` continua usando `FX_TOPO`) o motor mede no sprite o topo do rosto de antes e o
de depois do momento forte (os mesmos que `kit/mascote.py` desenha) e sobe a caixa da Capi só o necessário, com folga de
14 unidades (respiração e "pop") + os 26 px do render.
- `kit/engine.py` linhas 6-7: `import os` e `numpy` explícitos.
- `kit/engine.py` linhas 23-48: `CAPI2`, `topo_sprite()` (mede o sprite, com cache) e `estado_capi2()` (mesma regra de
  escolha de humor do `mascote.desenha`).
- `kit/engine.py` linhas 116-129 (`capi_final`): com `CAPI2` usa o topo dos sprites (menos 10); senão, o `FX_TOPO` de antes.

Resultado no ep06 (legenda y / tamanho do conteúdo, antes -> depois): gancho 889 -> 863 / 73 % -> 68 %;
estrelinhas 1126 -> 1108 / 71 % -> 69 %; eita 1059 -> 1110 / 94 % -> 100 %; pensando 1101 -> 1089 / 79 % -> 77 %;
conta e cta sem mudança. Conferi nos quadros: "!" do susto, brilhos, "?" e bolhas ficam abaixo da legenda com folga,
e o título do gancho continua grande.

**Outros episódios** (medi o layout de ep01 a ep05 com a correção, sem renderizar): só mudam as cenas com
duvida/pensando/eita/susto/estrelinhas. Ganchos com dúvida (ep01, ep02, ep04) ficam com o título maior (63-71 % -> 77-88 %),
porque o "?" do sprite é mais baixo que o do vetor; ganchos com susto (ep03, ep05) encolhem uns 5 %; os outros modelos
(conta, passos, linha_tempo, comparacao, cta) não mudam quando o humor não tem efeito acima da cabeça.

**JSON do ep06**: nenhuma mudança necessária.

## Limites que ficaram anotados
- O `comemora` dá pulinhos (sobe até 70 unidades) e isso não entra na conta da caixa (nem entrava antes). Não é usado no ep06.
- Quadros com a voz do Jonas: refeitos no vídeo final (ver acima).

Nada commitado (instrução do dia). Arquivo do motor alterado: `kit/engine.py`.

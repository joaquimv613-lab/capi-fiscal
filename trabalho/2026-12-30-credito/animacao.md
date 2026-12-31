# Animação — série Crédito

## Parte 1 (ep06-credito-parte1), renderizada em 31/12/2026

Comando: `python3 kit/produzir.py episodios/ep06-credito-parte1.json --narracao trabalho/2026-12-30-credito/narracao-parte1.mp3 --palavras trabalho/2026-12-30-credito/palavras-parte1.json`

Saída: `saida/ep06-credito-parte1/` (mp4 1080x1920, 30 fps, 59,1 s; capa.jpg; contato.jpg).

### O que conferi
- contato.jpg (fim das 7 cenas), capa.jpg e quadros em 1, 3, 9, 17, 27, 33, 40, 46, 50, 52, 55 e 57 s.
- Todo o texto em MAIÚSCULAS e centralizado em todas as cenas; selo "CRÉDITO · PARTE 1" no topo de todas as
  cenas e na capa; capa diz "PARTE 1: TUA EMPRESA TOMA CRÉDITO?"; fim chama a "PARTE 2: DE QUEM VOCÊ COMPRA".
- Giro 3D dos cards/passos visível no meio da entrada (ex.: 33 s, passo "SIMPLES NO DAS" girando).
- Legenda estilo TikTok, palavra falada em bloco âmbar e sincronizada (ex.: "REGIME **REGULAR** É" em 17 s,
  "EM **MARÇO**," em 46 s). Legível, sem encostar no conteúdo.
- Boca da Capi mexendo com a voz (quadros 20,0/20,1/20,2/20,3 s: aberta, meio aberta, fechada).
- Capi grande e no centro no gancho e no fim; nas outras cenas embaixo à direita, sem cobrir texto.
- Conteúdo entre y≈420 e y≈1500; nada cortado, sem texto sobre texto, nenhuma cena vazia.

### O que corrigi
1. **Capa: bolhas do "pensando" em cima do "?" de "TOMA CRÉDITO?".** Defeito do modelo da capa (com 3 linhas
   de texto o bloco descia até o topo da Capi e o modelo não reservava o espaço dos efeitos acima da cabeça).
   Corrigido em `kit/engine.py`, função `capa()`: mede o topo do sprite da Capi (`topo_sprite`, o mesmo usado nas
   cenas) e, se o texto encostar, sobe o bloco até o limite seguro y=480; só diminui a letra se ainda faltar espaço.
   Conferi as capas das partes 2, 3 e 4 e do ep05 com a mudança: todas boas (só a parte 1 precisava subir).
2. **Linha do tempo: texto da 4ª linha ("DE 2027, PRA QUEM OPTAR") ia até x≈965**, colado na direita (botões do
   TikTok). Encurtei os textos no JSON, mesmo sentido, sem mudar a fala nem as afirmações:
   "já começa no híbrido" → "começa no híbrido"; "próxima janela, 2027" → "nova janela, 2027";
   "de 2027, pra quem optar" → "2027, se optar". Agora o bloco vai até x≈925.

### O que sobrou (não bloqueia)
- Na cena 2, o destaque "DESCONTA NA VENDA" entra perto de 9,5 s, um pouco depois de a voz dizer "venda"
  (8,4 s). Está no padrão do modelo (`destaque_em` 0,8); não mexi pela pressa.

## Parte 2 (ep07-credito-parte2), renderizada em 31/12/2026

Comando: `python3 kit/produzir.py episodios/ep07-credito-parte2.json --narracao trabalho/2026-12-30-credito/narracao-parte2.mp3 --palavras trabalho/2026-12-30-credito/palavras-parte2.json`

Saída: `saida/ep07-credito-parte2/` (mp4 1080x1920, 30 fps, 58,9 s; capa.jpg; contato.jpg).

### O que conferi
- contato.jpg (fim das 6 cenas), capa.jpg e quadros em 6,5 / 8 / 10 / 12 / 14 / 18 / 19 / 20,5 / 24 / 30 / 31 /
  34,5 / 36 / 38 / 43,5 / 44 / 47,5 / 50 / 51 s.
- Tudo em MAIÚSCULAS e centralizado; selo "CRÉDITO · PARTE 2" no topo de todas as cenas e na capa; capa
  "PARTE 2: O FORNECEDOR / MUDA O CRÉDITO"; fim chama "PARTE 3 · O QUE ENTRA E O QUE FICA DE FORA".
- Giro 3D de cards, passos e linhas da conta; legenda TikTok sincronizada, palavra falada em bloco âmbar.
- Boca da Capi mexendo (20,0/20,1/20,2/20,3 s: aberta, meio, fechada, meio). Capi grande no centro no gancho e
  no fim; nas outras cenas embaixo à direita, sem cobrir texto. Nada cortado, nada sobre texto, nenhuma cena vazia.
- Conteúdo entre y≈480 e y≈1500; cards e passos vão até x≈920.

### O que corrigi
1. **Elementos entrando fora da hora da fala** (layout de tempo, sem mudar texto):
   - Cena 2: o card "TUA EMPRESA NO DAS OU MEI / MUDA O PREÇO" aparecia logo no início, antes de a voz falar
     disso (12,3 s), e "E SIMPLES HÍBRIDO" entrava depois do destaque. Agora: linhas com `em` 0,1 e 0,18,
     destaque "IBS E CBS DA NOTA" com `destaque_em` 0,36 e card com `em` 0,62.
   - Cena 3: os passos entravam bem atrasados (o 1º só depois de "crédito cheio"). Passos com `em` 0,06 / 0,17 /
     0,42 / 0,86.
   - Cena 4: "PRESUMIDO" aparecia antes de "EM REGRA, SEM CRÉDITO". Agora `destaque_em` 0,35 e card `em` 0,48.
   - Cena 5 (conta): linhas com `em` 0,25 / 0,36 / 0,52 / 0,63, entrando junto com cada valor falado.
   Arquivo: `episodios/ep07-credito-parte2.json`.
2. **Defeito do modelo `frase`** (`kit/engine.py`, `m_frase`): o `docs/roteiro.md` diz que itens de lista aceitam
   `"em"`, mas as `linhas` do `frase` só aceitavam texto puro. Agora cada linha pode ser texto ou
   `{"texto": ..., "em": ...}`; quem usa texto puro continua igual (parte 1 e episódios antigos não mudam).

### O que sobrou (não bloqueia)
- O destaque "IBS E CBS DA NOTA" quebra em 2 linhas ("IBS E CBS DA" / "NOTA"); legível, não mexi no texto.
- A legenda do motor (`kit/lib.py`, fora do meu escopo) com 3-4 palavras longas vai até x≈1000
  (ex.: "NOVECENTOS E SETENTA."). É o padrão aprovado e igual à parte 1.
- Na capa o realce âmbar de "MUDA O CRÉDITO" vai de x≈85 a x≈995 (padrão da capa, simétrico; na grade do
  perfil não há botões por cima).

## Parte 3 (ep08-credito-parte3), renderizada em 31/12/2026

Comando: `python3 kit/produzir.py episodios/ep08-credito-parte3.json --narracao trabalho/2026-12-30-credito/narracao-parte3.mp3 --palavras trabalho/2026-12-30-credito/palavras-parte3.json`

Saída: `saida/ep08-credito-parte3/` (mp4 1080x1920, 30 fps, 63,0 s; capa.jpg; contato.jpg).

### O que conferi
- contato.jpg (fim das 7 cenas), capa.jpg e quadros em 9,5 / 13 / 19,8 / 23 / 30 / 33,5 / 35,6 / 38 / 45,5 /
  47,3 / 49 / 56 s.
- Tudo em MAIÚSCULAS e centralizado; selo "CRÉDITO · PARTE 3" em todas as cenas e na capa; capa
  "PARTE 3: A EMPRESA PAGA / VIRA CRÉDITO?" (vai até x≈935, sem encostar na Capi); fim chama
  "PARTE 4 · TEM NOTA E MESMO ASSIM PODE FICAR SEM CRÉDITO".
- Giro 3D de cards e passos; legenda sincronizada com a palavra em âmbar; boca da Capi mexendo (aberta em 13,
  19,8, 23 e 38 s, fechada em 9,5 s). Capi grande no centro no gancho e no fim, embaixo à direita nas outras.
- Conteúdo entre y≈480 e y≈1500, cards até x≈920; nada cortado, sem texto sobre texto, nenhuma cena vazia.

### O que corrigi
1. **Tempo de entrada dos elementos** (mesmo problema da parte 2; texto não mudou), em `episodios/ep08-credito-parte3.json`:
   - Cena 2: linha "QUASE TUDO" `em` 0,36, destaque "GERA CRÉDITO" 0,48, card "SÓ IBS E CBS" 0,57 (antes o
     card aparecia no começo, antes da fala).
   - Cena 3: passos `em` 0,03 / 0,16 / 0,32 / 0,52, junto com "luz, internet, material, serviços, máquina".
   - Cena 4: linhas 0,21 / 0,37, "SEM CRÉDITO" 0,5, card "REVENDE OU FABRICA · DÁ CRÉDITO" 0,66 (antes o
     "DÁ CRÉDITO" aparecia antes da exceção).
   - Cena 5: linhas 0,03 / 0,11, "SEM CRÉDITO" 0,63 (no "não dão"), card "UNIFORME E EPI" 0,76.
   - Cena 6: passos 0,04 / 0,19 / 0,31 / 0,76 ("reduzida" só no fim, quando a voz fala).
   Usa o `em` em linhas do `frase` que passou a funcionar na correção da parte 2.

### O que sobrou (não bloqueia)
- **Duração 63,0 s** (narração oficial de 61,7 s + respiro final): passa um pouco dos 60 s do padrão. O texto
  é aprovado e a narração não pode ser regerada, então não mexi.
- Nas cenas 4 e 5 o bloco vermelho "SEM CRÉDITO" fica a ~10 px da 2ª linha ("ÁLCOOL, CIGARRO" /
  "SEGURO, COMBUSTÍVEL"): próximo, mas sem sobrepor.
- Legenda com palavras longas vai até x≈1000 (padrão do `kit/lib.py`, igual às partes 1 e 2).

## Parte 4 (ep09-credito-parte4), renderizada em 31/12/2026

Comando: `python3 kit/produzir.py episodios/ep09-credito-parte4.json --narracao trabalho/2026-12-30-credito/narracao-parte4.mp3 --palavras trabalho/2026-12-30-credito/palavras-parte4.json`

Saída: `saida/ep09-credito-parte4/` (mp4 1080x1920, 30 fps, 57,8 s; capa.jpg; contato.jpg).

### O que conferi
- contato.jpg (fim das 6 cenas), capa.jpg e quadros em 10,2 / 13,5 / 16,0-16,3 / 17 / 24,6 / 26,5 / 30 / 36,6 /
  39 / 42,6 / 46 / 51 s.
- Tudo em MAIÚSCULAS e centralizado; selo "CRÉDITO · PARTE 4" em todas as cenas e na capa; capa
  "PARTE 4: TEM NOTA, / O CRÉDITO VALE?". Fecha a série: cena "A SÉRIE TODA" (quem toma, de quem comprar, o que
  entra, o que precisa) e fim "SEGUE · SOBROU CRÉDITO? DAS OU HÍBRIDO?", sem chamar parte 5.
- Giro 3D de cards, passos e itens da linha do tempo; legenda sincronizada, palavra em âmbar; boca da Capi mexendo
  (16,0/16,1/16,2/16,3 s). Capi grande no centro no gancho e no fim; nas outras cenas embaixo à direita.
- Conteúdo entre y≈480 e y≈1500; nada cortado, sem texto sobre texto, nenhuma cena vazia.

### O que corrigi (em `episodios/ep09-credito-parte4.json`)
1. **Linha do tempo passava da direita**: "2027 · CBS COBRADA, CRÉDITO VALE" ia até x≈955 e deixava a letra dos
   dois itens pequena (36 px). Mantive o título "QUANDO PESA", pus o selo verde "CRÉDITO VIRA DINHEIRO" no topo da
   cena e o item ficou "2027 · CBS COBRADA" (mesmo sentido da fala: o crédito passa a valer dinheiro quando a CBS
   começa a ser cobrada, em 2027). Agora o bloco vai até x≈845 e a letra voltou a 44 px.
   (Tentei antes o título "QUANDO O CRÉDITO VALE", mas ele ia de x≈80 a x≈995; descartado.)
2. **Tempo de entrada** (mesmo ajuste das partes 2 e 3): cena 2 card "CONDIÇÃO 1" `em` 0,28, linhas 0,36 / 0,45,
   destaque "IBS E CBS DESTACADOS" 0,52; cena 3 passos 0,3 / 0,37 / 0,43 (junto com "pelo fornecedor, pelo split,
   pelo próprio comprador"); linha do tempo 0,21 / 0,47; cena 5 passos 0,22 / 0,4 / 0,63 / 0,8.

### O que sobrou (não bloqueia)
- Card "CONDIÇÃO 1": o "1" em âmbar sobre o card branco tem pouco contraste; legível.
- Na capa o realce de "O CRÉDITO VALE?" vai de x≈85 a x≈995 (padrão da capa, igual à parte 2).
- Legenda com palavras longas vai até x≈1000 (padrão do `kit/lib.py`).

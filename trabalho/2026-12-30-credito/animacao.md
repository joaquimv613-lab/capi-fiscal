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

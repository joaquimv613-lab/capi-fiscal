# Animação: ep04-iva-dual (28/12/2026)

Renderizado com a narração oficial (ElevenLabs, Jonas):
`python3 kit/produzir.py episodios/ep04-iva-dual.json --narracao trabalho/2026-12-28/narracao.mp3 --palavras trabalho/2026-12-28/palavras.json`

- Vídeo: `saida/ep04-iva-dual/ep04-iva-dual.mp4`, com 60,1 s, 1080x1920 e 30 fps
- Capa: `saida/ep04-iva-dual/capa.jpg` ("CBS E IBS / POR QUE DOIS?", Capi com dúvida)
- Contato: `saida/ep04-iva-dual/contato.jpg`

## O que conferi
Olhei o contato.jpg, a capa, quadros em 1,2 / 8 / 14,8 / 24 / 36 / 41 / 50 / 53 / 55,3 / 58,5 s, a troca de cena em 15,6 s
e seis quadros seguidos do rosto da Capi.
- Texto todo em MAIÚSCULAS e centralizado em todas as cenas, inclusive o título e os itens da linha do tempo.
- Giro 3D: os cards e as linhas entram girando, e a troca de cena gira o quadro inteiro (conferido em 15,6 s).
- A legenda TikTok acompanha a fala palavra por palavra, com a palavra falada no bloco âmbar. Fica entre y≈980 e 1190
  e não encosta em nenhum texto.
- Boca da Capi: muda de forma quadro a quadro com a voz ("o", aberta, dentes). Ela entra pulando ou girando em cada
  cena e reage no fim (piscadinha na linha do tempo, tchau no CTA).
- Nada importante abaixo de y≈1500. Nenhum texto cortado, sobreposto ou coberto pela Capi, e nenhuma cena vazia.
- Cores: CBS/IBS e União/estados em terracota (imposto), "só sobre o que acrescenta" em verde e "ALÍQUOTA NÃO"
  em terracota.

## O que corrigi (só no JSON; motor e lib não foram mexidos)
1. **Linha do tempo com letra pequena.** Os itens saíam com 32 px (o mínimo do modelo é 28). Encurtei os textos
   mantendo o sentido revisado pelo pesquisador, e agora saem com 42 px:
   - 2027: "PIS e Cofins saem, entra a CBS" → "PIS e Cofins → CBS" (o título da cena é "QUEM SAI DE CENA")
   - 2027: "IPI vai a zero pra quase tudo" → "IPI zera pra quase tudo" (continua "pra quase tudo", não diz que o IPI acaba)
   - 2033: "ICMS e ISS saem, fica o IBS" → "ICMS e ISS → IBS"
2. **Cena "O que é IVA" encolhida.** Com o selo, o card e 3 linhas, o ajuste automático reduzia a cena a 76%, e o
   rótulo do card ficava com uns 30 px. Tirei o selo "O que é IVA", que repetia o texto principal ("Imposto sobre valor
   agregado"). Agora a escala é 87%.

## Observações
- O item mais largo da linha do tempo ("IPI ZERA PRA QUASE TUDO") termina em x≈970, dentro da margem do motor
  (RX=990), na mesma altura do card da cena "Por que dual". Dá para conferir no app se encosta nos ícones do TikTok.
- A cena CTA também é reduzida pelo ajuste automático (78%), mas "SEGUE" e as linhas continuam grandes e legíveis.
- A fala e a narração não mudaram, então não foi preciso gerar outra narração.

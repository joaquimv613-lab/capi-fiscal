# Narração do ep11 (Split payment, parte 2), 02/01/2027

Voz: ElevenLabs "Jonas" (voice_id wTABSOIKENuRDeLiHYDF), modelo eleven_v4, 1 geração só.

| item | valor |
|---|---|
| texto | texto_el.txt (867 caracteres, 166 palavras) |
| duração | 56,24 s |
| créditos | 867 (1 por caractere) |
| flow_id | ccythzq6Si707ttXVPwa (nome "Capi Fiscal ep11") |
| node do áudio | U88gKHVNXruzj2yswrS1 |
| tempos | palavras.json (transcrição eleven_scribe_v1, node 8Ans06XOfdtgLkfcU0aD): 166 palavras, bate palavra por palavra com o texto |

## Status: PLANO B, parado na etapa 5 (narrador)
elevenlabsusercontent.com e storage.googleapis.com continuam bloqueados (403) nesta máquina.
O mp3 do ep10 (flow naRAnTWvzDPS11P5hIX5, ver trabalho/2027-01-01/narracao.md) também ainda não chegou.
Foi pedido ao Joaquim que baixe os dois mp3 (ep10 e ep11) pelos flows e mande na conversa.
Quando chegar: copiar para `trabalho/2027-01-02/narracao.mp3` e seguir com
`python3 kit/produzir.py episodios/ep11-split-parte2.json --previa --narracao trabalho/2027-01-02/narracao.mp3 --palavras trabalho/2027-01-02/palavras.json`,
depois animador e publicador. A parte 2 só pode ser agendada DEPOIS da parte 1 (ep10).

## Motor (animador, 02/01/2027)
- `m_conta`: selo + título agora aparecem juntos (antes o selo sumia; afetava ep10 cena 2 e ep11 cena 3).
- `m_conta`: quando rótulo e valor lado a lado ficariam abaixo de 48 px, o card empilha (rótulo em cima, valor embaixo).
  Só as cenas 3 e 5 do ep11 caem nisso; lado a lado ficou idêntico ao anterior (ep04 comparado pixel a pixel).
- `m_passos`: 4 passos + riscado (ep10 cena 4) deixavam a legenda encostada no 4º cartão; cartões ficam um pouco mais baixos só nesse caso.
- Conferido com áudio mudo + tempos reais; boca da Capi só dá para conferir no render final.
- Pendente (não bloqueia): ep11 cena 2, destaque quebra em "FORA DA 1ª / ETAPA".

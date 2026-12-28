# Animação: ep02, precificação parte 2, a conta na prática (28/12/2026)

Comando:
`python3 kit/produzir.py episodios/ep02-precificacao-a-conta.json --narracao trabalho/2026-12-28-ep02/narracao.mp3 --palavras trabalho/2026-12-28-ep02/palavras.json`

Saída: `saida/ep02-precificacao-a-conta/` (mp4 1080x1920, 30 fps, 58,8 s, narração do Jonas), `capa.jpg`, `contato.jpg`.

## O que conferi
- contato.jpg (o fim de cada cena), capa.jpg e quadros em 3, 12, 21, 26,2, 27,5, 29, 30, 34, 40, 41,5, 45, 48 e 55 s.
  Também tirei uma tira da boca da Capi (1,0 a 1,5 s) e uma da troca de cena (16,45 a 16,85 s).
- Maiúsculas e centralizado: todo texto de tela, selos, cabeçalho, rótulos das barras e legenda saem em MAIÚSCULAS e centralizados.
- Giros 3D: o card da conta e as linhas entram girando, e a troca de cena gira o quadro inteiro.
- Legenda: sincronizada com a voz, palavra falada no bloco âmbar, sempre legível. Em alguns quadros o bloco âmbar
  aparece no meio do caminho entre duas palavras. É a animação de deslizar de uma palavra para a outra e dura uma fração de segundo.
- Boca da Capi: muda de forma quadro a quadro enquanto ela fala (aberta, fechada, dentinhos).
- Capi: grande no centro no gancho e no fim, entra pulando, humores certos (dúvida, calculadora, nota, apontando,
  eita com gota de suor, piscadinha, tchau). Não cobre nenhum texto.
- **EXEMPLO visível em toda cena com número**: gancho (selo EXEMPLO), conta 1 ("POR DENTRO · EXEMPLO" + nota
  "IMPOSTO DE EXEMPLO"), por fora (selo "EXEMPLO · POR FORA"), comparação (selo EXEMPLO), conta 2 ("O ERRO · EXEMPLO"),
  o certo (selo "O CERTO · EXEMPLO") e capa ("EXEMPLO: 20% OU 25%"). O CTA não tem número de exemplo (só "2027").
- Nada cortado, nada de texto sobre texto, nada importante abaixo de y≈1500 nem colado na lateral direita.
  O conteúdo começa em y≈430 a 450 (o limite `FIT_TOP` do motor), igual ao ep01 aprovado.

## Problemas achados na 1ª renderização e o que corrigi
1. **Cena da comparação vazia por ~5 s** (25,4 a 31,4 s): as barras só subiam com 60% da cena, e até lá a tela ficava
   só com o título. No JSON coloquei `"barras_em": 0.12`. Agora as barras sobem logo em "vinte reais", antes de "Só que, por fora...".
   Nenhum texto foi mudado.
2. **Linha de total da conta ignorava a `cor` do JSON** (defeito do modelo `conta` em `kit/engine.py`): o "R$ 125" do
   erro (cor alerta) e o "R$ 80" que sobra (cor crédito) saíam em marrom, e o total errado de R$ 125 soltava **confete**,
   como se fosse uma comemoração. Agora o valor do total usa a cor da linha, e o total com cor `alerta` não solta
   confete. O total sem `cor` continua igual (marrom e com confete). O total do ep01 não tem `cor`, então o ep01
   não muda nada.

O `kit/lib.py` não foi mexido e a identidade visual continua a mesma. A centralização e as maiúsculas que o animador
do ep01 colocou no `engine.py` foram mantidas.

## Observações (não bloqueiam)
- No fim do gancho, "QUAL É MAIOR?" aparece no destaque e também na legenda ao mesmo tempo. Ficou repetido, mas não se sobrepõe.
- Na conta 1, a linha "SOBRA PRA EMPRESA / R$ 80" encolhe (rótulo comprido) e fica menor que as outras, mas dá para ler.
- Ajuste extra (orquestrador): cena da conta 1 com Capi 'pensando' em vez de 'calculadora', porque o visor da calculadora alterna 'CBS' e '0,1%' e o imposto do exemplo não pode parecer tributo real.

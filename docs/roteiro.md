# Como escrever o roteiro (JSON do episódio)

Arquivo: `episodios/epNN-slug.json` (NN = próximo número, veja `pauta/historico.md`). Exemplo completo:
`episodios/ep03-transicao.json`.

## Formato da série
- 40 a 60 segundos de fala (5 a 7 cenas, 1 a 4 frases por cena).
- Cena 1 é sempre `gancho`: frase curta e chocante, nunca "olá" nem "hoje vamos falar".
- No máximo 3 ideias por vídeo. Uma ideia por cena.
- Última cena é sempre `cta`.
- Frases de fala curtas (até ~15 palavras), tom de conversa, português do Brasil.
- Na tela vai a palavra-chave ou o número, não a frase inteira.
- Toda data, alíquota, valor ou lei precisa estar em `fatos.md` com fonte. Número inventado para exemplo
  deve vir marcado como exemplo na fala e na tela.
- Siglas podem ser escritas normalmente (CBS, IBS, ICMS, PIS, LC, R$ 100): `kit/produzir.py` ajusta a pronúncia.
  Termo novo que a voz possa ler errado: teste com
  `python3 -c "from kokoro_onnx import Kokoro; k=Kokoro('$HOME/.cache/capi-fiscal/kokoro.onnx','$HOME/.cache/capi-fiscal/voices.bin'); print(k.tokenizer.phonemize('TERMO','pt-br'))"`
  e, se sair errado, acrescente uma regra em `PRONUNCIA` no `kit/produzir.py`.

## Campos do episódio
```
slug      "epNN-assunto-curto"
titulo    título interno
selo      texto da etiqueta verde no topo, ex. "SPLIT PAYMENT" ou "PRECIFICAÇÃO · PARTE 4" (curto, até ~24 letras)
fontes    lista das fontes usadas
capa      {"linhas": ["..."], "destaque": "...", "capi": "susto|feliz|pensando"}
legenda   legenda curta do TikTok + 6 a 8 hashtags, sempre com #reformatributaria e #capifiscal
cenas     lista de cenas
```

## Campos comuns a toda cena
- `tipo` (um dos modelos abaixo), `fala` (lista de frases), `capi`: normal | feliz | susto | pensando | comemora | tchau
- `selo`: etiqueta no topo da cena, texto ou {"texto": "...", "cor": "imposto|credito|alerta|tinta|limao"}
- Em itens de lista (linhas, passos, itens) dá pra pôr `"em": 0.5` (0 a 1) para escolher quando aparece na fala.
- Cores aceitas: tinta, cinza, limao, imposto, credito, alerta, branco.

## Modelos de cena
| tipo | campos | uso |
|---|---|---|
| `gancho` | `pequeno` [linhas cinza], `grande` [linhas], `destaque` (palavra marcada), `selo_meio` (opcional) | abertura |
| `frase` | `linhas` [..], `destaque`, `destaque_cor` (alerta/credito/imposto, opcional), `card` {rotulo, valor, cor} opcional | uma ideia forte |
| `conta` | `titulo`, `numero` (opcional, vira bolinha 1/2/3), `linhas` [{rotulo, valor, cor, total:true}], `nota`, `nota_cor` | conta ou nota fiscal linha a linha |
| `comparacao` | `titulo` [linhas], `barras` [{rotulo, valor (número), texto, cor}] até 3 | certo x errado, antes x depois |
| `passos` | `titulo`, `riscado` (opcional, texto riscado em vermelho), `passos` [até 4] | passo a passo |
| `linha_tempo` | `titulo`, `itens` [{ano, texto, cor}] até 5 | cronograma |
| `cta` | `grande` (1 palavra), `linhas` [2 linhas], `proximo` (opcional, ex. "PARTE 2: A CONTA") | fechamento |

Textos longos encolhem sozinhos, mas o ideal é: linhas de até ~18 letras em `gancho`/`frase`,
rótulos de até ~16 letras em `conta`, passos de até ~26 letras.

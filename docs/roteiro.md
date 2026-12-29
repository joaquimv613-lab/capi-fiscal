# Como escrever o roteiro (JSON do episódio)

Arquivo: `episodios/epNN-slug.json` (NN = próximo número, veja `pauta/historico.md`). Exemplo completo:
`episodios/ep03-transicao.json`.

## Formato da série
- 40 a 60 segundos de fala (5 a 7 cenas, 1 a 4 frases por cena).
- Cena 1 é sempre `gancho`: frase curta e chocante, nunca "olá" nem "hoje vamos falar".
- No máximo 3 ideias por vídeo. Uma ideia por cena.
- Última cena é sempre `cta`.
- Frases de fala curtas (até ~15 palavras), tom de conversa, português do Brasil. Use vírgulas: a legenda na tela
  quebra nos blocos pela pontuação.
- Texto total da fala: 600 a 900 caracteres (≈ 40 a 60 s na voz do Jonas; cada vídeo gasta ~1 crédito por caractere
  no ElevenLabs).
- Na tela tudo sai em MAIÚSCULAS e centralizado (o motor faz isso); escreva normalmente no JSON.
- Na tela vai a palavra-chave ou o número, não a frase inteira.
- Toda data, alíquota, valor ou lei precisa estar em `fatos.md` com fonte. Número inventado para exemplo
  deve vir marcado como exemplo na fala e na tela.
- Escreva números por extenso quando forem frações ou decimais na fala ("zero vírgula um por cento"); anos e valores
  inteiros podem ir em algarismos ("2027", "R$ 100").
- Siglas podem ser escritas normalmente (CBS, IBS, ICMS, PIS, LC, R$ 100): `kit/produzir.py` ajusta a pronúncia.
  Termo novo que a voz possa ler errado: teste com
  `python3 -c "from kokoro_onnx import Kokoro; k=Kokoro('$HOME/.cache/capi-fiscal/kokoro.onnx','$HOME/.cache/capi-fiscal/voices.bin'); print(k.tokenizer.phonemize('TERMO','pt-br'))"`
  e, se sair errado, acrescente uma regra em `PRONUNCIA` no `kit/produzir.py`.

## Campos do episódio
```
slug      "epNN-assunto-curto"
titulo    título interno
selo      texto da etiqueta âmbar no topo, ex. "SPLIT PAYMENT" ou "PRECIFICAÇÃO · PARTE 4" (curto, até ~24 letras)
fontes    lista das fontes usadas
capa      {"linhas": ["..."], "destaque": "...", "capi": "susto|feliz|pensando|..."} (qualquer humor da tabela abaixo)
legenda   legenda curta do TikTok + 6 a 8 hashtags, sempre com #reformatributaria e #capifiscal
          (texto do post; não confundir com a legenda na tela, abaixo)
          Regra do Joaquim: pontuação certinha e QUEBRA DE LINHA depois de cada ponto final (e de ? ou !)
          (uma frase por linha, "\n" no JSON); linha em branco antes das hashtags.
cenas     lista de cenas
```

## Campos comuns a toda cena
- `tipo` (um dos modelos abaixo), `fala` (lista de frases), `capi` (humor da Capi, tabela abaixo)
- `selo`: etiqueta no topo da cena, texto ou {"texto": "...", "cor": "imposto|credito|alerta|tinta|limao"}
- `legenda`: true/false (padrão true) — liga/desliga a legenda só nesta cena.
- Em itens de lista (linhas, passos, itens) dá pra pôr `"em": 0.5` (0 a 1) para escolher quando aparece na fala.
- Cores aceitas: tinta, cinza, limao (= destaque âmbar), destaque, imposto, credito, alerta, branco.

## Legenda na tela (estilo TikTok)
Ligada por padrão. Para desligar no vídeo inteiro: `"legenda_na_tela": false` no episódio; numa cena só: `"legenda": false`
na cena. Aparece em blocos de 2 a 4 palavras, com a palavra que está sendo falada num bloco âmbar 3D, logo acima da
cabeça da Capi (entre y≈1200 e 1300). O conteúdo da cena encolhe sozinho se precisar de espaço.
Tempos: com a narração do ElevenLabs (`--narracao` + `--palavras`) usa o tempo real de cada palavra; com a voz local
estima pelo tamanho das palavras. Frases curtas e com vírgulas dão blocos melhores.

## Humores da Capi (`capi`)
A Capi fala sincronizada com a narração (a boca abre conforme o volume do `narr.wav`), pisca (às vezes duas vezes),
mexe as sobrancelhas e olha para cada texto que aparece. O humor escolhido entra com força a ~70% da fala da cena;
antes disso ela fica num rosto de "preparação". Veja todos em `python3 kit/expressoes.py` (gera a folha de expressões).

| `capi` | o que aparece | bom para |
|---|---|---|
| `normal` | rosto neutro, falando | explicação |
| `feliz` | olhos fechadinhos de alegria, sorriso | notícia boa |
| `susto` | olhos arregalados, boca em "O", sinais vermelhos de alerta, treme | gancho, mudança grande |
| `pensando` | olha pra cima, sobrancelha levantada, bolinhas de pensamento | pergunta, dúvida comum |
| `duvida` | uma sobrancelha só, boca torta, "?" âmbar flutuando | "será que...?" |
| `eita` | careta de dentes cerrados, sobrancelhas preocupadas, gota de suor | risco, multa, erro caro |
| `bravo` | sobrancelhas em V, boca triste, veia de raiva | erro comum, cobrança indevida |
| `rindo` | olhos "> <", boca aberta, lagriminhas, cabeça balançando | piada, alívio |
| `piscadinha` | pisca um olho com brilho | dica esperta |
| `estrelinhas` | olhos de estrela e brilhos em volta | economia, crédito, vantagem |
| `comemora` | braços pra cima, pulinhos e brilhos | passo final, conquista |
| `tchau` | acena | fechamento (o `cta` já usa) |
| `apontando` | aponta para o texto, "cutuca" quando algo novo aparece | lista, passo a passo |
| `calculadora` | segura uma calculadora com o visor piscando | contas, alíquotas |
| `nota` | segura uma NF-e | nota fiscal, destaque de imposto |

**Humores novos da Capi 2.0** (veja todos em `docs/capi_expressoes.png`):

| `capi` | quando usar |
|---|---|
| `triste`, `vergonha`, `desconfiado`, `tonto`, `sono`, `lingua`, `apaixonado` | reação que entra no momento forte da cena |
| `ideia`, `atencao`, `confiante` | dica, aviso, conclusão segura |
| `lupa`, `prazo`, `imposto`, `real`, `grafico`, `notebook`, `cafe` | cena inteira com o objeto na mão (conferir, vencimento, saco de dinheiro, moeda, alta, trabalho, rotina) |
| `certo`, `errado` | o que pode e o que não pode |
| `colete`, `placa` | figurino especial, plaquinha em branco |


`capi_pos` (opcional): `baixo` (padrão, em pé no chão à direita) ou `centro` (bem grande, em primeiro plano — o `gancho`
já usa; o `cta` também). `topo` antigo agora vira `baixo`. Ela entra em cada cena pulando e dando um rodopio.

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

# Capi Fiscal — fábrica de vídeos

Série de vídeos curtos (TikTok @capfiscal1) sobre a Reforma Tributária, apresentada pela **Capi**, a capivara contadora.
Dono: Joaquim (trabalha no departamento fiscal de uma contabilidade). Fala português do Brasil, informal.

## Regra de ouro
**Nada é publicado sem a aprovação do Joaquim.** O vídeo vai para o Metricool como **rascunho agendado**
(`"draft": true`). Ele aprova tirando do rascunho no app do Metricool. Nunca crie post com `"draft": false`.

## Produção do vídeo do dia (7 agentes, nesta ordem)

Cada etapa tem um agente em `.claude/agents/`. Se os tipos de agente com esses nomes não estiverem disponíveis,
crie um agente geral e passe para ele o conteúdo do arquivo `.claude/agents/<nome>.md` como instrução.
Os agentes conversam por arquivos na pasta `trabalho/<data>/` (crie a pasta do dia). Rode um de cada vez.

0. Prepare a máquina: `bash kit/setup.sh` (precisa terminar com `SETUP OK`).
1. **pauteiro** → escolhe o tema (`pauta/ideias.md` primeiro, depois `pauta/temas.md`) e escreve `trabalho/<data>/pauta.md`.
2. **pesquisador** → levanta os fatos com fontes oficiais e escreve `trabalho/<data>/fatos.md`.
2b. **analista** → analisa o TODO da informação e decide se o assunto cabe em 1 vídeo ou precisa de parte 1, 2, 3...
   (`trabalho/<data>/analise.md`). O roteirista segue essa divisão.
3. **roteirista** → escreve `episodios/epNN-slug.json` seguindo `docs/roteiro.md` e o `analise.md`.
4. **pesquisador** (modo revisão) → confere cada número, data e afirmação do roteiro contra `fatos.md`.
   Se algo não tiver fonte, devolve ao roteirista. Se não der pra resolver, PARE e avise o Joaquim.
5. **narrador** → gera a narração na voz oficial (ElevenLabs, Jonas), pega o tempo de cada palavra e faz a prévia.
6. **animador** → renderiza o vídeo final com `--narracao/--palavras`, confere quadros e corrige layout se preciso.
7. **publicador** → sobe o vídeo pro GitHub, agenda no Metricool como rascunho, atualiza pauta e histórico.

Ao final, mande para o Joaquim (SendUserFile + SendUserMessage): o vídeo, a capa, a legenda, o dia e horário
agendados e o link do Metricool, dizendo claramente: "Tá como rascunho: só vai ao ar depois que você aprovar no
Metricool." Se algo deu errado, diga o que foi e em que etapa parou.

## Explicação completa, em partes se precisar (pedido do Joaquim em 30/12/2026)
- Informação sempre COMPLETA e minuciosa: o vídeo diz **para quem a regra vale** (regime regular, Simples
  "híbrido" que recolhe IBS/CBS por fora, Simples no DAS, MEI) e as condições que mudam a resposta (ex.: no crédito,
  comprar de fornecedor do regime regular dá crédito maior do que comprar de quem está no Simples pelo DAS).
- Se não couber em 1 vídeo de 40 a 60 s, faça **parte 1, parte 2, parte 3...** em vez de cortar informação.
  Quem decide quantas partes é o agente **analista**, depois de olhar o todo; a pauta propõe e o analista fecha, e as que faltam entram logo no topo de `pauta/temas.md` para os dias seguintes.
- Cada parte diz na tela e na capa "PARTE N" e termina chamando a próxima. Nada de simplificar a ponto de omitir.

## Padrão de qualidade (aprovado pelo Joaquim em 27/12/2026)
- Vertical 1080x1920, 30 fps, 40 a 60 s de fala. Estúdio com chão espelhado, luz quente, poeira dourada e
  moedas/notas desfocadas ao fundo; câmera com leve movimento.
- **Todo texto na tela em MAIÚSCULAS e layout centralizado** (o motor aplica sozinho; se em algum modelo ainda
  não aplicar, o animador corrige no motor, nunca deixa misturado).
- Cards e linhas entram com **giro 3D** (como carta virando); a troca de cena gira o quadro inteiro.
- **Legenda na tela estilo TikTok**, sincronizada palavra por palavra, palavra falada em bloco âmbar.
- **A Capi é a protagonista**: grande, em pé no chão espelhado, boca sincronizada com a voz, entra pulando em
  cada cena, reage ao conteúdo com os humores de `docs/roteiro.md`. No gancho e no fim ela fica grande no centro.
- Nada importante abaixo de y≈1500 nem colado na lateral direita (interface do TikTok).

## Dados fixos
- Metricool: brand/blogId `9339181`, rede `tiktok`, fuso `America/Belem`. Post sempre como rascunho, com
  título do TikTok preenchido (obrigatório).
- Horário de publicação: entre **12:00 e 19:00** (America/Belem), o melhor do dia segundo o Metricool.
- Vídeos públicos: `https://raw.githubusercontent.com/joaquimv613-lab/capi-fiscal/main/videos/<arquivo>`.
- ElevenLabs: plano Starter (30.000 créditos/mês; cada vídeo gasta ~400). Nunca gere a mesma narração duas vezes.
- Nunca escreva e-mail, senha ou token em arquivo nenhum: o repositório é público.

## Diretor de arte (semanal)
O agente **diretor-de-arte** (`.claude/agents/diretor-de-arte.md`) roda aos sábados, separado da produção diária.
Ele testa melhorias de gráfico num branch e só entra no `main` depois que o Joaquim aprovar.
A produção diária usa sempre o que está no `main`.

## Identidade visual (não mudar sem o Joaquim pedir)
- Paleta "creme e âmbar" (escolhida pelo Joaquim em 27/12/2026): papel #FBF4EA (creme), tinta #23180F (marrom-café),
  cinza #7A6A5A, destaque âmbar #FFB547, imposto #B8400F (terracota escuro), crédito #2E9E6A, alerta #C81D25,
  confete rosa #F28FAD. Âmbar = palavra-chave/marca, terracota = imposto, verde = crédito/certo, vermelho = erro.
  No JSON a cor "limao" continua valendo e significa o destaque âmbar (também aceita "destaque").
- Mascote: Capi 2.0 (capivara 3D feita no Blender pelo Joaquim), em sprites prontos em `kit/capi2/` e animada por
  `kit/mascote.py`. Nunca mudam: óculos redondos de aro escuro, gravata-borboleta âmbar, topete de 3 fios.
  O `capi.blend` não fica no repositório (público); está na página "Capi 3D" do Joaquim, em `kit/modelo/`.
- Voz oficial: ElevenLabs "Jonas" (voice_id `wTABSOIKENuRDeLiHYDF`, modelo eleven_v4), escolhida pelo Joaquim.
  Se não der pra usar, siga o plano B de `.claude/agents/narrador.md` (nunca troque de voz por conta própria).
- Trilha lo-fi baixinha (abaixa sozinha quando a voz fala) e efeitos (pop, plim, whoosh) gerados em `kit/audio.py`.

# Capi Fiscal — fábrica de vídeos

Série de vídeos curtos (TikTok @capfiscal1) sobre a Reforma Tributária, apresentada pela **Capi**, a capivara contadora.
Dono: Joaquim (trabalha no departamento fiscal de uma contabilidade). Fala português do Brasil, informal.

## Regra de ouro
**Nada é publicado sem a aprovação do Joaquim.** O vídeo vai para o Metricool como **rascunho agendado**
(`"draft": true`). Ele aprova tirando do rascunho no app do Metricool. Nunca crie post com `"draft": false`.

## Produção do vídeo do dia (6 agentes, nesta ordem)

Cada etapa tem um agente em `.claude/agents/`. Se os tipos de agente com esses nomes não estiverem disponíveis,
crie um agente geral e passe para ele o conteúdo do arquivo `.claude/agents/<nome>.md` como instrução.
Os agentes conversam por arquivos na pasta `trabalho/<data>/` (crie a pasta do dia).

0. Prepare a máquina: `bash kit/setup.sh` (precisa terminar com `SETUP OK`).
1. **pauteiro** → escolhe o tema em `pauta/temas.md` e escreve `trabalho/<data>/pauta.md`.
2. **pesquisador** → levanta os fatos com fontes e escreve `trabalho/<data>/fatos.md`.
3. **roteirista** → escreve `episodios/epNN-slug.json` seguindo `docs/roteiro.md`.
4. **pesquisador** (de novo, modo revisão) → confere cada número, data e afirmação do roteiro contra `fatos.md`.
   Se algo não tiver fonte, devolve ao roteirista. Se não der pra resolver, PARE e avise o Joaquim.
5. **narrador** → gera a prévia (`python3 kit/produzir.py <json> --previa`), confere duração e pronúncia.
6. **animador** → renderiza o vídeo final (com os mesmos `--narracao/--palavras` do narrador, se houver), olha o `contato.jpg` e quadros do vídeo, corrige layout se preciso.
7. **publicador** → sobe o vídeo pro GitHub, agenda no Metricool como rascunho, atualiza a pauta e o
   histórico, e manda o vídeo pro Joaquim com a legenda.

Ao final, mande para o Joaquim (SendUserFile + SendUserMessage): o vídeo, a capa, a legenda, o horário agendado
e o link do Metricool, dizendo claramente que **só sai depois que ele aprovar**.

## Dados fixos
- Metricool: brand/blogId `9339181`, rede `tiktok`, fuso `America/Belem`.
- Nunca escreva e-mail, senha ou token em arquivo nenhum: o repositório é público.
- Horário de publicação: entre **12:00 e 19:00** (America/Belem), escolhido pelo publicador.
- Vídeos públicos: `https://raw.githubusercontent.com/joaquimv613-lab/capi-fiscal/main/videos/<arquivo>`.

## Diretor de arte (semanal)
O agente **diretor-de-arte** (`.claude/agents/diretor-de-arte.md`) roda uma vez por semana, separado da produção
diária. Ele pesquisa e testa melhorias de gráfico num branch e só entra no `main` depois que o Joaquim aprovar.
A produção diária usa sempre o que está no `main`.

## Identidade visual (não mudar sem o Joaquim pedir)
- Paleta "creme e âmbar" (escolhida pelo Joaquim em 27/12/2026): papel #FBF4EA (creme), tinta #23180F (marrom-café),
  cinza #7A6A5A, destaque âmbar #FFB547, imposto #B8400F (terracota escuro), crédito #2E9E6A, alerta #C81D25,
  confete rosa #F28FAD. Âmbar = palavra-chave/marca, terracota = imposto, verde = crédito/certo, vermelho = erro.
  No JSON a cor "limao" continua valendo e significa o destaque âmbar (também aceita "destaque").
- Mascote: Capi (capivara estilo brinquedo de vinil 3D, óculos redondos finos e gravata borboleta âmbar). Corpo, cabeça,
  gravata e orelhas são 3D de verdade (`kit/capi3d/capi3d.c`, sprites em cache em `~/.cache/capi-fiscal/capi3d`, precisa
  de gcc); rosto, braços e gestos em `kit/capi3d.py`; reserva vetorial em `kit/lib.py`. Ela é a protagonista: fica
  grande, em pé no chão espelhado, fala com a boca sincronizada e tem legenda logo acima da cabeça.
- Texto na tela: sempre em MAIÚSCULAS e centralizado (o kit faz isso sozinho; o JSON pode vir normal).
- Voz oficial: ElevenLabs "Jonas" (voice_id `wTABSOIKENuRDeLiHYDF`, modelo eleven_v4), escolhida pelo Joaquim.
  Reserva quando o ElevenLabs não estiver disponível: Kokoro `pm_alex`, velocidade 0.9 (veja `.claude/agents/narrador.md`).
- Trilha lo-fi e efeitos gerados em `kit/audio.py`.

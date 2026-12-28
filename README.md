# Capi Fiscal

Fábrica de vídeos da série sobre a Reforma Tributária (TikTok @capfiscal1), com a Capi, a capivara contadora.

- `CLAUDE.md`: como a produção diária funciona (6 agentes).
- `pauta/temas.md`: lista de temas. Reordene ou acrescente à vontade. `pauta/ideias.md`: pedidos com prioridade.
- `episodios/`: roteiros em JSON. `videos/`: vídeos prontos (link público usado pelo Metricool).
- `kit/`: motor de vídeo (mascote, voz, trilha, efeitos, modelos de cena).

Gerar um vídeo à mão: `bash kit/setup.sh && python3 kit/produzir.py episodios/ep03-transicao.json`

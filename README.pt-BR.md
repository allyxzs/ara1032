# ARA 1032 — Atlas de Biodiversidade

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demonstração do ARA 1032](assets/demo.gif)

<img src="assets/logo.svg" alt="Logo do ARA 1032" width="120">

**Habitats, espécies e prioridade de conservação — mapeados localmente.**
Um atlas de biodiversidade local e privado: mapeia habitats e seus
registros de espécies, calcula riqueza, índice de diversidade de
Shannon, equitabilidade, proporções de espécies ameaçadas e endêmicas
e um escore transparente de prioridade de conservação — e permite
filtrar e buscar por bioma, grupo, status ou nome. Interface
trilíngue: inglês (padrão), português e espanhol.

## O que faz

- **Habitats com fichas de espécies** — cada habitat carrega registros
  de espécies (nome, grupo, status de conservação LC/NT/VU/EN/CR/DD,
  abundância, marca de endemismo) e ameaças com severidade de 1 a 5.
- **Indicadores reais** — riqueza de espécies, índice de Shannon
  H′ = −Σ p·ln p a partir das abundâncias, equitabilidade
  H′/ln(riqueza), proporção de ameaçadas (VU+EN+CR), proporção de
  endêmicas e pressão média das ameaças.
- **Escore de prioridade transparente (0–100)** — proporção de
  ameaçadas × 35 + proporção de endêmicas × 25 + pressão das
  ameaças/5 × 25 + riqueza (limitada a 20 espécies)/20 × 15, com
  rótulos crítica (≥70), alta (≥50), média (≥30) ou baixa.
- **Filtro e busca** — por bioma, grupo taxonômico, status de
  conservação, nome em texto livre ou prioridade mínima. As métricas
  sempre descrevem o habitat completo; os filtros selecionam habitats
  e contam as espécies correspondentes.
- **Mapa de habitats escuro premium** — cartões de vidro com acento
  verde-lima; a grade de habitats clicável abre as fichas de espécies
  e ameaças. Seletor de idioma EN/PT/ES, preferência salva em
  `localStorage`, inglês como padrão, layout amigável no celular.
- **Local e privado** — só biblioteca padrão do Python, zero
  dependências, servidor apenas em `127.0.0.1:10320`, sem CDN, sem
  telemetria, nada sai da sua máquina.

## Demonstração (determinística, offline)

```text
$ ./bin/ara1032 demo --lang pt
Atlas de Biodiversidade — ARA 1032 (dados fictícios de demonstração)
6 habitats · 42 registros de espécies · 13 ameaçadas · 11 endêmicas
- Caatinga Dry Scrubland [dry-forest] prioridade 53.7 (high) · riqueza 6 · Shannon 1.15 · ameaçadas 2 · endêmicas 5
- Atlantic Forest Ridge [atlantic-forest] prioridade 44.3 (medium) · riqueza 7 · Shannon 1.40 · ameaçadas 2 · endêmicas 3
- Northern Amazon Floodplain [rainforest] prioridade 41.6 (medium) · riqueza 8 · Shannon 1.40 · ameaçadas 4 · endêmicas 1
- Cerrado Plateau Grassland [savanna] prioridade 39.9 (medium) · riqueza 7 · Shannon 0.94 · ameaçadas 1 · endêmicas 2
- Coastal Mangrove Estuary [mangrove] prioridade 35.2 (medium) · riqueza 7 · Shannon 1.25 · ameaçadas 2 · endêmicas 0
- Pantanal Wetland Basin [wetland] prioridade 30.2 (medium) · riqueza 7 · Shannon 1.35 · ameaçadas 2 · endêmicas 0
Dados fictícios; não substitui levantamento de campo nem órgãos oficiais.
```

![Interface do ARA 1032](assets/print.png)

![Gráfico de prioridade de conservação](assets/grafico.svg)

## Como rodar

Requer Python 3.10+. Nenhuma dependência para instalar.

```bash
./bin/ara1032 demo                      # demonstração determinística offline
./bin/ara1032 demo --lang pt            # resumo em português (en|pt|es)
./bin/ara1032 atlas exemplo/atlas.json  # analisa seu arquivo de habitats
./bin/ara1032 atlas exemplo/atlas.json --group bird --json
./bin/ara1032 grafico assets/grafico.svg
./bin/ara1032 serve                     # http://127.0.0.1:10320/
./bin/ara1032 --version
make test                               # suíte de testes
make check                              # testes + demo + exemplo + diff do gráfico
```

Formato de entrada (`exemplo/atlas.json`): um objeto com a lista
`habitats`; cada habitat tem `id`, `name`, `biome`, `area_ha`,
`threats` (`name`, `severity` de 1 a 5) e `species` (`name`, `group`,
`status`, `abundance`, `endemic` opcional). `filters` opcionais:
`biome`, `group`, `status`, `query`, `min_priority`.

## API (local, 127.0.0.1:10320)

| Rota | Descrição |
| --- | --- |
| `GET /` | Página web trilíngue (EN padrão, PT, ES) |
| `GET /api/health` | `{"ok": true, "agente": "ara1032", "porta": 10320}` |
| `GET /api/demo` | `{"dataset": ..., "report": ...}` dos dados de demonstração |
| `POST /api/atlas` | Corpo `{"habitats": [...], "filters": {...}}` → relatório completo |

## Testes

```bash
make check
```

A suíte cobre o índice de Shannon (valores conhecidos), as métricas de
habitat e a fórmula de prioridade, os filtros por bioma/grupo/status/
busca, a validação de entrada, a geração determinística do gráfico, a
API HTTP, a CLI nos três idiomas e o contrato trilíngue: a página
contém os dicionários EN/PT/ES com o mesmo conjunto de chaves, o
seletor e a preferência em `localStorage`, e os três READMEs existem
e se linkam.

## Privacidade

Tudo roda na sua máquina. O servidor escuta apenas em
`127.0.0.1:10320`, não faz requisições externas, não carrega assets de
CDN e não coleta telemetria. Seus arquivos de habitats são lidos
localmente e nunca enviados.

## Limites honestos

- Os dados de demonstração incluídos são **fictícios e ilustrativos**
  — lugares inventados com nomes plausíveis de espécies e abundâncias
  inventadas. Eles **não** substituem levantamento de campo, revisão
  taxonômica nem órgãos ambientais oficiais e listas vermelhas.
- O escore de prioridade é uma heurística transparente para comparar
  os seus próprios registros, não uma avaliação oficial de conservação.
- As abundâncias alimentam o índice de Shannon; esforço de amostragem
  desigual entre habitats torna as comparações aproximadas.
- Nomes de espécies e habitats dos seus dados são exibidos como
  fornecidos; só a interface é traduzida.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).

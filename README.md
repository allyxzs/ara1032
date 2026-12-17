# ARA 1032 — Biodiversity Atlas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![ARA 1032 demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1032 logo" width="120">

**Habitats, species and conservation priority — mapped locally.**
A local, private biodiversity atlas: it maps habitats and their species
records, computes richness, the Shannon diversity index, evenness,
threatened and endemic shares, and a transparent conservation-priority
score — then lets you filter and search by biome, group, status or name.
Trilingual interface: English (default), Portuguese and Spanish.

## What it does

- **Habitats with species sheets** — every habitat carries species
  records (name, group, conservation status LC/NT/VU/EN/CR/DD,
  abundance, endemic flag) and threats with severity 1–5.
- **Real indicators** — species richness, Shannon index
  H′ = −Σ p·ln p from abundances, evenness H′/ln(richness),
  threatened share (VU+EN+CR), endemism share and average threat
  pressure.
- **Transparent priority score (0–100)** — threatened share × 35 +
  endemic share × 25 + threat pressure/5 × 25 + richness (capped at
  20 species)/20 × 15, labelled critical (≥70), high (≥50),
  medium (≥30) or low.
- **Filter and search** — by biome, taxonomic group, conservation
  status, free-text name, or minimum priority. Metrics always describe
  the full habitat; filters select habitats and count matched species.
- **Dark premium habitat map** — glass cards with a lime accent; the
  clickable habitat grid opens species and threat sheets. Language
  selector EN/PT/ES, preference saved in `localStorage`, English by
  default, mobile-friendly.
- **Local and private** — Python standard library only, zero
  dependencies, server bound to `127.0.0.1:10320`, no CDN, no
  telemetry, nothing leaves your machine.

## Demo (deterministic, offline)

```text
$ ./bin/ara1032 demo
Biodiversity Atlas — ARA 1032 (illustrative demo data)
6 habitats · 42 species records · 13 threatened · 11 endemic
- Caatinga Dry Scrubland [dry-forest] priority 53.7 (high) · richness 6 · Shannon 1.15 · threatened 2 · endemic 5
- Atlantic Forest Ridge [atlantic-forest] priority 44.3 (medium) · richness 7 · Shannon 1.40 · threatened 2 · endemic 3
- Northern Amazon Floodplain [rainforest] priority 41.6 (medium) · richness 8 · Shannon 1.40 · threatened 4 · endemic 1
- Cerrado Plateau Grassland [savanna] priority 39.9 (medium) · richness 7 · Shannon 0.94 · threatened 1 · endemic 2
- Coastal Mangrove Estuary [mangrove] priority 35.2 (medium) · richness 7 · Shannon 1.25 · threatened 2 · endemic 0
- Pantanal Wetland Basin [wetland] priority 30.2 (medium) · richness 7 · Shannon 1.35 · threatened 2 · endemic 0
Fictional data; does not replace field surveys or official agencies.
```

![ARA 1032 interface](assets/print.png)

![Conservation priority chart](assets/grafico.svg)

## How to run

Requires Python 3.10+. No dependencies to install.

```bash
./bin/ara1032 demo                      # deterministic offline demo
./bin/ara1032 demo --lang pt            # summary in Portuguese (en|pt|es)
./bin/ara1032 atlas exemplo/atlas.json  # analyze your own habitats file
./bin/ara1032 atlas exemplo/atlas.json --group bird --json
./bin/ara1032 grafico assets/grafico.svg
./bin/ara1032 serve                     # http://127.0.0.1:10320/
./bin/ara1032 --version
make test                               # test suite
make check                              # tests + demo + example + chart diff
```

Input format (`exemplo/atlas.json`): an object with a `habitats` list;
each habitat has `id`, `name`, `biome`, `area_ha`, `threats`
(`name`, `severity` 1–5) and `species` (`name`, `group`, `status`,
`abundance`, optional `endemic`). Optional `filters`:
`biome`, `group`, `status`, `query`, `min_priority`.

## API (local, 127.0.0.1:10320)

| Route | Description |
| --- | --- |
| `GET /` | Trilingual web page (EN default, PT, ES) |
| `GET /api/health` | `{"ok": true, "agente": "ara1032", "porta": 10320}` |
| `GET /api/demo` | `{"dataset": ..., "report": ...}` for the demo data |
| `POST /api/atlas` | Body `{"habitats": [...], "filters": {...}}` → full report |

## Tests

```bash
make check
```

The suite covers the Shannon index (known values), habitat metrics and
the priority formula, filtering by biome/group/status/query, input
validation, deterministic chart generation, the HTTP API, the CLI in
the three languages, and the trilingual contract: the page contains
the EN/PT/ES dictionaries with the same key set plus the selector and
`localStorage` preference, and the three READMEs exist and link to
each other.

## Privacy

Everything runs on your machine. The server binds only to
`127.0.0.1:10320`, makes no external requests, loads no CDN assets and
collects no telemetry. Your habitat files are read locally and never
uploaded.

## Honest limits

- The bundled demo dataset is **fictional and illustrative** — invented
  places with plausible species names and made-up abundances. It does
  **not** replace field surveys, taxonomic review, or official
  environmental agencies and red lists.
- The priority score is a transparent heuristic for comparing your own
  records, not an official conservation assessment.
- Abundances drive the Shannon index; uneven sampling effort between
  habitats makes cross-habitat comparisons approximate.
- Species and habitat names in your data are shown as provided; only
  the interface chrome is translated.

## License

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).

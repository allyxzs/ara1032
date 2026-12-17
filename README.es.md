# ARA 1032 — Atlas de Biodiversidad

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demostración del ARA 1032](assets/demo.gif)

<img src="assets/logo.svg" alt="Logo del ARA 1032" width="120">

**Hábitats, especies y prioridad de conservación — mapeados localmente.**
Un atlas de biodiversidad local y privado: mapea hábitats y sus
registros de especies, calcula riqueza, índice de diversidad de
Shannon, equitatividad, proporciones de especies amenazadas y
endémicas y una puntuación transparente de prioridad de conservación
— y permite filtrar y buscar por bioma, grupo, estado o nombre.
Interfaz trilingüe: inglés (predeterminado), portugués y español.

## Qué hace

- **Hábitats con fichas de especies** — cada hábitat lleva registros
  de especies (nombre, grupo, estado de conservación LC/NT/VU/EN/CR/DD,
  abundancia, marca de endemismo) y amenazas con severidad de 1 a 5.
- **Indicadores reales** — riqueza de especies, índice de Shannon
  H′ = −Σ p·ln p a partir de las abundancias, equitatividad
  H′/ln(riqueza), proporción de amenazadas (VU+EN+CR), proporción de
  endémicas y presión media de las amenazas.
- **Puntuación de prioridad transparente (0–100)** — proporción de
  amenazadas × 35 + proporción de endémicas × 25 + presión de
  amenazas/5 × 25 + riqueza (limitada a 20 especies)/20 × 15, con
  etiquetas crítica (≥70), alta (≥50), media (≥30) o baja.
- **Filtro y búsqueda** — por bioma, grupo taxonómico, estado de
  conservación, nombre en texto libre o prioridad mínima. Las
  métricas siempre describen el hábitat completo; los filtros
  seleccionan hábitats y cuentan las especies coincidentes.
- **Mapa de hábitats oscuro premium** — tarjetas de vidrio con acento
  verde lima; la cuadrícula de hábitats clicable abre las fichas de
  especies y amenazas. Selector de idioma EN/PT/ES, preferencia
  guardada en `localStorage`, inglés predeterminado, diseño amigable
  en el móvil.
- **Local y privado** — solo biblioteca estándar de Python, cero
  dependencias, servidor únicamente en `127.0.0.1:10320`, sin CDN,
  sin telemetría, nada sale de su máquina.

## Demostración (determinista, sin conexión)

```text
$ ./bin/ara1032 demo --lang es
Atlas de Biodiversidad — ARA 1032 (datos ficticios de demostración)
6 hábitats · 42 registros de especies · 13 amenazadas · 11 endémicas
- Caatinga Dry Scrubland [dry-forest] prioridad 53.7 (high) · riqueza 6 · Shannon 1.15 · amenazadas 2 · endémicas 5
- Atlantic Forest Ridge [atlantic-forest] prioridad 44.3 (medium) · riqueza 7 · Shannon 1.40 · amenazadas 2 · endémicas 3
- Northern Amazon Floodplain [rainforest] prioridad 41.6 (medium) · riqueza 8 · Shannon 1.40 · amenazadas 4 · endémicas 1
- Cerrado Plateau Grassland [savanna] prioridad 39.9 (medium) · riqueza 7 · Shannon 0.94 · amenazadas 1 · endémicas 2
- Coastal Mangrove Estuary [mangrove] prioridad 35.2 (medium) · riqueza 7 · Shannon 1.25 · amenazadas 2 · endémicas 0
- Pantanal Wetland Basin [wetland] prioridad 30.2 (medium) · riqueza 7 · Shannon 1.35 · amenazadas 2 · endémicas 0
Datos ficticios; no sustituye el relevamiento de campo ni a los organismos oficiales.
```

![Interfaz del ARA 1032](assets/print.png)

![Gráfico de prioridad de conservación](assets/grafico.svg)

## Cómo ejecutar

Requiere Python 3.10+. Ninguna dependencia que instalar.

```bash
./bin/ara1032 demo                      # demostración determinista sin conexión
./bin/ara1032 demo --lang es            # resumen en español (en|pt|es)
./bin/ara1032 atlas exemplo/atlas.json  # analiza su archivo de hábitats
./bin/ara1032 atlas exemplo/atlas.json --group bird --json
./bin/ara1032 grafico assets/grafico.svg
./bin/ara1032 serve                     # http://127.0.0.1:10320/
./bin/ara1032 --version
make test                               # suite de pruebas
make check                              # pruebas + demo + ejemplo + diff del gráfico
```

Formato de entrada (`exemplo/atlas.json`): un objeto con la lista
`habitats`; cada hábitat tiene `id`, `name`, `biome`, `area_ha`,
`threats` (`name`, `severity` de 1 a 5) y `species` (`name`, `group`,
`status`, `abundance`, `endemic` opcional). `filters` opcionales:
`biome`, `group`, `status`, `query`, `min_priority`.

## API (local, 127.0.0.1:10320)

| Ruta | Descripción |
| --- | --- |
| `GET /` | Página web trilingüe (EN predeterminado, PT, ES) |
| `GET /api/health` | `{"ok": true, "agente": "ara1032", "porta": 10320}` |
| `GET /api/demo` | `{"dataset": ..., "report": ...}` de los datos de demostración |
| `POST /api/atlas` | Cuerpo `{"habitats": [...], "filters": {...}}` → informe completo |

## Pruebas

```bash
make check
```

La suite cubre el índice de Shannon (valores conocidos), las métricas
de hábitat y la fórmula de prioridad, los filtros por bioma/grupo/
estado/búsqueda, la validación de entrada, la generación determinista
del gráfico, la API HTTP, la CLI en los tres idiomas y el contrato
trilingüe: la página contiene los diccionarios EN/PT/ES con el mismo
conjunto de claves, el selector y la preferencia en `localStorage`, y
los tres README existen y se enlazan entre sí.

## Privacidad

Todo se ejecuta en su máquina. El servidor escucha solo en
`127.0.0.1:10320`, no hace peticiones externas, no carga recursos de
CDN y no recopila telemetría. Sus archivos de hábitats se leen
localmente y nunca se suben.

## Límites honestos

- Los datos de demostración incluidos son **ficticios e ilustrativos**
  — lugares inventados con nombres plausibles de especies y
  abundancias inventadas. **No** sustituyen el relevamiento de campo,
  la revisión taxonómica ni a los organismos ambientales oficiales y
  listas rojas.
- La puntuación de prioridad es una heurística transparente para
  comparar sus propios registros, no una evaluación oficial de
  conservación.
- Las abundancias alimentan el índice de Shannon; un esfuerzo de
  muestreo desigual entre hábitats hace aproximadas las comparaciones.
- Los nombres de especies y hábitats de sus datos se muestran tal como
  se proporcionan; solo la interfaz está traducida.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Véase [LICENSE](LICENSE).

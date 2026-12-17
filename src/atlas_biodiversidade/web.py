"""Trilingual web page for ARA 1032 (EN default, PT, ES).

Dark premium habitat-map dashboard: glass cards, lime accent,
clickable habitat grid opening species/threat sheets. No CDN,
no external assets; all strings come from the I18N dictionaries.
"""

import json

I18N = {
    "en": {
        "title": "Biodiversity Atlas",
        "subtitle": "Habitats, species and conservation priority — mapped locally.",
        "badge": "ARA 1032 · illustrative demo data",
        "habitats": "Habitats",
        "speciesRecords": "Species records",
        "threatened": "Threatened",
        "endemic": "Endemic",
        "avgShannon": "Avg. Shannon H′",
        "totalArea": "Total area (ha)",
        "search": "Search",
        "searchPlaceholder": "Habitat or species name…",
        "biome": "Biome",
        "group": "Group",
        "status": "Status",
        "all": "All",
        "priority": "Conservation priority",
        "richness": "Richness",
        "shannon": "Shannon H′",
        "evenness": "Evenness",
        "area": "Area",
        "threats": "Threats",
        "species": "Species sheet",
        "colName": "Species",
        "colGroup": "Group",
        "colStatus": "Status",
        "colAbundance": "Abundance",
        "colEndemic": "Endemic",
        "yes": "yes",
        "no": "no",
        "severity": "severity",
        "matched": "matching species",
        "clickHint": "Select a habitat card to open its species and threat sheet.",
        "noResults": "No habitat matches these filters.",
        "footer": "Local and private: data never leaves 127.0.0.1. Demo data is "
                  "fictional and does not replace field surveys or official agencies.",
        "critical": "critical", "high": "high", "medium": "medium", "low": "low",
        "biome_rainforest": "Rainforest", "biome_savanna": "Savanna",
        "biome_atlantic-forest": "Atlantic Forest", "biome_wetland": "Wetland",
        "biome_dry-forest": "Dry forest", "biome_mangrove": "Mangrove",
        "group_mammal": "Mammal", "group_bird": "Bird",
        "group_amphibian": "Amphibian", "group_reptile": "Reptile",
        "group_fish": "Fish", "group_insect": "Insect", "group_plant": "Plant",
        "group_invertebrate": "Invertebrate",
        "status_LC": "LC · Least Concern", "status_NT": "NT · Near Threatened",
        "status_VU": "VU · Vulnerable", "status_EN": "EN · Endangered",
        "status_CR": "CR · Critically Endangered", "status_DD": "DD · Data Deficient",
        "threat_deforestation": "Deforestation",
        "threat_illegal-mining": "Illegal mining", "threat_fire": "Fire",
        "threat_agriculture-expansion": "Agriculture expansion",
        "threat_fragmentation": "Fragmentation", "threat_poaching": "Poaching",
        "threat_invasive-species": "Invasive species", "threat_drought": "Drought",
        "threat_cattle-ranching": "Cattle ranching", "threat_pollution": "Pollution",
        "threat_desertification": "Desertification",
        "threat_charcoal-extraction": "Charcoal extraction",
        "threat_overgrazing": "Overgrazing",
        "threat_coastal-development": "Coastal development",
        "threat_plastic-pollution": "Plastic pollution",
        "threat_oil-spill-risk": "Oil spill risk",
    },
    "pt": {
        "title": "Atlas de Biodiversidade",
        "subtitle": "Habitats, espécies e prioridade de conservação — mapeados localmente.",
        "badge": "ARA 1032 · dados fictícios de demonstração",
        "habitats": "Habitats",
        "speciesRecords": "Registros de espécies",
        "threatened": "Ameaçadas",
        "endemic": "Endêmicas",
        "avgShannon": "Shannon H′ médio",
        "totalArea": "Área total (ha)",
        "search": "Buscar",
        "searchPlaceholder": "Nome do habitat ou da espécie…",
        "biome": "Bioma",
        "group": "Grupo",
        "status": "Status",
        "all": "Todos",
        "priority": "Prioridade de conservação",
        "richness": "Riqueza",
        "shannon": "Shannon H′",
        "evenness": "Equitabilidade",
        "area": "Área",
        "threats": "Ameaças",
        "species": "Ficha de espécies",
        "colName": "Espécie",
        "colGroup": "Grupo",
        "colStatus": "Status",
        "colAbundance": "Abundância",
        "colEndemic": "Endêmica",
        "yes": "sim",
        "no": "não",
        "severity": "severidade",
        "matched": "espécies correspondentes",
        "clickHint": "Selecione um cartão de habitat para abrir a ficha de espécies e ameaças.",
        "noResults": "Nenhum habitat corresponde a estes filtros.",
        "footer": "Local e privado: os dados nunca saem de 127.0.0.1. Os dados de "
                  "demonstração são fictícios e não substituem levantamento de campo "
                  "nem órgãos oficiais.",
        "critical": "crítica", "high": "alta", "medium": "média", "low": "baixa",
        "biome_rainforest": "Floresta tropical", "biome_savanna": "Savana",
        "biome_atlantic-forest": "Mata Atlântica", "biome_wetland": "Área úmida",
        "biome_dry-forest": "Floresta seca", "biome_mangrove": "Manguezal",
        "group_mammal": "Mamífero", "group_bird": "Ave",
        "group_amphibian": "Anfíbio", "group_reptile": "Réptil",
        "group_fish": "Peixe", "group_insect": "Inseto", "group_plant": "Planta",
        "group_invertebrate": "Invertebrado",
        "status_LC": "LC · Pouco preocupante", "status_NT": "NT · Quase ameaçada",
        "status_VU": "VU · Vulnerável", "status_EN": "EN · Em perigo",
        "status_CR": "CR · Criticamente em perigo",
        "status_DD": "DD · Dados insuficientes",
        "threat_deforestation": "Desmatamento",
        "threat_illegal-mining": "Garimpo ilegal", "threat_fire": "Fogo",
        "threat_agriculture-expansion": "Expansão agrícola",
        "threat_fragmentation": "Fragmentação", "threat_poaching": "Caça ilegal",
        "threat_invasive-species": "Espécies invasoras", "threat_drought": "Seca",
        "threat_cattle-ranching": "Pecuária", "threat_pollution": "Poluição",
        "threat_desertification": "Desertificação",
        "threat_charcoal-extraction": "Extração de carvão",
        "threat_overgrazing": "Sobrepastoreio",
        "threat_coastal-development": "Ocupação costeira",
        "threat_plastic-pollution": "Poluição plástica",
        "threat_oil-spill-risk": "Risco de vazamento de óleo",
    },
    "es": {
        "title": "Atlas de Biodiversidad",
        "subtitle": "Hábitats, especies y prioridad de conservación — mapeados localmente.",
        "badge": "ARA 1032 · datos ficticios de demostración",
        "habitats": "Hábitats",
        "speciesRecords": "Registros de especies",
        "threatened": "Amenazadas",
        "endemic": "Endémicas",
        "avgShannon": "Shannon H′ promedio",
        "totalArea": "Área total (ha)",
        "search": "Buscar",
        "searchPlaceholder": "Nombre del hábitat o de la especie…",
        "biome": "Bioma",
        "group": "Grupo",
        "status": "Estado",
        "all": "Todos",
        "priority": "Prioridad de conservación",
        "richness": "Riqueza",
        "shannon": "Shannon H′",
        "evenness": "Equitatividad",
        "area": "Área",
        "threats": "Amenazas",
        "species": "Ficha de especies",
        "colName": "Especie",
        "colGroup": "Grupo",
        "colStatus": "Estado",
        "colAbundance": "Abundancia",
        "colEndemic": "Endémica",
        "yes": "sí",
        "no": "no",
        "severity": "severidad",
        "matched": "especies coincidentes",
        "clickHint": "Seleccione una tarjeta de hábitat para abrir su ficha de especies y amenazas.",
        "noResults": "Ningún hábitat coincide con estos filtros.",
        "footer": "Local y privado: los datos nunca salen de 127.0.0.1. Los datos de "
                  "demostración son ficticios y no sustituyen el relevamiento de campo "
                  "ni a los organismos oficiales.",
        "critical": "crítica", "high": "alta", "medium": "media", "low": "baja",
        "biome_rainforest": "Selva tropical", "biome_savanna": "Sabana",
        "biome_atlantic-forest": "Bosque Atlántico", "biome_wetland": "Humedal",
        "biome_dry-forest": "Bosque seco", "biome_mangrove": "Manglar",
        "group_mammal": "Mamífero", "group_bird": "Ave",
        "group_amphibian": "Anfibio", "group_reptile": "Reptil",
        "group_fish": "Pez", "group_insect": "Insecto", "group_plant": "Planta",
        "group_invertebrate": "Invertebrado",
        "status_LC": "LC · Preocupación menor", "status_NT": "NT · Casi amenazada",
        "status_VU": "VU · Vulnerable", "status_EN": "EN · En peligro",
        "status_CR": "CR · En peligro crítico",
        "status_DD": "DD · Datos insuficientes",
        "threat_deforestation": "Deforestación",
        "threat_illegal-mining": "Minería ilegal", "threat_fire": "Fuego",
        "threat_agriculture-expansion": "Expansión agrícola",
        "threat_fragmentation": "Fragmentación", "threat_poaching": "Caza furtiva",
        "threat_invasive-species": "Especies invasoras", "threat_drought": "Sequía",
        "threat_cattle-ranching": "Ganadería", "threat_pollution": "Contaminación",
        "threat_desertification": "Desertificación",
        "threat_charcoal-extraction": "Extracción de carbón",
        "threat_overgrazing": "Sobrepastoreo",
        "threat_coastal-development": "Desarrollo costero",
        "threat_plastic-pollution": "Contaminación plástica",
        "threat_oil-spill-risk": "Riesgo de derrame de petróleo",
    },
}

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Biodiversity Atlas · ARA 1032</title>
<style>
:root{--lime:#a3e635;--lime2:#d9f99d;--ink:#ecfccb;--muted:#a7b8a4;
--glass:rgba(20,42,28,.55);--line:rgba(163,230,53,.22)}
*{box-sizing:border-box}
body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;color:var(--ink);
background:
 radial-gradient(900px 500px at 85% -10%,rgba(163,230,53,.20),transparent 60%),
 radial-gradient(700px 500px at -10% 30%,rgba(52,211,153,.14),transparent 60%),
 linear-gradient(160deg,#04120a,#071a0f 55%,#030d07);min-height:100vh}
.wrap{max-width:1180px;margin:0 auto;padding:28px 18px 40px}
header{display:flex;flex-wrap:wrap;gap:16px;align-items:flex-start;justify-content:space-between}
.badge{display:inline-block;padding:5px 12px;border:1px solid var(--line);border-radius:999px;
color:var(--lime2);font-size:12px;letter-spacing:.08em;text-transform:uppercase;
background:rgba(163,230,53,.08)}
h1{margin:10px 0 6px;font-size:clamp(30px,5vw,52px);line-height:1.05}
h1 .accent{color:var(--lime)}
.sub{color:var(--muted);margin:0;max-width:560px}
.langs{display:flex;gap:6px;padding:5px;border:1px solid var(--line);border-radius:999px;
background:var(--glass);backdrop-filter:blur(10px)}
.langs button{border:0;cursor:pointer;padding:7px 16px;border-radius:999px;background:transparent;
color:var(--muted);font-weight:700;font-size:13px}
.langs button.active{background:var(--lime);color:#12240a}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,150px),1fr));
gap:12px;margin:26px 0 18px}
.stat{background:var(--glass);border:1px solid var(--line);border-radius:20px;padding:16px 18px;
backdrop-filter:blur(12px)}
.stat b{display:block;font-size:34px;line-height:1;color:var(--lime2)}
.stat span{color:var(--muted);font-size:12px;text-transform:uppercase;letter-spacing:.07em}
.filters{display:flex;flex-wrap:wrap;gap:10px;margin:6px 0 20px}
.filters label{display:flex;flex-direction:column;gap:5px;font-size:12px;color:var(--muted);
text-transform:uppercase;letter-spacing:.07em;flex:1 1 160px;min-width:0}
.filters input,.filters select{padding:11px 14px;border-radius:14px;border:1px solid var(--line);
background:rgba(6,24,14,.8);color:var(--ink);font-size:15px;width:100%}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:14px}
.card{text-align:left;cursor:pointer;color:var(--ink);background:var(--glass);
border:1px solid var(--line);border-radius:24px;padding:20px;backdrop-filter:blur(12px);
transition:transform .15s,border-color .15s;font:inherit}
.card:hover{transform:translateY(-3px);border-color:rgba(163,230,53,.55)}
.card.selected{border-color:var(--lime);box-shadow:0 0 0 1px var(--lime),0 18px 40px rgba(0,0,0,.45)}
.card .biome{color:var(--lime);font-size:12px;text-transform:uppercase;letter-spacing:.1em}
.card h2{margin:6px 0 14px;font-size:21px;line-height:1.2}
.score{display:flex;align-items:baseline;gap:10px}
.score b{font-size:44px;line-height:1}
.pill{padding:4px 11px;border-radius:999px;font-size:12px;font-weight:700;
background:rgba(163,230,53,.14);color:var(--lime2);border:1px solid var(--line)}
.pill.critical{background:rgba(248,113,113,.16);color:#fca5a5;border-color:rgba(248,113,113,.4)}
.pill.high{background:rgba(251,191,36,.15);color:#fcd34d;border-color:rgba(251,191,36,.4)}
.bar{height:9px;border-radius:99px;background:#12291a;margin:12px 0 14px;overflow:hidden}
.bar i{display:block;height:100%;border-radius:99px;
background:linear-gradient(90deg,#65a30d,var(--lime),var(--lime2))}
.meta{display:flex;flex-wrap:wrap;gap:6px 16px;color:var(--muted);font-size:13px}
.meta b{color:var(--ink)}
.detail{margin-top:18px;background:var(--glass);border:1px solid var(--line);
border-radius:24px;padding:22px;backdrop-filter:blur(12px)}
.detail h2{margin:0 0 4px;font-size:26px}
.detail h3{margin:20px 0 10px;color:var(--lime2);font-size:15px;
text-transform:uppercase;letter-spacing:.08em}
.hint{color:var(--muted)}
table{width:100%;border-collapse:collapse;font-size:14px}
th,td{padding:8px 10px;text-align:left;border-bottom:1px solid rgba(163,230,53,.12);
overflow-wrap:anywhere}
th{color:var(--muted);font-size:12px;text-transform:uppercase;letter-spacing:.06em}
.tablewrap{overflow-x:auto}
.threat{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:8px 0}
.threat .name{flex:1 1 180px}
.threat .track{flex:2 1 160px;height:8px;border-radius:99px;background:#12291a;overflow:hidden}
.threat .track i{display:block;height:100%;background:linear-gradient(90deg,#f59e0b,#f87171)}
.threat .sev{color:var(--muted);font-size:13px}
.empty{color:var(--muted);padding:30px;text-align:center}
footer{margin-top:26px;color:var(--muted);font-size:13px}
</style>
</head>
<body>
<div class="wrap">
<header>
  <div>
    <span class="badge" id="badge"></span>
    <h1><span id="titleA"></span> <span class="accent" id="titleB"></span></h1>
    <p class="sub" id="subtitle"></p>
  </div>
  <nav class="langs" id="langSelector" aria-label="Language">
    <button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button>
  </nav>
</header>
<section class="stats" id="stats"></section>
<section class="filters">
  <label><span id="lblSearch"></span><input id="fQuery" type="search"></label>
  <label><span id="lblBiome"></span><select id="fBiome"></select></label>
  <label><span id="lblGroup"></span><select id="fGroup"></select></label>
  <label><span id="lblStatus"></span><select id="fStatus"></select></label>
</section>
<p class="hint" id="clickHint"></p>
<main class="grid" id="grid"></main>
<section class="detail" id="detail"></section>
<footer id="footer"></footer>
</div>
<script>
const I18N = __I18N__;
const DOC_LANG = {en:"en", pt:"pt-BR", es:"es"};
let lang = localStorage.getItem("ara1032-lang") || "en";
if (!I18N[lang]) lang = "en";
let dataset = null, report = null, selectedId = null;
const t = k => (I18N[lang] && I18N[lang][k]) || I18N.en[k] || k;
const esc = s => String(s).replace(/[&<>"']/g, c =>
  ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const $ = id => document.getElementById(id);

function fillSelect(id, values, prefix){
  const el = $(id), current = el.value;
  el.innerHTML = `<option value="">${esc(t("all"))}</option>` + values.map(v =>
    `<option value="${esc(v)}">${esc(t(prefix + v))}</option>`).join("");
  el.value = current;
}
function buildFilters(){
  const biomes = [...new Set(dataset.habitats.map(h => h.biome))].sort();
  const groups = [...new Set(dataset.habitats.flatMap(h => h.species.map(s => s.group)))].sort();
  const statuses = [...new Set(dataset.habitats.flatMap(h => h.species.map(s => s.status)))].sort();
  fillSelect("fBiome", biomes, "biome_");
  fillSelect("fGroup", groups, "group_");
  fillSelect("fStatus", statuses, "status_");
}
function renderStats(){
  const x = report.totals;
  const items = [[x.habitats, "habitats"], [x.species_records, "speciesRecords"],
    [x.threatened_records, "threatened"], [x.endemic_records, "endemic"],
    [x.avg_shannon.toFixed(2), "avgShannon"],
    [x.total_area_ha.toLocaleString(), "totalArea"]];
  $("stats").innerHTML = items.map(([v, k]) =>
    `<div class="stat"><b>${esc(v)}</b><span>${esc(t(k))}</span></div>`).join("");
}
function renderGrid(){
  const grid = $("grid");
  if (!report.habitats.length){
    grid.innerHTML = `<div class="empty">${esc(t("noResults"))}</div>`;
    $("detail").innerHTML = "";
    return;
  }
  if (!report.habitats.some(h => h.id === selectedId))
    selectedId = report.habitats[0].id;
  grid.innerHTML = report.habitats.map(h => `
    <button class="card ${h.id === selectedId ? "selected" : ""}" data-id="${esc(h.id)}">
      <span class="biome">${esc(t("biome_" + h.biome))}</span>
      <h2>${esc(h.name)}</h2>
      <div class="score"><b>${h.priority_score.toFixed(1)}</b>
        <span class="pill ${esc(h.priority)}">${esc(t(h.priority))}</span></div>
      <div class="bar"><i style="width:${h.priority_score}%"></i></div>
      <div class="meta">
        <span>${esc(t("richness"))} <b>${h.richness}</b></span>
        <span>${esc(t("shannon"))} <b>${h.shannon.toFixed(2)}</b></span>
        <span>${esc(t("threatened"))} <b>${h.threatened}</b></span>
        <span>${esc(t("endemic"))} <b>${h.endemic}</b></span>
        <span><b>${h.matched_species}</b> ${esc(t("matched"))}</span>
      </div>
    </button>`).join("");
  grid.querySelectorAll(".card").forEach(card =>
    card.addEventListener("click", () => { selectedId = card.dataset.id; renderGrid(); }));
  renderDetail();
}
function renderDetail(){
  const h = report.habitats.find(x => x.id === selectedId);
  if (!h){ $("detail").innerHTML = ""; return; }
  const rows = h.species.map(s => `<tr><td>${esc(s.name)}</td>
    <td>${esc(t("group_" + s.group))}</td><td>${esc(t("status_" + s.status))}</td>
    <td>${esc(s.abundance)}</td><td>${esc(s.endemic ? t("yes") : t("no"))}</td></tr>`).join("");
  const threats = h.threats.map(th => `<div class="threat">
      <span class="name">${esc(t("threat_" + th.name))}</span>
      <span class="track"><i style="width:${th.severity * 20}%"></i></span>
      <span class="sev">${esc(t("severity"))} ${th.severity}/5</span></div>`).join("");
  $("detail").innerHTML = `
    <span class="biome" style="color:var(--lime);text-transform:uppercase;letter-spacing:.1em;font-size:12px">
      ${esc(t("biome_" + h.biome))}</span>
    <h2>${esc(h.name)}</h2>
    <div class="meta">
      <span>${esc(t("priority"))} <b>${h.priority_score.toFixed(1)} · ${esc(t(h.priority))}</b></span>
      <span>${esc(t("richness"))} <b>${h.richness}</b></span>
      <span>${esc(t("shannon"))} <b>${h.shannon.toFixed(2)}</b></span>
      <span>${esc(t("evenness"))} <b>${h.evenness.toFixed(2)}</b></span>
      <span>${esc(t("area"))} <b>${h.area_ha.toLocaleString()} ha</b></span>
    </div>
    <h3>${esc(t("threats"))}</h3>${threats}
    <h3>${esc(t("species"))}</h3>
    <div class="tablewrap"><table><thead><tr>
      <th>${esc(t("colName"))}</th><th>${esc(t("colGroup"))}</th>
      <th>${esc(t("colStatus"))}</th><th>${esc(t("colAbundance"))}</th>
      <th>${esc(t("colEndemic"))}</th></tr></thead><tbody>${rows}</tbody></table></div>`;
}
function renderStatic(){
  document.documentElement.lang = DOC_LANG[lang];
  document.title = t("title") + " · ARA 1032";
  const words = t("title").split(" ");
  $("titleA").textContent = words.slice(0, -1).join(" ");
  $("titleB").textContent = words[words.length - 1];
  $("badge").textContent = t("badge");
  $("subtitle").textContent = t("subtitle");
  $("lblSearch").textContent = t("search");
  $("fQuery").placeholder = t("searchPlaceholder");
  $("lblBiome").textContent = t("biome");
  $("lblGroup").textContent = t("group");
  $("lblStatus").textContent = t("status");
  $("clickHint").textContent = t("clickHint");
  $("footer").textContent = t("footer");
  document.querySelectorAll("#langSelector button").forEach(b =>
    b.classList.toggle("active", b.dataset.lang === lang));
}
async function applyFilters(){
  const filters = {};
  if ($("fQuery").value.trim()) filters.query = $("fQuery").value.trim();
  if ($("fBiome").value) filters.biome = $("fBiome").value;
  if ($("fGroup").value) filters.group = $("fGroup").value;
  if ($("fStatus").value) filters.status = $("fStatus").value;
  const res = await fetch("/api/atlas", {method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({habitats: dataset.habitats, filters})});
  report = await res.json();
  renderStats(); renderGrid();
}
document.querySelectorAll("#langSelector button").forEach(b =>
  b.addEventListener("click", () => {
    lang = b.dataset.lang;
    localStorage.setItem("ara1032-lang", lang);
    renderStatic(); buildFilters(); renderStats(); renderGrid();
  }));
["fQuery", "fBiome", "fGroup", "fStatus"].forEach(id =>
  $(id).addEventListener("input", applyFilters));
fetch("/api/demo").then(r => r.json()).then(data => {
  dataset = data.dataset; report = data.report;
  renderStatic(); buildFilters(); renderStats(); renderGrid();
});
</script>
</body>
</html>
"""


def render_page():
    return PAGE.replace("__I18N__", json.dumps(I18N, ensure_ascii=False))

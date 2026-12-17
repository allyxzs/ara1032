"""Core of ARA 1032 — Biodiversity Atlas.

Maps habitats and their species records, then computes testable
conservation indicators per habitat: species richness, Shannon
diversity index, evenness, threatened share, endemism and a
transparent conservation-priority score. Everything is local,
deterministic and standard-library only. The bundled demo dataset
is fictional/illustrative: it does not replace field surveys or
official environmental agencies.
"""

import math
from xml.sax.saxutils import escape

VERSION = "1.0.0"
AGENT = "ara1032"
PORT = 10320
REFERENCE_DATE = "2026-12-17"

STATUSES = ("LC", "NT", "VU", "EN", "CR", "DD")
THREATENED = ("VU", "EN", "CR")


def _species(name, group, status, abundance, endemic=False):
    return {
        "name": name,
        "group": group,
        "status": status,
        "abundance": abundance,
        "endemic": endemic,
    }


def _threat(name, severity):
    return {"name": name, "severity": severity}


# Fictional, illustrative demo dataset (fixed reference date).
DEMO_DATASET = {
    "habitats": [
        {
            "id": "amazon-floodplain",
            "name": "Northern Amazon Floodplain",
            "biome": "rainforest",
            "area_ha": 18400,
            "threats": [_threat("deforestation", 4), _threat("illegal-mining", 3),
                        _threat("fire", 2)],
            "species": [
                _species("jaguar", "mammal", "NT", 14),
                _species("harpy eagle", "bird", "VU", 6),
                _species("pink river dolphin", "mammal", "EN", 22),
                _species("poison frog", "amphibian", "VU", 180, True),
                _species("kapok tree", "plant", "LC", 340),
                _species("morpho butterfly", "insect", "LC", 520),
                _species("arapaima", "fish", "DD", 48),
                _species("spider monkey", "mammal", "VU", 37),
            ],
        },
        {
            "id": "cerrado-plateau",
            "name": "Cerrado Plateau Grassland",
            "biome": "savanna",
            "area_ha": 9200,
            "threats": [_threat("agriculture-expansion", 5), _threat("fire", 4)],
            "species": [
                _species("maned wolf", "mammal", "NT", 11),
                _species("giant anteater", "mammal", "VU", 9),
                _species("hoary fox", "mammal", "NT", 16, True),
                _species("red-legged seriema", "bird", "LC", 64),
                _species("burrowing owl", "bird", "LC", 42),
                _species("pequi tree", "plant", "LC", 210, True),
                _species("leafcutter ant", "insect", "LC", 900),
            ],
        },
        {
            "id": "atlantic-ridge",
            "name": "Atlantic Forest Ridge",
            "biome": "atlantic-forest",
            "area_ha": 5400,
            "threats": [_threat("fragmentation", 5), _threat("poaching", 3),
                        _threat("invasive-species", 3)],
            "species": [
                _species("golden lion tamarin", "mammal", "EN", 28, True),
                _species("keel-billed toucan", "bird", "LC", 55),
                _species("glass frog", "amphibian", "VU", 96, True),
                _species("ridge bromeliad", "plant", "NT", 430, True),
                _species("ocelot", "mammal", "LC", 13),
                _species("owl butterfly", "insect", "LC", 260),
                _species("pit viper", "reptile", "LC", 31),
            ],
        },
        {
            "id": "pantanal-basin",
            "name": "Pantanal Wetland Basin",
            "biome": "wetland",
            "area_ha": 22100,
            "threats": [_threat("drought", 4), _threat("cattle-ranching", 3),
                        _threat("pollution", 2)],
            "species": [
                _species("jabiru stork", "bird", "LC", 88),
                _species("capybara", "mammal", "LC", 310),
                _species("giant otter", "mammal", "EN", 19),
                _species("yacare caiman", "reptile", "LC", 145),
                _species("hyacinth macaw", "bird", "VU", 34),
                _species("water hyacinth", "plant", "LC", 1200),
                _species("pacu", "fish", "LC", 640),
            ],
        },
        {
            "id": "caatinga-scrubland",
            "name": "Caatinga Dry Scrubland",
            "biome": "dry-forest",
            "area_ha": 7600,
            "threats": [_threat("desertification", 4),
                        _threat("charcoal-extraction", 3),
                        _threat("overgrazing", 3)],
            "species": [
                _species("Lear's macaw", "bird", "EN", 21, True),
                _species("mandacaru cactus", "plant", "LC", 380, True),
                _species("three-banded armadillo", "mammal", "VU", 17, True),
                _species("caatinga parakeet", "bird", "LC", 140, True),
                _species("puma", "mammal", "LC", 8),
                _species("white-tufted marmoset", "mammal", "LC", 73, True),
            ],
        },
        {
            "id": "mangrove-estuary",
            "name": "Coastal Mangrove Estuary",
            "biome": "mangrove",
            "area_ha": 3100,
            "threats": [_threat("coastal-development", 5),
                        _threat("plastic-pollution", 4),
                        _threat("oil-spill-risk", 3)],
            "species": [
                _species("scarlet ibis", "bird", "LC", 210),
                _species("mangrove crab", "invertebrate", "LC", 1500),
                _species("Antillean manatee", "mammal", "VU", 12),
                _species("red mangrove", "plant", "LC", 890),
                _species("lined seahorse", "fish", "VU", 46),
                _species("osprey", "bird", "LC", 18),
                _species("mudskipper", "fish", "LC", 320),
            ],
        },
    ]
}


def shannon_index(abundances):
    """Shannon diversity H' = -sum(p * ln p). 0 for a single species."""
    total = float(sum(abundances))
    if total <= 0:
        return 0.0
    return -sum((a / total) * math.log(a / total) for a in abundances if a > 0)


def priority_label(score):
    if score >= 70:
        return "critical"
    if score >= 50:
        return "high"
    if score >= 30:
        return "medium"
    return "low"


def priority_score(richness, threatened_share, endemic_share, avg_severity):
    """Transparent 0-100 score: threatened 35, endemism 25,
    threat pressure 25, richness (capped at 20 species) 15."""
    score = (
        threatened_share * 35
        + endemic_share * 25
        + (avg_severity / 5.0) * 25
        + (min(richness, 20) / 20.0) * 15
    )
    return round(score, 1)


def _validate_habitat(raw, index):
    if not isinstance(raw, dict):
        raise ValueError(f"habitats[{index}] must be an object")
    for field in ("id", "name", "biome", "species"):
        if field not in raw:
            raise ValueError(f"habitats[{index}] is missing '{field}'")
    species = raw["species"]
    if not isinstance(species, list) or not species:
        raise ValueError(f"habitats[{index}].species must be a non-empty list")
    for j, sp in enumerate(species):
        if not isinstance(sp, dict):
            raise ValueError(f"habitats[{index}].species[{j}] must be an object")
        for field in ("name", "group", "status", "abundance"):
            if field not in sp:
                raise ValueError(
                    f"habitats[{index}].species[{j}] is missing '{field}'")
        if str(sp["status"]).upper() not in STATUSES:
            raise ValueError(
                f"habitats[{index}].species[{j}].status must be one of "
                + ", ".join(STATUSES))
        if not isinstance(sp["abundance"], (int, float)) or sp["abundance"] <= 0:
            raise ValueError(
                f"habitats[{index}].species[{j}].abundance must be > 0")
    for j, th in enumerate(raw.get("threats", [])):
        if not isinstance(th, dict) or "name" not in th or "severity" not in th:
            raise ValueError(
                f"habitats[{index}].threats[{j}] needs name and severity")
        if not (1 <= th["severity"] <= 5):
            raise ValueError(
                f"habitats[{index}].threats[{j}].severity must be 1..5")
    area = raw.get("area_ha", 0)
    if not isinstance(area, (int, float)) or area < 0:
        raise ValueError(f"habitats[{index}].area_ha must be >= 0")


def habitat_metrics(raw):
    """Compute the indicator block for one validated habitat."""
    species = [
        {
            "name": str(sp["name"]),
            "group": str(sp["group"]).lower(),
            "status": str(sp["status"]).upper(),
            "abundance": sp["abundance"],
            "endemic": bool(sp.get("endemic", False)),
        }
        for sp in raw["species"]
    ]
    threats = [
        {"name": str(th["name"]), "severity": th["severity"]}
        for th in raw.get("threats", [])
    ]
    richness = len(species)
    shannon = shannon_index([sp["abundance"] for sp in species])
    evenness = shannon / math.log(richness) if richness > 1 else 0.0
    threatened = sum(1 for sp in species if sp["status"] in THREATENED)
    endemic = sum(1 for sp in species if sp["endemic"])
    avg_severity = (
        sum(th["severity"] for th in threats) / len(threats) if threats else 0.0
    )
    score = priority_score(
        richness, threatened / richness, endemic / richness, avg_severity)
    return {
        "id": str(raw["id"]),
        "name": str(raw["name"]),
        "biome": str(raw["biome"]).lower(),
        "area_ha": raw.get("area_ha", 0),
        "richness": richness,
        "shannon": round(shannon, 4),
        "evenness": round(evenness, 4),
        "threatened": threatened,
        "threatened_share": round(threatened / richness, 4),
        "endemic": endemic,
        "endemic_share": round(endemic / richness, 4),
        "threat_pressure": round(avg_severity, 2),
        "priority_score": score,
        "priority": priority_label(score),
        "threats": threats,
        "species": species,
    }


def _matches(habitat, filters):
    """Return matched-species count, or None if the habitat is filtered out."""
    biome = filters.get("biome")
    if biome and habitat["biome"] != str(biome).lower():
        return None
    min_priority = filters.get("min_priority")
    if min_priority is not None and habitat["priority_score"] < float(min_priority):
        return None
    group = filters.get("group")
    status = filters.get("status")
    query = str(filters.get("query", "")).strip().lower()
    matched = habitat["species"]
    if group:
        matched = [sp for sp in matched if sp["group"] == str(group).lower()]
    if status:
        matched = [sp for sp in matched if sp["status"] == str(status).upper()]
    if query:
        in_habitat = query in habitat["name"].lower() or query in habitat["biome"]
        by_name = [sp for sp in matched if query in sp["name"].lower()]
        if by_name:
            matched = by_name
        elif not in_habitat:
            return None
    if (group or status) and not matched:
        return None
    return len(matched)


def atlas(payload):
    """Main analysis. Payload: {"habitats": [...], "filters": {...}}.

    Metrics always describe the full habitat; filters only select
    which habitats are returned and report matched_species per habitat.
    """
    if not isinstance(payload, dict) or "habitats" not in payload:
        raise ValueError("payload must be an object with a 'habitats' list")
    raw_habitats = payload["habitats"]
    if not isinstance(raw_habitats, list) or not raw_habitats:
        raise ValueError("'habitats' must be a non-empty list")
    filters = payload.get("filters") or {}
    if not isinstance(filters, dict):
        raise ValueError("'filters' must be an object")

    all_habitats = []
    for i, raw in enumerate(raw_habitats):
        _validate_habitat(raw, i)
        all_habitats.append(habitat_metrics(raw))

    selected = []
    for habitat in all_habitats:
        matched = _matches(habitat, filters)
        if matched is not None:
            entry = dict(habitat)
            entry["matched_species"] = matched
            selected.append(entry)
    selected.sort(key=lambda h: (-h["priority_score"], h["id"]))

    by_biome, by_group, by_status = {}, {}, {}
    for habitat in all_habitats:
        by_biome[habitat["biome"]] = by_biome.get(habitat["biome"], 0) + 1
        for sp in habitat["species"]:
            by_group[sp["group"]] = by_group.get(sp["group"], 0) + 1
            by_status[sp["status"]] = by_status.get(sp["status"], 0) + 1

    records = sum(h["richness"] for h in all_habitats)
    return {
        "agent": AGENT,
        "reference_date": REFERENCE_DATE,
        "filters": filters,
        "totals": {
            "habitats": len(all_habitats),
            "habitats_selected": len(selected),
            "species_records": records,
            "unique_species": len(
                {sp["name"].lower() for h in all_habitats for sp in h["species"]}),
            "threatened_records": sum(h["threatened"] for h in all_habitats),
            "endemic_records": sum(h["endemic"] for h in all_habitats),
            "total_area_ha": sum(h["area_ha"] for h in all_habitats),
            "avg_shannon": round(
                sum(h["shannon"] for h in all_habitats) / len(all_habitats), 4),
        },
        "by_biome": dict(sorted(by_biome.items())),
        "by_group": dict(sorted(by_group.items())),
        "by_status": {s: by_status.get(s, 0) for s in STATUSES},
        "priority_ranking": [h["id"] for h in selected],
        "habitats": selected,
    }


def demo_report():
    return atlas(DEMO_DATASET)


def grafico_svg(report=None):
    """Deterministic SVG: conservation-priority bars per habitat."""
    report = report or demo_report()
    habitats = report["habitats"]
    width, row_h, top = 960, 64, 110
    height = top + row_h * len(habitats) + 56
    bar_x, bar_max = 330, 470
    colors = {"critical": "#f87171", "high": "#fbbf24",
               "medium": "#a3e635", "low": "#34d399"}
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
        f'height="{height}" viewBox="0 0 {width} {height}">',
        f'<rect width="{width}" height="{height}" rx="24" fill="#07130c"/>',
        '<text x="40" y="52" font-family="sans-serif" font-size="30" '
        'font-weight="bold" fill="#ecfccb">Biodiversity Atlas — '
        'conservation priority</text>',
        '<text x="40" y="82" font-family="sans-serif" font-size="16" '
        'fill="#a7b8a4">ARA 1032 · illustrative demo data · '
        f'{REFERENCE_DATE}</text>',
    ]
    for i, habitat in enumerate(habitats):
        y = top + i * row_h
        score = habitat["priority_score"]
        bar_w = round(bar_max * score / 100.0, 1)
        color = colors[habitat["priority"]]
        lines.append(
            f'<text x="40" y="{y + 30}" font-family="sans-serif" '
            f'font-size="17" fill="#e7f5e0">{escape(habitat["name"])}</text>')
        lines.append(
            f'<rect x="{bar_x}" y="{y + 8}" width="{bar_max}" height="26" '
            'rx="13" fill="#12291a"/>')
        lines.append(
            f'<rect x="{bar_x}" y="{y + 8}" width="{bar_w}" height="26" '
            f'rx="13" fill="{color}"/>')
        lines.append(
            f'<text x="{bar_x + bar_max + 18}" y="{y + 30}" '
            'font-family="sans-serif" font-size="18" font-weight="bold" '
            f'fill="{color}">{score:.1f} · {habitat["priority"]}</text>')
        lines.append(
            f'<text x="40" y="{y + 54}" font-family="sans-serif" '
            f'font-size="13" fill="#8fa58c">{escape(habitat["biome"])} · '
            f'richness {habitat["richness"]} · Shannon '
            f'{habitat["shannon"]:.2f} · threatened '
            f'{habitat["threatened"]} · endemic {habitat["endemic"]}</text>')
    lines.append("</svg>")
    return "\n".join(lines) + "\n"

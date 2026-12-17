"""CLI for ARA 1032 — demo / atlas / grafico / serve / --version.

English is the main language; --lang en|pt|es localizes the
human-readable demo/atlas summaries (JSON keys stay stable).
"""

import argparse
import json
import sys

from .core import PORT, VERSION, atlas, demo_report, grafico_svg
from .server import serve

LABELS = {
    "en": {
        "title": "Biodiversity Atlas — ARA 1032 (illustrative demo data)",
        "habitats": "habitats", "records": "species records",
        "threatened": "threatened", "endemic": "endemic",
        "priority": "priority", "richness": "richness", "shannon": "Shannon",
        "note": "Fictional data; does not replace field surveys or official agencies.",
    },
    "pt": {
        "title": "Atlas de Biodiversidade — ARA 1032 (dados fictícios de demonstração)",
        "habitats": "habitats", "records": "registros de espécies",
        "threatened": "ameaçadas", "endemic": "endêmicas",
        "priority": "prioridade", "richness": "riqueza", "shannon": "Shannon",
        "note": "Dados fictícios; não substitui levantamento de campo nem órgãos oficiais.",
    },
    "es": {
        "title": "Atlas de Biodiversidad — ARA 1032 (datos ficticios de demostración)",
        "habitats": "hábitats", "records": "registros de especies",
        "threatened": "amenazadas", "endemic": "endémicas",
        "priority": "prioridad", "richness": "riqueza", "shannon": "Shannon",
        "note": "Datos ficticios; no sustituye el relevamiento de campo ni a los organismos oficiales.",
    },
}


def print_summary(report, lang="en"):
    labels = LABELS[lang]
    totals = report["totals"]
    print(labels["title"])
    print(f"{totals['habitats']} {labels['habitats']} · "
          f"{totals['species_records']} {labels['records']} · "
          f"{totals['threatened_records']} {labels['threatened']} · "
          f"{totals['endemic_records']} {labels['endemic']}")
    for habitat in report["habitats"]:
        print(f"- {habitat['name']} [{habitat['biome']}] "
              f"{labels['priority']} {habitat['priority_score']:.1f} "
              f"({habitat['priority']}) · {labels['richness']} "
              f"{habitat['richness']} · {labels['shannon']} "
              f"{habitat['shannon']:.2f} · {labels['threatened']} "
              f"{habitat['threatened']} · {labels['endemic']} "
              f"{habitat['endemic']}")
    print(labels["note"])


def main(argv=None):
    parser = argparse.ArgumentParser(prog="ara1032",
                                     description="ARA 1032 Biodiversity Atlas")
    parser.add_argument("--version", action="version",
                        version=f"ara1032 {VERSION}")
    sub = parser.add_subparsers(dest="command")

    p_demo = sub.add_parser("demo", help="deterministic offline demo")
    p_demo.add_argument("--lang", choices=("en", "pt", "es"), default="en")
    p_demo.add_argument("--json", action="store_true", help="print JSON report")

    p_atlas = sub.add_parser("atlas", help="analyze a habitats JSON file")
    p_atlas.add_argument("file")
    p_atlas.add_argument("--lang", choices=("en", "pt", "es"), default="en")
    p_atlas.add_argument("--json", action="store_true", help="print JSON report")
    p_atlas.add_argument("--biome")
    p_atlas.add_argument("--group")
    p_atlas.add_argument("--status")
    p_atlas.add_argument("--query")

    p_grafico = sub.add_parser("grafico", help="write the priority chart SVG")
    p_grafico.add_argument("path", nargs="?", default="assets/grafico.svg")

    p_serve = sub.add_parser("serve", help="serve the web page on 127.0.0.1")
    p_serve.add_argument("--port", type=int, default=PORT)

    args = parser.parse_args(argv)
    try:
        if args.command == "demo":
            report = demo_report()
            if args.json:
                print(json.dumps(report, ensure_ascii=False, indent=2))
            else:
                print_summary(report, args.lang)
        elif args.command == "atlas":
            with open(args.file, encoding="utf-8") as handle:
                payload = json.load(handle)
            filters = {key: getattr(args, key)
                       for key in ("biome", "group", "status", "query")
                       if getattr(args, key)}
            if filters:
                payload["filters"] = {**payload.get("filters", {}), **filters}
            report = atlas(payload)
            if args.json:
                print(json.dumps(report, ensure_ascii=False, indent=2))
            else:
                print_summary(report, args.lang)
        elif args.command == "grafico":
            with open(args.path, "w", encoding="utf-8") as handle:
                handle.write(grafico_svg())
            print(f"wrote {args.path}")
        elif args.command == "serve":
            serve(args.port)
        else:
            parser.print_help()
            return 2
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

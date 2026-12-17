#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif with PIL.

Mirrors the real dark premium UI: deep-green glass cards, lime
accent, habitat grid with priority bars. Deterministic output.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "src"))
from atlas_biodiversidade.core import demo_report  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ASSETS = os.path.join(ROOT, "assets")

BG = (5, 20, 12)
CARD = (18, 42, 28)
LINE = (52, 92, 58)
LIME = (163, 230, 53)
LIME2 = (217, 249, 157)
INK = (236, 252, 203)
MUTED = (167, 184, 164)
AMBER = (251, 191, 36)


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for base in ("/usr/share/fonts/truetype/dejavu/", ""):
        try:
            return ImageFont.truetype(base + name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def draw_scene(width, height, highlight=0, progress=1.0):
    report = demo_report()
    habitats = report["habitats"]
    totals = report["totals"]
    img = Image.new("RGB", (width, height), BG)
    d = ImageDraw.Draw(img, "RGBA")
    # Soft lime glows, like the page gradients.
    d.ellipse([width * 0.62, -height * 0.45, width * 1.15, height * 0.25],
              fill=(163, 230, 53, 26))
    d.ellipse([-width * 0.25, height * 0.35, width * 0.3, height * 0.95],
              fill=(52, 211, 153, 20))
    pad = int(width * 0.045)
    # Header: badge, title, subtitle, language pills.
    d.rounded_rectangle([pad, pad, pad + 300, pad + 30], 15,
                        outline=LINE, fill=(163, 230, 53, 18))
    d.text((pad + 16, pad + 7), "ARA 1032 · ILLUSTRATIVE DEMO DATA",
           font=font(13, True), fill=LIME2)
    d.text((pad, pad + 46), "Biodiversity", font=font(52, True), fill=INK)
    title_w = d.textlength("Biodiversity ", font=font(52, True))
    d.text((pad + title_w, pad + 46), "Atlas", font=font(52, True), fill=LIME)
    d.text((pad, pad + 112),
           "Habitats, species and conservation priority — mapped locally.",
           font=font(19), fill=MUTED)
    pill_x = width - pad - 196
    d.rounded_rectangle([pill_x, pad, width - pad, pad + 42], 21,
                        outline=LINE, fill=CARD)
    for i, code in enumerate(("EN", "PT", "ES")):
        x = pill_x + 6 + i * 62
        if i == 0:
            d.rounded_rectangle([x, pad + 5, x + 56, pad + 37], 16, fill=LIME)
            d.text((x + 15, pad + 12), code, font=font(15, True), fill=(18, 36, 10))
        else:
            d.text((x + 15, pad + 12), code, font=font(15, True), fill=MUTED)
    # Stat cards.
    stats = [(str(totals["habitats"]), "HABITATS"),
             (str(totals["species_records"]), "SPECIES RECORDS"),
             (str(totals["threatened_records"]), "THREATENED"),
             (str(totals["endemic_records"]), "ENDEMIC"),
             (f"{totals['avg_shannon']:.2f}", "AVG. SHANNON H'"),
             (f"{totals['total_area_ha']:,}", "TOTAL AREA (HA)")]
    y = pad + 152
    gap = 14
    card_w = (width - 2 * pad - gap * 5) / 6
    for i, (value, label) in enumerate(stats):
        x = pad + i * (card_w + gap)
        d.rounded_rectangle([x, y, x + card_w, y + 92], 20,
                            outline=LINE, fill=CARD)
        d.text((x + 18, y + 14), value, font=font(34, True), fill=LIME2)
        d.text((x + 18, y + 60), label, font=font(12, True), fill=MUTED)
    # Habitat grid (hero): 3 x 2 clickable cards.
    y += 92 + 26
    cols, rows = 3, 2
    card_w = (width - 2 * pad - gap * (cols - 1)) / cols
    card_h = (height - y - pad - gap * (rows - 1)) / rows
    for i, habitat in enumerate(habitats):
        x = pad + (i % cols) * (card_w + gap)
        cy = y + (i // cols) * (card_h + gap)
        selected = i == highlight
        d.rounded_rectangle([x, cy, x + card_w, cy + card_h], 24,
                            outline=LIME if selected else LINE,
                            width=3 if selected else 1, fill=CARD)
        d.text((x + 22, cy + 18), habitat["biome"].upper().replace("-", " "),
               font=font(13, True), fill=LIME)
        name = habitat["name"]
        size = 23
        name_font = font(size, True)
        while d.textlength(name, font=name_font) > card_w - 44 and size > 15:
            size -= 1
            name_font = font(size, True)
        d.text((x + 22, cy + 42), name, font=name_font, fill=INK)
        d.text((x + 22, cy + 84), f"{habitat['priority_score']:.1f}",
               font=font(46, True), fill=INK)
        score_w = d.textlength(f"{habitat['priority_score']:.1f}",
                               font=font(46, True))
        pill_color = AMBER if habitat["priority"] == "high" else LIME2
        d.rounded_rectangle([x + 34 + score_w, cy + 98,
                             x + 34 + score_w + 92, cy + 128], 15,
                            outline=pill_color)
        d.text((x + 48 + score_w, cy + 104), habitat["priority"],
               font=font(15, True), fill=pill_color)
        bar_y = cy + 146
        d.rounded_rectangle([x + 22, bar_y, x + card_w - 22, bar_y + 10], 5,
                            fill=(18, 41, 26))
        fill_w = (card_w - 44) * habitat["priority_score"] / 100.0 * progress
        if fill_w > 10:
            d.rounded_rectangle([x + 22, bar_y, x + 22 + fill_w, bar_y + 10],
                                5, fill=LIME)
        meta = (f"Richness {habitat['richness']}    "
                f"Shannon {habitat['shannon']:.2f}")
        meta2 = (f"Threatened {habitat['threatened']}    "
                 f"Endemic {habitat['endemic']}")
        d.text((x + 22, bar_y + 22), meta, font=font(15), fill=MUTED)
        d.text((x + 22, bar_y + 46), meta2, font=font(15), fill=MUTED)
    return img


def main():
    os.makedirs(ASSETS, exist_ok=True)
    print_path = os.path.join(ASSETS, "print.png")
    draw_scene(1280, 860, highlight=0).save(print_path)
    print(f"wrote {print_path}")
    frames = []
    for step in range(18):
        highlight = (step // 3) % 6
        progress = min(1.0, 0.35 + 0.22 * (step % 3))
        frames.append(draw_scene(960, 645, highlight=highlight,
                                 progress=progress))
    gif_path = os.path.join(ASSETS, "demo.gif")
    frames[0].save(gif_path, save_all=True, append_images=frames[1:],
                   duration=420, loop=0)
    print(f"wrote {gif_path}")


if __name__ == "__main__":
    main()

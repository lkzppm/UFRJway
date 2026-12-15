#!/usr/bin/env python3
"""Generate the UFRJway brand SVGs.

Two pieces of artwork:

* The **symbol** (the logo): a Corinthian helmet in profile on two wheels, hand-drawn below as plain
  path data. Yellow fan crest, blue helmet; the cheek piece and the neck guard are the fenders.
* The **monogram** "-UW->" (app icon, splash, avatar): a notched yellow tail runs into the U, the W
  follows flush against it and a yellow arrow leaves from the W's last arm.

Letters (monogram and the "UFRJway" wordmark) are the real Montserrat Black Italic glyphs (the
typeface of the UFRJ sigla, SIL OFL 1.1, docs/brand/fonts/), converted to outlines so the SVGs never
depend on an installed font.

    python3 -m venv .venv-brand && .venv-brand/bin/pip install -r docs/brand/source/requirements.txt
    .venv-brand/bin/python docs/brand/source/build_svgs.py      # then: pnpm brand

Writes docs/brand/{logo-symbol,logo-symbol-negative,logo-mark,logo-mark-negative,logo-horizontal,
logo-horizontal-negative,logo-lockup-negative,logo-wordmark-negative,logo-symbol-layers-negative}.svg and
docs/brand/mark-geometry.json (artwork boxes for build-assets.mjs).
"""
from __future__ import annotations

import io
import json
import math
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

BRAND = Path(__file__).resolve().parent.parent
FONT_VF = BRAND / "fonts" / "Montserrat-Italic[wght].ttf"

BLUE, BLUE_LIGHT, YELLOW, WHITE = "#003366", "#1A4D8C", "#F2B705", "#FFFFFF"


def load_black_italic() -> tuple[TTFont, bytes]:
    font = TTFont(FONT_VF)
    instantiateVariableFont(font, {"wght": 900}, inplace=True)
    buf = io.BytesIO()
    font.save(buf)
    data = buf.getvalue()
    return TTFont(io.BytesIO(data)), data


FONT, FONT_BYTES = load_black_italic()
GLYPHS = FONT.getGlyphSet()
CMAP = FONT.getBestCmap()
CAP = FONT["OS/2"].sCapHeight                               # 700 units
SLOPE = math.tan(math.radians(-FONT["post"].italicAngle))   # horizontal shift per unit of height


def outline(name: str, dx: float, baseline: float) -> str:
    """Glyph outline in y-down coordinates with its baseline at `baseline`."""
    pen = SVGPathPen(GLYPHS, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    GLYPHS[name].draw(TransformPen(pen, (1, 0, 0, -1, dx, baseline)))
    return pen.getCommands()


def cap_xs(name: str) -> list[int]:
    """x coordinates of the outline points sitting on the cap line (stem tops)."""
    rec = RecordingPen()
    GLYPHS[name].draw(rec)
    pts = [p for _, args in rec.value for p in args]
    top = max(y for _, y in pts)
    return sorted({round(x) for x, y in pts if y >= top - 2})


def poly(points: list[tuple[float, float]]) -> str:
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in points) + " Z"


def build_mark() -> dict:
    """The mark in font units, y-down, cap line at y=0 and baseline at y=CAP."""
    u, w = CMAP[ord("U")], CMAP[ord("W")]
    ux, wx = cap_xs(u), cap_xs(w)
    u_left, u_right, stem = ux[0], ux[-1], ux[1] - ux[0]
    w_dx = u_right - wx[0]                  # the W's first arm starts where the U's last stem ends
    w_end = w_dx + wx[-1]                   # top-right corner of the W's last arm
    t = stem                                # tail and shaft are as thick as a stem

    # Tail, drawn *under* the letters: its right end hides inside the slanted U stem.
    x0, notch = u_left - 2.0 * t, 0.5 * t
    tail = poly([(x0, 0), (u_left + 60, 0), (u_left + 60 - SLOPE * t, t), (x0 - SLOPE * t, t),
                 (x0 + notch - SLOPE * t / 2, t / 2)])
    # Shaft, also under the letters: it starts inside the W's last arm, so the visible yellow begins
    # exactly at the arm's diagonal edge (the W stays entirely white).
    shaft_x1 = w_end + 1.0 * t
    shaft = poly([(w_end - 0.85 * t, 0), (shaft_x1 + 1, 0), (shaft_x1 + 1, t), (w_end - 0.85 * t, t)])
    head_len, head_half, cy = 1.35 * t, 1.2 * t, t / 2
    head = poly([(shaft_x1, cy - head_half), (shaft_x1 + head_len, cy), (shaft_x1, cy + head_half)])

    letters = outline(u, 0, CAP) + " " + outline(w, w_dx, CAP)
    left = x0 - SLOPE * t
    top = cy - head_half
    box = (left, top, shaft_x1 + head_len - left, CAP + 16 - top)   # +16: U bowl overshoot
    return {"tail": tail, "shaft": shaft, "letters": letters, "head": head, "box": box}


def build_wordmark() -> dict:
    """'UFRJ' + 'way' shaped with HarfBuzz (kerning across the join), baseline at y=0."""
    hb_font = hb.Font(hb.Face(FONT_BYTES))
    buf = hb.Buffer()
    buf.add_str("UFRJway")
    buf.guess_segment_properties()
    hb.shape(hb_font, buf, {"kern": True})
    order = FONT.getGlyphOrder()
    parts, x = ["", ""], 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        parts[0 if info.cluster < 4 else 1] += " " + outline(order[info.codepoint], x + pos.x_offset, 0)
        x += pos.x_advance
    return {"ufrj": parts[0].strip(), "way": parts[1].strip(), "width": x}


MARK, WORD = build_mark(), build_wordmark()

# --- The symbol: Corinthian helmet on two wheels (drawn by hand, y-down, roughly a 1000 px box) ------
# Fan crest: starts in a point above the brow, arches over the dome and falls behind the neck.
CREST = ("M850 112 C760 42 620 20 500 40 C330 70 200 200 170 380 C150 520 160 720 236 880 "
         "C250 800 290 740 300 660 C308 600 312 560 322 520 C345 430 410 340 520 282 "
         "L600 270 C690 240 780 180 850 112 Z")
# The crest's ribs are thin wedges fanning out from the holder; they are cut out of the crest.
RIB_CENTRE, RIB_COUNT, RIB_FROM, RIB_TO, RIB_HALF_ANGLE = (560, 335), 13, 52.0, 226.0, 0.75
HOLDER = "M516 322 L530 262 L600 250 L612 322 Z"
# Dome, nose guard, eye opening running into the slit, cheek piece ending on the front wheel arch,
# neck line and the short flared neck guard.
BODY = ("M345 530 A220 220 0 0 1 785 530 L794 704 L781 726 L752 598 C715 528 630 520 600 552 "
        "C620 615 680 648 730 636 L758 742 L760 764 A75 75 0 0 0 651 728 "
        "C560 716 460 716 400 732 C372 738 346 750 320 768 C340 730 350 680 349 620 Z")
BROW, BROW_WIDTH = "M776 506 C716 462 618 462 566 528", 10
# The happy mascot (apps/mobile HappySymbol): the eye opening is closed (the slit to the nose guard
# stays) and a closed, smiling eye, an arch like the top of a "^", is cut in its place.
HAPPY_BODY = BODY.replace("L752 598 C715 528 630 520 600 552 C620 615 680 648 730 636 L758 742",
                          "L752 598 L730 636 L758 742")
HAPPY_EYE, HAPPY_EYE_WIDTH = "M610 612 C628 560 700 556 716 606", 34
# The sleeping mascot (apps/mobile SleepingSymbol): same closed face, the eye a shut lid, nearly flat
# and drooping a little, with three short lashes hanging from it (so it reads as asleep, not smiling).
SLEEP_EYE = "M606 596 C636 616 688 616 718 596 M630 610 L622 634 M662 616 L662 642 M694 610 L702 634"
SLEEP_EYE_WIDTH = 22
WHEELS, WHEEL_R, HUB_R, ARCH_R = [(412, 792), (690, 792)], 60, 21.6, 75


def ring(cx: float, cy: float, r: float) -> str:
    return f"M{cx - r:g} {cy:g} a{r:g} {r:g} 0 1 0 {2 * r:g} 0 a{r:g} {r:g} 0 1 0 {-2 * r:g} 0 Z"


def rib_wedges() -> str:
    cx, cy = RIB_CENTRE
    out = []
    for i in range(RIB_COUNT):
        a = math.radians(RIB_FROM + i * (RIB_TO - RIB_FROM) / (RIB_COUNT - 1))
        h = math.radians(RIB_HALF_ANGLE)
        p = [(cx + 900 * math.cos(t), cy - 900 * math.sin(t)) for t in (a - h, a + h)]
        out.append(f"M{cx} {cy} L{p[0][0]:.1f} {p[0][1]:.1f} L{p[1][0]:.1f} {p[1][1]:.1f} Z")
    return " ".join(out)


def symbol_box() -> tuple[float, float, float, float]:
    pen = BoundsPen(None)
    for d in (CREST, HOLDER, BODY, *(ring(x, y, WHEEL_R) for x, y in WHEELS)):
        parse_path(d, pen)
    x0, y0, x1, y1 = pen.bounds
    return (x0, y0, x1 - x0, y1 - y0)


RIBS, SYMBOL_BOX = rib_wedges(), symbol_box()


def symbol_group(x: float, y: float, height: float, fg: str) -> str:
    """Symbol scaled to `height`, artwork box's top-left at (x, y). Ribs, brow line and the rear wheel
    arch are masked out (not painted in the background colour), so it works on any surface."""
    bx, by, _, bh = SYMBOL_BOX
    s = height / bh
    white = '<rect x="0" y="0" width="1000" height="1000" fill="#fff"/>'
    rear_x, rear_y = WHEELS[0]
    wheels = " ".join(ring(cx, cy, WHEEL_R) + " " + ring(cx, cy, HUB_R) for cx, cy in WHEELS)
    return (f'<g transform="translate({x:.2f} {y:.2f}) scale({s:.5f}) translate({-bx:.1f} {-by:.1f})">'
            f'<mask id="crest-ribs" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="1000">'
            f'{white}<path fill="#000" d="{RIBS}"/></mask>'
            f'<mask id="helmet-cuts" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="1000">{white}'
            f'<path fill="none" stroke="#000" stroke-width="{BROW_WIDTH}" stroke-linecap="round" d="{BROW}"/>'
            f'<circle cx="{rear_x}" cy="{rear_y}" r="{ARCH_R}" fill="#000"/></mask>'
            f'<path fill="{YELLOW}" mask="url(#crest-ribs)" d="{CREST}"/>'
            f'<path fill="{fg}" d="{HOLDER}"/>'
            f'<path fill="{fg}" mask="url(#helmet-cuts)" d="{BODY}"/>'
            f'<path fill="{fg}" fill-rule="evenodd" d="{wheels}"/></g>')


def feather_sectors() -> list[tuple[float, float]]:
    """Angular span (degrees, counter-clockwise from +x, around RIB_CENTRE) of each feather of the crest:
    the slices between consecutive ribs, plus the two ends."""
    step = (RIB_TO - RIB_FROM) / (RIB_COUNT - 1)
    ribs = [RIB_FROM + i * step for i in range(RIB_COUNT)]
    edges = [RIB_FROM - 40.0] + ribs + [RIB_TO + 50.0]
    return [(edges[i] + (RIB_HALF_ANGLE if i else 0), edges[i + 1] - (RIB_HALF_ANGLE if i < RIB_COUNT else 0))
            for i in range(RIB_COUNT + 1)]


def symbol_layers(x: float, y: float, height: float, fg: str) -> str:
    """The symbol as separate groups for the opening animation (apps/mobile ArrivingSymbol): one group per
    crest feather (`crest-00` is the front tip, the last one the tail), `body` (holder + helmet) and
    `wheels`. Stacked in this order they are the same picture as `symbol_group`."""
    bx, by, _, bh = SYMBOL_BOX
    s = height / bh
    place = f'transform="translate({x:.2f} {y:.2f}) scale({s:.5f}) translate({-bx:.1f} {-by:.1f})"'
    box = 'maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="1000"'
    cx, cy = RIB_CENTRE
    out = []
    for i, (a0, a1) in enumerate(feather_sectors()):
        n = max(2, math.ceil((a1 - a0) / 10) + 1)
        arc = [(cx + 1400 * math.cos(math.radians(a0 + (a1 - a0) * k / (n - 1))),
                cy - 1400 * math.sin(math.radians(a0 + (a1 - a0) * k / (n - 1)))) for k in range(n)]
        sector = f"M{cx} {cy} " + " ".join(f"L{px:.1f} {py:.1f}" for px, py in arc) + " Z"
        out.append(f'<g id="crest-{i:02d}" {place}><mask id="feather-{i:02d}" {box}><path fill="#fff" d="{sector}"/></mask>'
                   f'<path fill="{YELLOW}" mask="url(#feather-{i:02d})" d="{CREST}"/></g>')
    rear_x, rear_y = WHEELS[0]
    out.append(f'<g id="body" {place}><mask id="body-cuts" {box}><rect x="0" y="0" width="1000" height="1000" fill="#fff"/>'
               f'<path fill="none" stroke="#000" stroke-width="{BROW_WIDTH}" stroke-linecap="round" d="{BROW}"/>'
               f'<circle cx="{rear_x}" cy="{rear_y}" r="{ARCH_R}" fill="#000"/></mask>'
               f'<path fill="{fg}" d="{HOLDER}"/><path fill="{fg}" mask="url(#body-cuts)" d="{BODY}"/></g>')
    # Not part of the stacked picture: an alternative `body` for the happy mascot, same canvas.
    out.append(f'<g id="body-happy" {place}><mask id="body-happy-cuts" {box}><rect x="0" y="0" width="1000" height="1000" fill="#fff"/>'
               f'<path fill="none" stroke="#000" stroke-width="{BROW_WIDTH}" stroke-linecap="round" d="{BROW}"/>'
               f'<path fill="none" stroke="#000" stroke-width="{HAPPY_EYE_WIDTH}" stroke-linecap="round" d="{HAPPY_EYE}"/>'
               f'<circle cx="{rear_x}" cy="{rear_y}" r="{ARCH_R}" fill="#000"/></mask>'
               f'<path fill="{fg}" d="{HOLDER}"/><path fill="{fg}" mask="url(#body-happy-cuts)" d="{HAPPY_BODY}"/></g>')
    out.append(f'<g id="body-sleep" {place}><mask id="body-sleep-cuts" {box}><rect x="0" y="0" width="1000" height="1000" fill="#fff"/>'
               f'<path fill="none" stroke="#000" stroke-width="{BROW_WIDTH}" stroke-linecap="round" d="{BROW}"/>'
               f'<path fill="none" stroke="#000" stroke-width="{SLEEP_EYE_WIDTH}" stroke-linecap="round" d="{SLEEP_EYE}"/>'
               f'<circle cx="{rear_x}" cy="{rear_y}" r="{ARCH_R}" fill="#000"/></mask>'
               f'<path fill="{fg}" d="{HOLDER}"/><path fill="{fg}" mask="url(#body-sleep-cuts)" d="{HAPPY_BODY}"/></g>')
    wheels = " ".join(ring(wx, wy, WHEEL_R) + " " + ring(wx, wy, HUB_R) for wx, wy in WHEELS)
    out.append(f'<g id="wheels" {place}><path fill="{fg}" fill-rule="evenodd" d="{wheels}"/></g>')
    return "\n  ".join(out)


def mark_group(x: float, y: float, width: float, letters: str) -> str:
    """Mark scaled to `width`, artwork box's top-left at (x, y)."""
    bx, by, bw, _ = MARK["box"]
    s = width / bw
    return (f'<g transform="translate({x:.2f} {y:.2f}) scale({s:.5f}) translate({-bx:.1f} {-by:.1f})">'
            f'<path fill="{YELLOW}" d="{MARK["tail"]} {MARK["shaft"]}"/>'
            f'<path fill="{letters}" d="{MARK["letters"]}"/>'
            f'<path fill="{YELLOW}" d="{MARK["head"]}"/></g>')


def word_group(x: float, baseline: float, cap_px: float, ufrj: str, way: str) -> str:
    s = cap_px / CAP
    return (f'<g transform="translate({x:.2f} {baseline:.2f}) scale({s:.5f})">'
            f'<path fill="{ufrj}" d="{WORD["ufrj"]}"/><path fill="{way}" d="{WORD["way"]}"/></g>')


def svg(w: float, h: float, bg: str, body: str, comment: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}">\n'
            f"  <!-- {comment}\n       Generated by docs/brand/source/build_svgs.py (letters: Montserrat Black Italic outlines, OFL);\n"
            f'       edit the generator, not this file. The #bg rect is stripped for transparent renders. -->\n'
            f'  <rect id="bg" width="{w:g}" height="{h:g}" fill="{bg}"/>\n  {body}\n</svg>\n')


def main() -> None:
    bx, by, bw, bh = MARK["box"]
    ratio = bh / bw
    geometry: dict = {}

    # Square monograms: 12% margin left/right, vertically centred.
    size, width = 1024, 1024 * 0.76
    height = width * ratio
    x, y = (size - width) / 2, (size - height) / 2
    geometry["mark"] = [round(v, 1) for v in (x, y, width, height)]
    for name, bg, letters, note in [("logo-mark.svg", WHITE, BLUE, "UFRJway monogram, positive"),
                                    ("logo-mark-negative.svg", BLUE, WHITE, "UFRJway monogram, negative")]:
        (BRAND / name).write_text(svg(size, size, bg, mark_group(x, y, width, letters),
                                      f"{note}: yellow tail and arrow, letters in {letters}."))

    # Symbol on its own: 900 px tall with a 62 px margin all round.
    _, _, sw, sh = SYMBOL_BOX
    sym_ratio = sw / sh
    pad, sym_h = 62, 900
    W, H = round(sym_h * sym_ratio + 2 * pad), sym_h + 2 * pad
    for name, bg, fg, note in [("logo-symbol.svg", WHITE, BLUE, "positive"),
                               ("logo-symbol-negative.svg", BLUE, WHITE, "negative")]:
        (BRAND / name).write_text(svg(W, H, bg, symbol_group(pad, pad, sym_h, fg),
                                      f"UFRJway symbol (helmet on two wheels), {note}: yellow crest, helmet in {fg}."))
    geometry["symbol"] = [W, H]

    # The same symbol cut into layers for the opening animation (negative only: it runs on the blue splash).
    (BRAND / "logo-symbol-layers-negative.svg").write_text(
        svg(W, H, BLUE, symbol_layers(pad, pad, sym_h, WHITE),
            "UFRJway symbol in layers (crest feathers, body, wheels) for the opening animation, negative"))
    sbx, sby, _, sbh = SYMBOL_BOX
    k = sym_h / sbh
    frac = lambda px, py: [round((pad + (px - sbx) * k) / W, 4), round((pad + (py - sby) * k) / H, 4)]
    geometry["symbol_layers"] = {
        # Fractions of the symbol image (x of its width, y of its height).
        "crest_pivot": frac(*RIB_CENTRE),
        "wheels": [frac(*w) for w in WHEELS],
        "wheel_radius": round(WHEEL_R * k / W, 4),
        # Direction each feather points, degrees counter-clockwise from +x (the helmet faces +x).
        "feather_angles": [round((a0 + a1) / 2, 1) for a0, a1 in
                           [(max(a0, RIB_FROM - 14.5), min(a1, RIB_TO + 14.5)) for a0, a1 in feather_sectors()]],
    }

    # Horizontal lock-up: symbol + wordmark; the wordmark's cap height is 32% of the symbol and sits
    # centred on its height.
    pad, sym_h = 60, 420
    cap_px = 0.32 * sym_h
    gap = 0.45 * cap_px
    sym_w = sym_h * sym_ratio
    word_w = WORD["width"] * cap_px / CAP
    W = pad + sym_w + gap + word_w + pad
    H = sym_h + 2 * pad
    baseline = pad + sym_h / 2 + cap_px / 2
    for name, bg, fg, way in [("logo-horizontal.svg", WHITE, BLUE, BLUE_LIGHT),
                              ("logo-horizontal-negative.svg", BLUE, WHITE, YELLOW)]:
        body = symbol_group(pad, pad, sym_h, fg) + "\n  " + word_group(pad + sym_w + gap, baseline, cap_px, fg, way)
        (BRAND / name).write_text(svg(round(W), round(H), bg, body, "UFRJway horizontal lock-up: symbol + wordmark"))
    geometry["horizontal"] = [round(W), round(H)]

    # Vertical lock-up for the welcome screen (negative): symbol over the wordmark.
    VW, top, sym_h = 1000, 40, 640
    word_w = 920
    word_cap = word_w * CAP / WORD["width"]
    word_base = top + sym_h + 0.42 * word_cap + word_cap
    VH = word_base + 0.32 * word_cap + 40   # room for the descender of "y"
    body = (symbol_group((VW - sym_h * sym_ratio) / 2, top, sym_h, WHITE) + "\n  " +
            word_group((VW - word_w) / 2, word_base, word_cap, WHITE, YELLOW))
    (BRAND / "logo-lockup-negative.svg").write_text(
        svg(VW, round(VH), BLUE, body, "UFRJway vertical lock-up (welcome screen), negative: symbol over wordmark"))
    geometry["lockup"] = [VW, round(VH)]

    # The lock-up's wordmark on its own: the strip below the symbol band, same width, so the welcome
    # screen can stack the symbol and this image, move them separately and still match the lock-up.
    band = top + sym_h
    (BRAND / "logo-wordmark-negative.svg").write_text(
        svg(VW, round(VH) - band, BLUE, word_group((VW - word_w) / 2, word_base - band, word_cap, WHITE, YELLOW),
            "UFRJway wordmark, negative: the lower strip of the vertical lock-up"))
    # [top of the symbol artwork, its height, height of the wordmark strip], in lock-up units (width 1000).
    geometry["lockup_parts"] = [top, sym_h, round(VH) - band]

    (BRAND / "mark-geometry.json").write_text(json.dumps(geometry, indent=2) + "\n")
    print("wrote", ", ".join(sorted(p.name for p in BRAND.glob("logo-*.svg"))), "+ mark-geometry.json")


if __name__ == "__main__":
    main()

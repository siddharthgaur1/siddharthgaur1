"""Generates the animated SVG assets for this profile README.

Committed so the assets are reproducible rather than hand-tweaked blobs:
the dark and light variants must share identical geometry, so the geometry
is written once, here, and rendered twice.

Animation is SMIL. GitHub strips JS and CSS from READMEs, so an animated
SVG served through raw.githubusercontent is the only real motion available
(a GIF being the other, heavier, option).

    python assets/generate.py
"""

import math
import pathlib

OUT = pathlib.Path(__file__).parent

# --- palette -----------------------------------------------------------
# Deliberately not the black/blue/purple/pink gradient every other AI
# profile uses: ink + amber signal + teal, which reads instrument panel.
DARK = dict(
    bg0="#080C14", bg1="#05080E", edge="#22304A",
    node="#94A3B8", node_core="#E2E8F0",
    amber="#FFB627", teal="#2DD4BF",
    name="#F1F5F9", role="#94A3B8", meta="#5A6B85", frame="#141C2B",
    track="#1A2438", halo="0.16",
)
LIGHT = dict(
    # Tinted rather than pure white: on GitHub's white README background a
    # #FFFFFF card has no edge at all and the whole hero reads as washed out.
    bg0="#F7F9FC", bg1="#EAEFF6", edge="#A9BACE",
    node="#475569", node_core="#0F172A",
    amber="#B45309", teal="#0D7D72",
    name="#0B1220", role="#475569", meta="#64748B", frame="#CBD5E1",
    track="#DDE4EE", halo="0.07",
)

# --- graph geometry ----------------------------------------------------
# A small message-passing graph. Positions are hand-placed rather than
# random so the silhouette is stable and never collides with the type.
NODES = [
    (78, 96), (150, 52), (150, 148), (222, 96),
    (222, 196), (296, 56), (296, 148), (368, 104),
    (110, 210), (368, 196), (44, 150), (296, 240),
]
EDGES = [
    (0, 1), (0, 2), (1, 3), (2, 3), (2, 4), (3, 5), (3, 6),
    (5, 7), (6, 7), (4, 6), (8, 2), (8, 4), (10, 0), (10, 8),
    (7, 9), (6, 9), (4, 11), (11, 9),
]
# Edges that carry a travelling pulse: (edge index, delay seconds, colour key)
PULSES = [(2, 0.0, "amber"), (6, 0.9, "teal"), (13, 1.7, "amber"),
          (14, 2.4, "teal"), (10, 3.1, "amber"), (17, 3.8, "teal")]

FAM = "'Segoe UI',Inter,system-ui,-apple-system,Helvetica,Arial,sans-serif"
MONO = "'SFMono-Regular',ui-monospace,'Cascadia Mono',Consolas,monospace"


TAGLINE = ("I build AI systems,", "then measure whether they work.")


def hero(p, small=False):
    # On a phone the wide header shrinks to a third, so it gets its own layout.
    W, H = (800, 560) if small else (1200, 400)
    o = []
    a = o.append
    a('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
      'viewBox="0 0 %d %d" role="img" '
      'aria-label="Siddharth Gaur, AI/ML Engineer. I build AI systems, then measure '
      'whether they work. Mumbai or remote, open to AI/ML roles.">'
      % (W, H, W, H))

    a('<defs>')
    a('<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
      '<stop offset="0%%" stop-color="%s"/>'
      '<stop offset="100%%" stop-color="%s"/></linearGradient>' % (p["bg0"], p["bg1"]))
    a('<radialGradient id="halo" cx="50%%" cy="50%%" r="50%%">'
      '<stop offset="0%%" stop-color="%s" stop-opacity="%s"/>'
      '<stop offset="100%%" stop-color="%s" stop-opacity="0"/></radialGradient>'
      % (p["amber"], p["halo"], p["amber"]))
    for i, (ei, _, _) in enumerate(PULSES):
        s, e = EDGES[ei]
        x1, y1 = NODES[s]
        x2, y2 = NODES[e]
        a('<path id="p%d" d="M%s,%s L%s,%s" fill="none"/>' % (i, x1, y1, x2, y2))
    a('</defs>')

    a('<rect width="%d" height="%d" fill="url(#bg)" rx="10"/>' % (W, H))
    a('<rect x="0.5" y="0.5" width="%d" height="%d" fill="none" stroke="%s" '
      'stroke-width="1" rx="10"/>' % (W - 1, H - 1, p["frame"]))

    a('<g transform="%s">' % ("translate(400,-6) scale(1.02)" if small else "translate(752,46) scale(1.06)"))
    a('<circle cx="222" cy="130" r="185" fill="url(#halo)"/>')

    # edges draw themselves in
    for ei, (s, e) in enumerate(EDGES):
        x1, y1 = NODES[s]
        x2, y2 = NODES[e]
        ln = math.hypot(x2 - x1, y2 - y1)
        a('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1.1" '
          'stroke-linecap="round" stroke-dasharray="%.1f" stroke-dashoffset="%.1f">'
          '<animate attributeName="stroke-dashoffset" from="%.1f" to="0" dur="1.1s" '
          'begin="%.2fs" fill="freeze"/></line>'
          % (x1, y1, x2, y2, p["edge"], ln, ln, ln, 0.05 * ei))

    # nodes: a slow breathing halo, then the core fades up
    for ni, (x, y) in enumerate(NODES):
        d = (ni % 6) * 0.62
        a('<circle cx="%s" cy="%s" r="7" fill="%s" opacity="0.12">'
          '<animate attributeName="r" values="7;11;7" dur="3.8s" begin="%.2fs" '
          'repeatCount="indefinite"/>'
          '<animate attributeName="opacity" values="0.12;0.03;0.12" dur="3.8s" '
          'begin="%.2fs" repeatCount="indefinite"/></circle>' % (x, y, p["node"], d, d))
        a('<circle cx="%s" cy="%s" r="3.4" fill="%s" opacity="0">'
          '<animate attributeName="opacity" values="0;0.95" dur="0.5s" begin="%.2fs" '
          'fill="freeze"/></circle>' % (x, y, p["node_core"], 0.05 * ni))

    # message passing: a pulse rides each chosen edge, forever
    for i, (ei, delay, colour) in enumerate(PULSES):
        c = p[colour]
        begin = 1.0 + delay
        a('<circle r="7" fill="%s" opacity="0">'
          '<set attributeName="opacity" to="0.18" begin="%.2fs"/>'
          '<animateMotion dur="1.9s" begin="%.2fs" repeatCount="indefinite">'
          '<mpath href="#p%d"/></animateMotion></circle>' % (c, begin, begin, i))
        a('<circle r="3.6" fill="%s" opacity="0">'
          '<animateMotion dur="1.9s" begin="%.2fs" repeatCount="indefinite">'
          '<mpath href="#p%d"/></animateMotion>'
          '<animate attributeName="opacity" values="0;1;1;0" dur="1.9s" begin="%.2fs" '
          'repeatCount="indefinite"/></circle>' % (c, begin, i, begin))
    a('</g>')

    # --- type ------------------------------------------------------------
    x, name_y, name_size = (48, 318, 76) if small else (64, 142, 78)
    a('<g font-family="%s">' % FAM)
    a('<text x="%d" y="%d" fill="%s" font-size="%d" font-weight="700" letter-spacing="-1">'
      'Siddharth Gaur</text>' % (x - 3, name_y, p["name"], name_size))
    a('<rect x="%d" y="%d" width="118" height="5" rx="2.5" fill="%s">'
      '<animate attributeName="width" from="0" to="118" dur="0.8s" begin="0.4s" fill="freeze"/></rect>'
      % (x, name_y + 26, p["amber"]))
    for i, line in enumerate(TAGLINE):
        a('<text x="%d" y="%d" fill="%s" font-size="36" font-weight="500">%s</text>'
          % (x, name_y + 86 + 46 * i, p["name"], line))
    a('<text x="%d" y="%d" fill="%s" font-size="%d">AI / ML Engineer  ·  Mumbai or remote</text>'
      % (x, name_y + 190, p["role"], 30 if small else 26))
    a('</g>')

    a('</svg>')
    return "\n".join(o)


# --- divider -----------------------------------------------------------
DW, DH = 1200, 12


def rule(p):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
        'viewBox="0 0 %d %d" role="presentation">'
        '<line x1="0" y1="6" x2="%d" y2="6" stroke="%s" stroke-width="1"/>'
        '<circle cy="6" r="3" fill="%s">'
        '<animate attributeName="cx" values="0;%d" dur="6s" repeatCount="indefinite"/>'
        '<animate attributeName="opacity" values="0;1;1;0" dur="6s" '
        'repeatCount="indefinite"/></circle>'
        '</svg>' % (DW, DH, DW, DH, DW, p["track"], p["amber"], DW))


for name, fn in (("hero", hero), ("hero-phone", lambda p: hero(p, small=True)), ("rule", rule)):
    for suffix, palette in (("dark", DARK), ("light", LIGHT)):
        path = OUT / ("%s-%s.svg" % (name, suffix))
        path.write_text(fn(palette), encoding="utf-8")
        print("wrote", path.name, path.stat().st_size, "bytes")


# --- project cards -----------------------------------------------------
# One result per card, at a size that is still readable on a phone. Bars are
# drawn at their final length and only grow in, so a viewer without animation
# sees the same picture.
CW, CH = 840, 440
SCALE_W = 310  # the longest bar


def grow(length, begin):
    return ('<animate attributeName="width" from="0" to="%.1f" dur="0.9s" begin="%.2fs" '
            'fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.2 0.7 0.2 1"/>' % (length, begin))


def card(p, title, tagline, alt, body, foot):
    text = "font-family=\"%s\"" % FAM
    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
        'role="img" aria-label="%s">' % (CW, CH, CW, CH, alt),
        '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%%" stop-color="%s"/>'
        '<stop offset="100%%" stop-color="%s"/></linearGradient></defs>' % (p["bg0"], p["bg1"]),
        '<rect x="1" y="1" width="%d" height="%d" rx="18" fill="url(#bg)" stroke="%s" stroke-width="2"/>'
        % (CW - 2, CH - 2, p["edge"]),
        '<rect x="44" y="44" width="6" height="70" rx="3" fill="%s"/>' % p["amber"],
        '<text x="68" y="76" %s font-size="38" font-weight="700" fill="%s">%s</text>' % (text, p["name"], title),
        '<text x="68" y="112" %s font-size="25" fill="%s">%s</text>' % (text, p["role"], tagline),
        *body,
        '<text x="44" y="404" %s font-size="24" fill="%s">%s</text>' % (text, p["role"], foot),
        '</svg>'])


def bars(p, rows, top=156, step=52, label_w=210):
    """rows: (label, share of the full bar, value text, colour key)"""
    out = []
    for i, (label, share, value, colour) in enumerate(rows):
        y = top + i * step
        length = max(share * SCALE_W, 4)
        out += [
            '<text x="44" y="%d" font-family="%s" font-size="25" fill="%s">%s</text>' % (y + 25, FAM, p["name"], label),
            '<rect x="%d" y="%d" width="%d" height="32" rx="6" fill="%s"/>' % (44 + label_w, y, SCALE_W, p["track"]),
            '<rect x="%d" y="%d" width="%.1f" height="32" rx="6" fill="%s">%s</rect>'
            % (44 + label_w, y, length, p[colour], grow(length, 0.3 + 0.15 * i)),
            '<text x="%d" y="%d" font-family="%s" font-size="25" font-weight="600" fill="%s">%s</text>'
            % (44 + label_w + SCALE_W + 18, y + 25, FAM, p["name"], value),
        ]
    return out


def openeval(p):
    steps = [("trace", "every LLM call"), ("score", "24 evaluators"), ("gate", "fail the build")]
    body = []
    for i, (name, detail) in enumerate(steps):
        x = 44 + i * 260
        colour = p["amber"] if name == "gate" else p["teal"]
        body += [
            '<rect x="%d" y="172" width="232" height="150" rx="14" fill="%s"/>' % (x, p["track"]),
            '<text x="%d" y="240" text-anchor="middle" font-family="%s" font-size="36" font-weight="700" fill="%s">%s</text>'
            % (x + 116, MONO, colour, name),
            '<text x="%d" y="284" text-anchor="middle" font-family="%s" font-size="25" fill="%s">%s</text>'
            % (x + 116, FAM, p["name"], detail),
        ]
        if i:
            body.append('<path d="M%d 239 l10 8 l-10 8" fill="none" stroke="%s" stroke-width="3.5" stroke-linecap="round"/>'
                        % (x - 19, p["role"]))
    return card(p, "OpenEval", "Self-hosted evaluation for LLM apps",
                "OpenEval: trace every LLM call, score it with 24 evaluators, and fail the build on a regression",
                body, "One docker compose up, or Kubernetes. Live demo.")


def ml_platform(p):
    # docs/RELEASES.md in ml-platform, the recorded CI run
    slowest = 218
    rows = [("healthy", 218 / slowest, "promoted in 218 s", "teal"), ("wrong scores", 80 / slowest, "back in 80 s", "amber"),
            ("all errors", 104 / slowest, "back in 104 s", "amber"), ("too slow", 104 / slowest, "back in 104 s", "amber")]
    return card(p, "ml-platform", "Bad model releases undo themselves",
                "ml-platform: a healthy release is promoted; three broken ones are rolled back in 80 to 104 seconds",
                bars(p, rows), "Healthy release: 0 of 6,750 requests failed.")


def incident(p):
    # the table at the top of the k8s-incident-bench README
    rows = [("rules script", 128 / 129, "128 of 129", "teal"), ("ministral-3 3B", 8 / 18, "8 of 18", "amber"),
            ("qwen2.5 3B", 5 / 23, "5 of 23", "amber"), ("granite4 tiny", 3 / 27, "3 of 27", "amber"),
            ("llama3.2 3B", 0, "0 of 14", "amber")]
    return card(p, "k8s-incident-bench", "Can a small LLM do on-call? Not yet.",
                "k8s-incident-bench: root causes found. Rules script 128 of 129, ministral-3 3B 8 of 18, "
                "qwen2.5 3B 5 of 23, granite4 tiny 3 of 27, llama3.2 3B 0 of 14",
                bars(p, rows, top=146, step=44), "Root causes found. 4 of the 8 models tested.")


def indic(p):
    length = 752 * 0.486
    body = [
        '<text x="44" y="246" font-family="%s" font-size="92" font-weight="700" fill="%s">48.6%%</text>' % (FAM, p["amber"]),
        '<text x="372" y="204" font-family="%s" font-size="26" fill="%s">of orders name another amount</text>' % (FAM, p["name"]),
        '<text x="372" y="240" font-family="%s" font-size="26" fill="%s">before the one that counts</text>' % (FAM, p["name"]),
        '<rect x="44" y="290" width="752" height="32" rx="6" fill="%s"/>' % p["track"],
        '<rect x="44" y="290" width="%.1f" height="32" rx="6" fill="%s">%s</rect>' % (length, p["amber"], grow(length, 0.3)),
    ]
    return card(p, "indic-reg-bench", "Can a model read Indian regulation?",
                "indic-reg-bench: in 48.6% of comparable orders the first amount differs from the one in the "
                "regex-located operative paragraph",
                body, "567 of 1,166 comparable SEBI orders.")


def elliptic(p):
    # mean illicit-F1 over 4 seeds, from the elliptic-gatv2-aml README
    rows = [("Random Forest", 0.813, "0.81", "teal"), ("MLP", 0.448, "0.45", "amber"),
            ("GCN", 0.234, "0.23", "amber"), ("my GATv2", 0.213, "0.21", "amber")]
    return card(p, "elliptic-gatv2-aml", "My graph model lost to a Random Forest",
                "elliptic-gatv2-aml: illicit-F1. Random Forest 0.81, MLP 0.45, GCN 0.23, my GATv2 0.21",
                bars(p, rows), "Finding illicit Bitcoin payments, F1, 4 seeds.")


def injection(p):
    # the before/after table in the query-injection-bench README; bars are out of 100%
    rows = [("no guard", 1.0, "100%", "amber"), ("my guard", 0.221, "22%", "amber"),
            ("after the fix", 0.130, "13%", "teal")]
    return card(p, "query-injection-bench", "I broke my own guard, then fixed it",
                "query-injection-bench: attacks that got through. No guard 100%, my guard 22%, after the fix 13%",
                bars(p, rows, top=164, step=62), "Attacks that got through my Cypher guard.")


# --- link buttons ------------------------------------------------------
def button(p, label, width):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="40" viewBox="0 0 %d 40" role="img" '
            'aria-label="%s"><rect x="1" y="1" width="%d" height="38" rx="19" fill="%s" stroke="%s" '
            'stroke-width="1.5"/><circle cx="22" cy="20" r="4" fill="%s"/><text x="36" y="25.5" font-family="%s" '
            'font-size="16" font-weight="600" fill="%s">%s</text></svg>'
            % (width, width, label, width - 2, p["bg0"], p["edge"], p["amber"], FAM, p["name"], label))


for label, width in (("Portfolio", 124), ("LinkedIn", 120), ("Email", 98)):
    for suffix, palette in (("dark", DARK), ("light", LIGHT)):
        path = OUT / ("button-%s-%s.svg" % (label.lower(), suffix))
        path.write_text(button(palette, label, width), encoding="utf-8")

for name, fn in (("elliptic-gatv2-aml", elliptic), ("query-injection-bench", injection), ("openeval", openeval), ("ml-platform", ml_platform), ("k8s-incident-bench", incident),
                 ("indic-reg-bench", indic)):
    for suffix, palette in (("dark", DARK), ("light", LIGHT)):
        path = OUT / ("card-%s-%s.svg" % (name, suffix))
        path.write_text(fn(palette), encoding="utf-8")
        print("wrote", path.name, path.stat().st_size, "bytes")

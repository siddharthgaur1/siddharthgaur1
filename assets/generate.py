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

from wordmarks import FIRST, NAME, SECOND

OUT = pathlib.Path(__file__).parent

# --- palette -----------------------------------------------------------
# The portfolio's tokens (src/styles/tokens.css): near-black, teal, and one amber
# spark. Teal marks the result to look at; the rest of a chart stays quiet.
DARK = dict(
    bg="#07090C", edge="#1E2A2B", name="#EEF2F0", role="#94A3A0",
    amber="#FBBF24", teal="#5EEAD4", deep="#0F766E", quiet="#4F6361", track="#141C1F",
)
LIGHT = dict(
    # Tinted rather than pure white: on GitHub's white README background a
    # #FFFFFF card has no edge at all and the whole hero reads as washed out.
    bg="#F3F7F6", edge="#C9D6D3", name="#0B1413", role="#4A5B58",
    amber="#B45309", teal="#0D7D72", deep="#5AA79E", quiet="#93A8A4", track="#DFE8E6",
)

FAM = "'Segoe UI',Inter,system-ui,-apple-system,Helvetica,Arial,sans-serif"
MONO = "'SFMono-Regular',ui-monospace,'Cascadia Mono',Consolas,monospace"


# --- header ------------------------------------------------------------
def outlined(word, x, y, size, colour):
    path, _ = word
    return '<path transform="translate(%s %s) scale(%.4f)" fill="%s" d="%s"/>' % (x, y, size / 1000, colour, path)


def lattice(p, cx, cy, scale):
    """The portfolio's hero form: layered sheets of points in perspective, with a signal passing through the layers."""
    layers, rows, cols = 5, 9, 9
    dots = [[] for _ in range(layers)]
    for k in range(layers):
        for i in range(rows):
            for j in range(cols):
                x, y, z = (k - 2) * 1.15, (i - 4) * 0.34, (j - 4) * 0.34
                y += 0.09 * math.sin(j * 0.9 + k) + 0.06 * math.cos(i * 1.1 + k * 0.7)
                a, b = 0.72, 0.32  # turn, then tilt
                x, z = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)
                y, z = y * math.cos(b) - z * math.sin(b), y * math.sin(b) + z * math.cos(b)
                f = 7 / (7 - z)
                near = min(1, max(0, (z + 2.6) / 5.2))
                dots[k].append((cx + x * f * scale, cy + y * f * scale, 0.9 + 2.1 * near, 0.25 + 0.75 * near))
    out = []
    for k, layer in enumerate(dots):
        # each sheet brightens in turn; without animation all of them sit at the base level
        out.append('<g fill="%s" opacity="0.62"><animate attributeName="opacity" values="0.62;1;0.62;0.62" '
                   'keyTimes="0;0.12;0.36;1" dur="5s" begin="%.1fs" repeatCount="indefinite"/>' % (p["teal"], k * 0.5))
        out += ['<circle cx="%.1f" cy="%.1f" r="%.1f" opacity="%.2f"/>' % d for d in layer]
        out.append("</g>")
    return out


def hero(p, small=False):
    # On a phone the wide header shrinks to a third, so it gets its own layout.
    W, H = (800, 620) if small else (1200, 400)
    if small:
        x, model, name, line, role = 44, (400, 172, 56), (398, 94), (472, 43), (584, 28)
    else:
        x, model, name, line, role = 56, (955, 200, 66), (150, 84), (226, 35), (340, 24)
    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img" '
        'aria-label="Siddharth Gaur, AI/ML Engineer. I build AI systems, then measure whether they work. '
        'Mumbai or remote, open to AI/ML roles.">' % (W, H, W, H),
        '<rect x="0.5" y="0.5" width="%d" height="%d" rx="14" fill="%s" stroke="%s"/>' % (W - 1, H - 1, p["bg"], p["edge"]),
        *lattice(p, *model),
        outlined(NAME, x - 5, name[0], name[1], p["name"]),
        outlined(FIRST, x - 2, line[0], line[1], p["name"]),
        outlined(SECOND, x - 2, line[0] + line[1] * 1.28, line[1], p["teal"]),
        '<text x="%d" y="%d" font-family="%s" font-size="%d" fill="%s">AI / ML engineer, Mumbai or remote</text>'
        % (x, role[0], FAM, role[1], p["role"]),
        "</svg>"])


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
SCALE_W = 290  # the longest bar


def grow(length, begin):
    return ('<animate attributeName="width" from="0" to="%.1f" dur="0.9s" begin="%.2fs" '
            'fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.2 0.7 0.2 1"/>' % (length, begin))


def card(p, title, tagline, alt, body, foot):
    text = "font-family=\"%s\"" % FAM
    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
        'role="img" aria-label="%s">' % (CW, CH, CW, CH, alt),
        '<rect x="1" y="1" width="%d" height="%d" rx="18" fill="%s" stroke="%s" stroke-width="2"/>'
        % (CW - 2, CH - 2, p["bg"], p["edge"]),
        '<text x="44" y="76" %s font-size="40" font-weight="600" fill="%s">%s</text>' % (text, p["name"], title),
        '<text x="44" y="114" %s font-size="25" fill="%s">%s</text>' % (text, p["role"], tagline),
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
    rows = [("healthy", 218 / slowest, "promoted in 218 s", "teal"), ("wrong scores", 80 / slowest, "back in 80 s", "quiet"),
            ("all errors", 104 / slowest, "back in 104 s", "quiet"), ("too slow", 104 / slowest, "back in 104 s", "quiet")]
    return card(p, "ml-platform", "Bad model releases undo themselves",
                "ml-platform: a healthy release is promoted; three broken ones are rolled back in 80 to 104 seconds",
                bars(p, rows), "Healthy release: 0 of 6,750 requests failed.")


def incident(p):
    # the table at the top of the k8s-incident-bench README
    rows = [("rules script", 128 / 129, "128 of 129", "teal"), ("ministral-3 3B", 8 / 18, "8 of 18", "quiet"),
            ("qwen2.5 3B", 5 / 23, "5 of 23", "quiet"), ("granite4 tiny", 3 / 27, "3 of 27", "quiet"),
            ("llama3.2 3B", 0, "0 of 14", "quiet")]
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


def crash(p):
    # the main table of the crash-resume-bench README: runs of 20 that charged twice, no idempotency key
    rows = [("After the call", 1.0, "8 of 8 setups", "amber"), ("Next step", 5 / 8, "5 of 8", "quiet"),
            ("Before the call", 3 / 8, "3 of 8", "quiet"), ("With a business key", 0, "0 of 8", "teal")]
    return card(p, "crash-resume-bench", "Kill an agent, resume it: does it pay twice?",
                "crash-resume-bench: setups that repeated a side effect, by crash point. After the call 8 of 8, next step "
                "5 of 8, before the call 3 of 8, with a business idempotency key 0 of 8",
                bars(p, rows, label_w=250), "Agent setups that repeated a side effect. 20 runs each.")


def elliptic(p):
    # mean illicit-F1 over 4 seeds, from the elliptic-gatv2-aml README
    rows = [("Random Forest", 0.813, "0.81", "teal"), ("MLP", 0.448, "0.45", "quiet"),
            ("GCN", 0.234, "0.23", "quiet"), ("my GATv2", 0.213, "0.21", "quiet")]
    return card(p, "elliptic-gatv2-aml", "My graph model lost to a Random Forest",
                "elliptic-gatv2-aml: illicit-F1. Random Forest 0.81, MLP 0.45, GCN 0.23, my GATv2 0.21",
                bars(p, rows), "Finding illicit Bitcoin payments, F1, 4 seeds.")


def injection(p):
    # the before/after table in the query-injection-bench README; bars are out of 100%
    rows = [("no guard", 1.0, "100%", "quiet"), ("my guard", 0.221, "22%", "quiet"),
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
            % (width, width, label, width - 2, p["bg"], p["edge"], p["teal"], FAM, p["name"], label))


for label, width in (("Portfolio", 124), ("LinkedIn", 120), ("Email", 98)):
    for suffix, palette in (("dark", DARK), ("light", LIGHT)):
        path = OUT / ("button-%s-%s.svg" % (label.lower(), suffix))
        path.write_text(button(palette, label, width), encoding="utf-8")

for name, fn in (("elliptic-gatv2-aml", elliptic), ("query-injection-bench", injection), ("openeval", openeval), ("ml-platform", ml_platform), ("k8s-incident-bench", incident), ("crash-resume-bench", crash),
                 ("indic-reg-bench", indic)):
    for suffix, palette in (("dark", DARK), ("light", LIGHT)):
        path = OUT / ("card-%s-%s.svg" % (name, suffix))
        path.write_text(fn(palette), encoding="utf-8")
        print("wrote", path.name, path.stat().st_size, "bytes")

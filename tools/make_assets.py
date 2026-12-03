#!/usr/bin/env python3
"""Generate the README images in assets/: logo, hero and demo, each in a
light and a dark variant (the README picks one with <picture>).

Monochrome by design. GitHub serves SVGs through <img>, so there are no
web fonts or external files; everything uses the system font stack.

Run:  python3 tools/make_assets.py
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "-apple-system,BlinkMacSystemFont,'SF Pro Display','Helvetica Neue',Inter,Arial,sans-serif"
MONO = "ui-monospace,'SF Mono',SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

THEMES = {
    "light": dict(fg="#1D1D1F", fg2="#6E6E73", fg3="#AEAEB2", line="#D2D2D7",
                  card="#F5F5F7", tile="#1D1D1F", glyph="#FFFFFF"),
    "dark":  dict(fg="#F5F5F7", fg2="#A1A1A6", fg3="#636366", line="#38383A",
                  card="#1C1C1E", tile="#F5F5F7", glyph="#1D1D1F"),
}

# Pilcrow (paragraph mark) in a 512 box.
GLYPH = "M328 136 H246 A62 62 0 0 0 246 260 V376 H272 V160 H302 V376 H328 Z"


def logo(t) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512" role="img" aria-label="Prose Polish">
  <title>Prose Polish</title>
  <rect width="512" height="512" rx="114" fill="{t['tile']}"/>
  <path fill="{t['glyph']}" d="{GLYPH}"/>
</svg>
"""


def hero(t) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="420" viewBox="0 0 1200 420" role="img" aria-label="Prose Polish. Remove the AI. Keep every claim.">
  <title>Prose Polish</title>
  <style>
    .in {{ opacity: 0; animation: in 1.1s cubic-bezier(.2,.7,.2,1) forwards; }}
    @keyframes in {{ from {{ opacity: 0; transform: translateY(10px); }} to {{ opacity: 1; transform: none; }} }}
    @media (prefers-reduced-motion: reduce) {{ .in {{ animation: none; opacity: 1; }} }}
  </style>
  <g transform="translate(552 40) scale(0.1875)"><g class="in">
    <rect width="512" height="512" rx="114" fill="{t['tile']}"/>
    <path fill="{t['glyph']}" d="{GLYPH}"/>
  </g></g>
  <text x="600" y="224" text-anchor="middle" class="in" style="animation-delay:.12s"
        font-family="{SANS}" font-size="84" font-weight="600" letter-spacing="-2.5" fill="{t['fg']}">Prose Polish</text>
  <text x="600" y="282" text-anchor="middle" class="in" style="animation-delay:.24s"
        font-family="{SANS}" font-size="30" font-weight="400" letter-spacing="-0.4" fill="{t['fg2']}">Remove the AI. Keep every claim.</text>
  <text x="600" y="356" text-anchor="middle" class="in" style="animation-delay:.36s"
        font-family="{SANS}" font-size="17" font-weight="500" letter-spacing="0.2" fill="{t['fg3']}">Claude  ·  Cursor  ·  Codex  ·  Gemini CLI  ·  GitHub Copilot  ·  Windsurf</text>
</svg>
"""


def demo(t) -> str:
    D = 14  # loop length, seconds

    def kf(name, *stops, prop="opacity"):
        return f"@keyframes {name} {{ " + " ".join(f"{p}% {{ {prop}: {v}; }}" for p, v in stops) + " }"

    before = [
        [("This ", ""), ("groundbreaking", "x"), (" study serves as a ", ""), ("compelling testament", "x"), (" to the", "")],
        [("transformative potential", "x"), (" of adaptive scheduling. The results ", ""), ("suggest", "k")],
        [("adaptive scheduling ", ""), ("may be associated with", "k"), (" reduced latency ", ""), ("in our sample", "k")],
        [("of ", ""), ("42", "k"), (" deployments, a ", ""), ("17.3%", "k"), (" improvement ", ""), ("(Okonkwo et al., 2019)", "k"), (".", "")],
    ]
    after = [
        [("The results ", ""), ("suggest", "k"), (" adaptive scheduling ", ""), ("may be associated with", "k"), (" reduced", "")],
        [("latency ", ""), ("in our sample", "k"), (" of ", ""), ("42", "k"), (" deployments: a ", ""), ("17.3%", "k"), (" improvement", "")],
        [("(Okonkwo et al., 2019)", "k"), (".", "")],
    ]

    def para(rows, y0):
        out = []
        for i, row in enumerate(rows):
            s = "".join(f'<tspan class="{k}">{escape(x)}</tspan>' if k else escape(x) for x, k in row)
            out.append(f'<text x="72" y="{y0 + i * 38}" class="p" xml:space="preserve">{s}</text>')
        return "\n  ".join(out)

    checks = ["numbers", "citations", "hedges", "claim rungs", "glyphs"]
    rows, css = [], []
    for i, c in enumerate(checks):
        y = 596 + i * 34
        rows.append(f'<g class="c{i}"><text x="72" y="{y}" class="m" fill="{t["fg2"]}">{c}</text>'
                    f'<text x="300" y="{y}" class="m" fill="{t["fg"]}" font-weight="600">ok</text></g>')
        s = 62 + i * 3
        css.append(f".c{i} {{ animation: c{i} {D}s infinite; }} " + kf(f"c{i}", (0, 0), (s, 0), (s + 2, 1), (94, 1), (100, 0)))

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="820" viewBox="0 0 1000 820" role="img" aria-label="Demo: AI patterns are removed; the checker confirms every number, citation and hedge is unchanged.">
  <title>Prose Polish demo</title>
  <style>
    .p {{ font: 400 22px {SANS}; letter-spacing: -0.2px; fill: {t['fg']}; }}
    .m {{ font: 400 18px {MONO}; }}
    .lab {{ font: 600 13px {SANS}; letter-spacing: 1.6px; fill: {t['fg2']}; }}
    .k {{ font-weight: 600; }}
    .x {{ animation: x {D}s infinite; }}
    {kf("x", (0, 1), (20, 1), (28, 0.28), (94, 0.28), (100, 1))}
    .after {{ animation: after {D}s infinite; }}
    {kf("after", (0, 0), (34, 0), (42, 1), (94, 1), (100, 0))}
    .ver {{ animation: ver {D}s infinite; }}
    {kf("ver", (0, 0), (77, 0), (81, 1), (94, 1), (100, 0))}
    {chr(10).join("    " + c for c in css)}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} .x {{ opacity: .28; }} }}
  </style>
  <rect width="1000" height="820" rx="24" fill="{t['card']}"/>

  <text x="72" y="84" class="lab">ORIGINAL</text>
  <text x="928" y="84" text-anchor="end" class="lab" style="letter-spacing:.3px;font-weight:400" xml:space="preserve"><tspan font-weight="700" fill="{t['fg']}">Bold</tspan> kept claim      <tspan fill="{t['fg3']}">Faded</tspan> removed pattern</text>
  {para(before, 132)}

  <line x1="72" y1="300" x2="928" y2="300" stroke="{t['line']}"/>

  <g class="after">
    <text x="72" y="352" class="lab">REVISED</text>
    {para(after, 400)}
  </g>

  <line x1="72" y1="520" x2="928" y2="520" stroke="{t['line']}"/>
  <text x="72" y="560" class="m" fill="{t['fg3']}" style="font-size:15px">$ check_invariants.py original.md revised.md</text>
  {"".join(rows)}
  <g class="ver">
    <text x="928" y="660" text-anchor="end" font-family="{SANS}" font-size="64" font-weight="600" letter-spacing="-2" fill="{t['fg']}">Clean.</text>
    <text x="928" y="700" text-anchor="end" font-family="{SANS}" font-size="18" fill="{t['fg2']}">Every number, citation and hedge kept.</text>
  </g>
  <text x="72" y="776" font-family="{SANS}" font-size="14" fill="{t['fg3']}">Actual checker output for this text.</text>
</svg>
"""


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, t in THEMES.items():
        (OUT / f"logo-{name}.svg").write_text(logo(t))
        (OUT / f"hero-{name}.svg").write_text(hero(t))
        (OUT / f"demo-{name}.svg").write_text(demo(t))
    (OUT / "logo.svg").write_text(logo(THEMES["light"]))
    print("wrote", ", ".join(p.name for p in sorted(OUT.glob("*.svg"))))

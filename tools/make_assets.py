#!/usr/bin/env python3
"""Generate the animated README SVGs in assets/ (banner, demo, divider).

SVGs embedded with <img> on GitHub can animate with CSS but cannot load
fonts or external files, so everything is inline and uses system font stacks.
Run:  python3 tools/make_assets.py
"""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

# The logo artwork (same as assets/logo.svg), drawn in a 512 box.
LOGO_DEFS = """
    <linearGradient id="lbg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#4338CA"/><stop offset="0.55" stop-color="#7C3AED"/><stop offset="1" stop-color="#F43F5E"/>
    </linearGradient>
    <mask id="lslit"><rect width="512" height="512" fill="#fff"/>
      <path d="M256 268 L256 430" stroke="#000" stroke-width="9" stroke-linecap="round"/>
      <circle cx="256" cy="258" r="17" fill="#000"/></mask>"""
LOGO_BODY = """
    <rect width="512" height="512" rx="116" fill="url(#lbg)"/>
    <g mask="url(#lslit)" fill="#fff">
      <rect x="198" y="92" width="116" height="52" rx="14"/>
      <path d="M256 436 L174 268 C165 250 166 230 175 214 L204 156 L308 156 L337 214 C346 230 347 250 338 268 Z"/>
    </g>
    <g fill="#fff">
      <path class="tw1" d="M128 112 Q128 140 100 140 Q128 140 128 168 Q128 140 156 140 Q128 140 128 112 Z"/>
      <path class="tw2" d="M396 92 Q396 108 380 108 Q396 108 396 124 Q396 108 412 108 Q396 108 396 92 Z"/>
      <path class="tw3" d="M108 300 Q108 312 96 312 Q108 312 108 324 Q108 312 120 312 Q108 312 108 300 Z"/>
    </g>
    <g class="badge">
      <circle cx="372" cy="382" r="64" fill="#10B981" stroke="#fff" stroke-width="12"/>
      <path class="tick" d="M343 383 L364 404 L403 361" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>
    </g>"""


def banner() -> str:
    agents = ["Claude", "Cursor", "Codex", "Gemini CLI", "Copilot", "Windsurf"]
    chips, x = [], 380
    for i, a in enumerate(agents):
        w = 22 + len(a) * 9.6
        chips.append(
            f'<g class="chip" style="animation-delay:{1.6 + i * 0.12:.2f}s">'
            f'<rect x="{x}" y="262" width="{w:.0f}" height="34" rx="17" fill="#ffffff" fill-opacity="0.08" stroke="#ffffff" stroke-opacity="0.22"/>'
            f'<text x="{x + w / 2:.0f}" y="284" text-anchor="middle" class="chipt">{a}</text></g>')
        x += w + 10
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="380" viewBox="0 0 1200 380" role="img" aria-label="Prose Polish: remove the AI, keep the claims">
  <title>Prose Polish</title>
  <defs>{LOGO_DEFS}
    <linearGradient id="sky" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0B1023"/><stop offset="1" stop-color="#1A1240"/>
    </linearGradient>
    <linearGradient id="title" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#A5B4FC"/><stop offset="0.35" stop-color="#C4B5FD"/>
      <stop offset="0.65" stop-color="#F9A8D4"/><stop offset="1" stop-color="#FDBA74"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="-0.5 0;0.5 0;-0.5 0" dur="8s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <filter id="blur"><feGaussianBlur stdDeviation="60"/></filter>
    <clipPath id="frame"><rect width="1200" height="380" rx="28"/></clipPath>
    <clipPath id="logoclip"><rect width="512" height="512" rx="116"/></clipPath>
  </defs>
  <style>
    .blob {{ animation: drift 14s ease-in-out infinite alternate; transform-box: fill-box; transform-origin: center; }}
    .b2 {{ animation-duration: 18s; animation-direction: alternate-reverse; }}
    .b3 {{ animation-duration: 11s; }}
    @keyframes drift {{ 0% {{ transform: translate(0,0) scale(1); }} 100% {{ transform: translate(80px,-40px) scale(1.25); }} }}
    .logo {{ animation: float 6s ease-in-out infinite; }}
    @keyframes float {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-8px); }} }}
    .tw1,.tw2,.tw3 {{ animation: twinkle 2.6s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
    .tw2 {{ animation-delay: .9s; }} .tw3 {{ animation-delay: 1.7s; }}
    @keyframes twinkle {{ 0%,100% {{ opacity: 1; transform: scale(1); }} 50% {{ opacity: .25; transform: scale(.55); }} }}
    .tick {{ stroke-dasharray: 90; stroke-dashoffset: 90; animation: draw 1s .5s cubic-bezier(.6,0,.2,1) forwards; }}
    @keyframes draw {{ to {{ stroke-dashoffset: 0; }} }}
    .sweep {{ animation: sweep 5s ease-in-out 1s infinite; }}
    @keyframes sweep {{ 0% {{ transform: translateX(-700px); }} 40%,100% {{ transform: translateX(1300px); }} }}
    .title {{ font: 800 76px {SANS}; letter-spacing: -2px; }}
    .tag {{ font: 500 27px {SANS}; fill: #E0E7FF; }}
    .tag tspan.k {{ fill: #6EE7B7; font-weight: 700; }}
    .sub {{ font: 400 17px {MONO}; fill: #94A3B8; }}
    .rise {{ opacity: 0; animation: rise .8s cubic-bezier(.2,.7,.2,1) forwards; }}
    @keyframes rise {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
    .chip {{ opacity: 0; animation: rise .6s ease-out forwards; }}
    .chipt {{ font: 600 15px {SANS}; fill: #E2E8F0; }}
    .caret {{ animation: blink 1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; opacity: 1 !important; stroke-dashoffset: 0 !important; }} }}
  </style>
  <g clip-path="url(#frame)">
    <rect width="1200" height="380" fill="url(#sky)"/>
    <g filter="url(#blur)" opacity="0.75">
      <circle class="blob" cx="220" cy="120" r="170" fill="#4F46E5"/>
      <circle class="blob b2" cx="900" cy="300" r="190" fill="#DB2777"/>
      <circle class="blob b3" cx="1080" cy="40" r="140" fill="#7C3AED"/>
    </g>
    <g opacity="0.07" stroke="#fff">
      {''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="380"/>' for x in range(0, 1201, 40))}
      {''.join(f'<line x1="0" y1="{y}" x2="1200" y2="{y}"/>' for y in range(0, 381, 40))}
    </g>
    <g class="logo">
      <g transform="translate(70 70) scale(0.469)">
        {LOGO_BODY}
        <g clip-path="url(#logoclip)"><rect class="sweep" x="-200" y="-100" width="180" height="720" fill="url(#shine)" transform="rotate(20)"/></g>
      </g>
    </g>
    <text x="380" y="150" class="title rise" fill="url(#title)">Prose Polish</text>
    <text x="382" y="200" class="tag rise" style="animation-delay:.35s">Remove the AI. <tspan class="k">Keep every claim.</tspan></text>
    <text x="382" y="238" class="sub rise" style="animation-delay:.7s">31 patterns · 3 registers · 7 integrity invariants · 1 checker<tspan class="caret" fill="#C4B5FD"> ▌</tspan></text>
    {''.join(chips)}
    <text x="1170" y="356" text-anchor="end" class="sub rise" style="animation-delay:2.4s;font-size:13px;fill:#64748B">by Muhammad Rehan · @Rohtanza</text>
  </g>
</svg>
"""


def demo() -> str:
    """Before -> after -> checker, looping every 16s."""
    D = 16  # seconds per loop

    def kf(name, *stops):
        """stops: (percent, opacity) pairs."""
        body = " ".join(f"{p}% {{ opacity: {o}; }}" for p, o in stops)
        return f"@keyframes {name} {{ {body} }}"

    # Before text. Segments: (text, kind) where kind in '', 'bad', 'keep'.
    before = [
        [("This ", ""), ("groundbreaking", "bad"), (" study serves as a ", ""), ("compelling", "bad")],
        [("testament", "bad"), (" to the ", ""), ("transformative potential", "bad"), (" of adaptive", "")],
        [("scheduling. The results ", ""), ("suggest", "keep"), (" adaptive scheduling ", ""), ("may", "keep")],
        [("be associated with", "keep"), (" reduced latency ", ""), ("in our sample", "keep"), (" of ", ""), ("42", "keep")],
        [("deployments, a ", ""), ("17.3%", "keep"), (" improvement ", ""), ("(Okonkwo et al., 2019)", "keep"), (".", "")],
    ]
    after = [
        [("The results ", ""), ("suggest", "keep"), (" adaptive scheduling ", ""), ("may be associated", "keep")],
        [("with", "keep"), (" reduced latency ", ""), ("in our sample", "keep"), (" of ", ""), ("42", "keep"), (" deployments: a", "")],
        [("17.3%", "keep"), (" improvement ", ""), ("(Okonkwo et al., 2019)", "keep"), (".", "")],
    ]

    def lines(rows, x, y0, dy):
        out = []
        for i, row in enumerate(rows):
            spans = "".join(
                f'<tspan class="{k}">{escape(t)}</tspan>' if k else escape(t) for t, k in row)
            out.append(f'<text x="{x}" y="{y0 + i * dy}" class="body" xml:space="preserve">{spans}</text>')
        return "\n    ".join(out)

    checks = ["numbers", "citations", "hedges", "claim rungs", "glyphs"]
    check_rows = []
    for i, c in enumerate(checks):
        check_rows.append(
            f'<g class="ck ck{i}"><text x="70" y="{614 + i * 32}" class="mono">'
            f'<tspan fill="#94A3B8">{c:<13}</tspan><tspan fill="#34D399" font-weight="700">✓ ok</tspan></text></g>')
    ck_css = "\n    ".join(
        f".ck{i} {{ animation: ck{i} {D}s infinite; }} "
        + kf(f"ck{i}", (0, 0), (60 + i * 3, 0), (62 + i * 3, 1), (95, 1), (100, 0))
        for i in range(len(checks)))

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="830" viewBox="0 0 1000 830" role="img" aria-label="Demo: Prose Polish removes AI patterns and the checker confirms every number, citation and hedge survived">
  <title>Prose Polish demo</title>
  <defs>
    <linearGradient id="card" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#111827"/><stop offset="1" stop-color="#0B1020"/></linearGradient>
    <linearGradient id="edge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6366F1"/><stop offset=".5" stop-color="#A855F7"/><stop offset="1" stop-color="#F43F5E"/></linearGradient>
  </defs>
  <style>
    .body {{ font: 400 23px {MONO}; fill: #CBD5E1; }}
    .mono {{ font: 400 20px {MONO}; }}
    .label {{ font: 700 13px {SANS}; letter-spacing: 2px; }}
    .h {{ font: 700 16px {SANS}; fill: #E2E8F0; }}
    .bad {{ fill: #FB7185; animation: bad {D}s infinite; }}
    {kf("bad", (0, 1), (30, 1), (38, 0.18), (95, 0.18), (100, 1))}
    .keep {{ fill: #6EE7B7; font-weight: 700; }}
    .before .keep {{ animation: keep {D}s infinite; }}
    @keyframes keep {{ 0%,8% {{ fill: #CBD5E1; }} 14%,95% {{ fill: #6EE7B7; }} 100% {{ fill: #CBD5E1; }} }}
    .badtag {{ animation: badtag {D}s infinite; }} {kf("badtag", (0, 0), (6, 0), (10, 1), (34, 1), (38, 0), (100, 0))}
    .keeptag {{ animation: keeptag {D}s infinite; }} {kf("keeptag", (0, 0), (12, 0), (16, 1), (95, 1), (100, 0))}
    .arrow {{ animation: arrow {D}s infinite; }} {kf("arrow", (0, 0.15), (38, 0.15), (42, 1), (95, 1), (100, 0.15))}
    .after {{ animation: after {D}s infinite; }} {kf("after", (0, 0), (42, 0), (48, 1), (95, 1), (100, 0))}
    .verdict {{ animation: verdict {D}s infinite; }} {kf("verdict", (0, 0), (76, 0), (79, 1), (95, 1), (100, 0))}
    {ck_css}
    .flow {{ stroke-dasharray: 6 8; animation: flow 1s linear infinite; }}
    @keyframes flow {{ to {{ stroke-dashoffset: -14; }} }}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} .bad {{ opacity: .18; }} }}
  </style>
  <rect x="1" y="1" width="998" height="828" rx="22" fill="url(#card)" stroke="url(#edge)" stroke-width="2"/>
  <circle cx="34" cy="32" r="7" fill="#F87171"/><circle cx="58" cy="32" r="7" fill="#FBBF24"/><circle cx="82" cy="32" r="7" fill="#34D399"/>
  <text x="500" y="37" text-anchor="middle" class="h" fill-opacity=".7" style="font-weight:600;fill:#94A3B8">prose-polish · scholarly register</text>

  <g class="before">
    <text x="60" y="92" class="label" fill="#94A3B8">ORIGINAL (AI-DRAFTED)</text>
    <g class="badtag"><rect x="660" y="74" width="150" height="26" rx="13" fill="#FB7185" fill-opacity=".15" stroke="#FB7185" stroke-opacity=".6"/><text x="735" y="92" text-anchor="middle" class="label" style="font-size:11px" fill="#FB7185">AI PATTERN</text></g>
    <g class="keeptag"><rect x="820" y="74" width="120" height="26" rx="13" fill="#34D399" fill-opacity=".15" stroke="#34D399" stroke-opacity=".6"/><text x="880" y="92" text-anchor="middle" class="label" style="font-size:11px" fill="#34D399">PROTECTED</text></g>
    {lines(before, 60, 136, 36)}
  </g>

  <g class="arrow">
    <line x1="500" y1="306" x2="500" y2="346" stroke="#A78BFA" stroke-width="3" class="flow"/>
    <path d="M488 342 L500 358 L512 342" fill="none" stroke="#A78BFA" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
    <text x="524" y="338" class="label" fill="#A78BFA">POLISH</text>
  </g>

  <g class="after">
    <text x="60" y="400" class="label" fill="#C4B5FD">REWRITE</text>
    {lines(after, 60, 442, 36)}
  </g>

  <line x1="40" y1="548" x2="960" y2="548" stroke="#1F2937" stroke-width="2"/>
  <text x="60" y="580" class="mono" fill="#64748B" style="font-size:15px">$ python3 check_invariants.py original.md revised.md</text>
  {"".join(check_rows)}
  <g class="verdict">
    <rect x="560" y="628" width="380" height="96" rx="14" fill="#064E3B" fill-opacity=".55" stroke="#34D399" stroke-opacity=".7"/>
    <text x="750" y="668" text-anchor="middle" class="h" style="font-size:22px;fill:#6EE7B7">CLEAN</text>
    <text x="750" y="700" text-anchor="middle" class="mono" style="font-size:14px" fill="#A7F3D0">every number, citation &amp; hedge kept</text>
  </g>
  <text x="500" y="800" text-anchor="middle" class="mono" style="font-size:13px" fill="#475569">output from the real checker on this exact text</text>
</svg>
"""


def divider() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="8" viewBox="0 0 1200 8" preserveAspectRatio="none" aria-hidden="true">
  <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#4338CA"/><stop offset=".33" stop-color="#7C3AED"/><stop offset=".66" stop-color="#F43F5E"/><stop offset="1" stop-color="#4338CA"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="0 0;1 0" dur="6s" repeatCount="indefinite"/>
  </linearGradient></defs>
  <rect width="1200" height="8" rx="4" fill="url(#g)"/>
</svg>
"""


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (OUT / "banner.svg").write_text(banner())
    (OUT / "demo.svg").write_text(demo())
    (OUT / "divider.svg").write_text(divider())
    print("wrote", ", ".join(p.name for p in sorted(OUT.glob("*.svg"))))

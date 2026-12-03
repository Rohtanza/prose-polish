#!/usr/bin/env python3
"""Deterministic invariant check between an original text and its rewrite.

Editing prose for style must not change what the prose claims. This script
compares the two versions on the dimensions a stylistic rewrite most often
corrupts by accident, and reports every difference so a human can judge it.

  numbers    every numeric token, compared as a multiset
  citations  bracketed [12], author-year (Smith, 2020), narrative Smith (2020),
             and <!--ref:slug--> markers
  hedges     epistemic qualifiers whose removal upgrades a claim
  claims     verbs on the claim-strength ladder, bucketed by rung
  glyphs     zero-width and homoglyph characters in the revision

Design notes
------------
Fold before split. The whole text is NFKC-normalized and dash-folded BEFORE
tokenizing, so a fullwidth digit or a Cyrillic lookalike can neither smuggle a
changed value past the comparison nor raise a false alarm on an unchanged one.

Advisory by default. A difference is not automatically a defect -- the author
may have authorized it. The script surfaces differences; it does not adjudicate
them. Use --strict (exit 1 on any finding) in automated gates.

Necessary, not sufficient. Exact-token conservation cannot see negation,
comparison direction, causal attachment, or paraphrase-level drift. Those stay
with the reading layers. A clean run is not a fidelity guarantee.

Stdlib only. No install step.

Usage
-----
    python3 check_invariants.py original.md revised.md
    python3 check_invariants.py original.md revised.md --json
    python3 check_invariants.py original.md revised.md --strict
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

# --------------------------------------------------------------------------
# Normalization: fold before split
# --------------------------------------------------------------------------

# Dash variants folded to ASCII hyphen so an em-dash rewrite does not read as a
# numeric change. Quote variants folded so curly/straight swaps stay invisible
# to the comparison.
_FOLD = {
    "\u2010": "-", "\u2011": "-", "\u2012": "-", "\u2013": "-",
    "\u2014": "-", "\u2015": "-", "\u2212": "-", "\uff0d": "-",
    "\u2018": "'", "\u2019": "'", "\u201a": "'", "\u201b": "'",
    "\u201c": '"', "\u201d": '"', "\u201e": '"', "\u201f": '"',
    "\u00a0": " ", "\u2007": " ", "\u202f": " ",
}

# Characters with no business in edited prose. Zero-width joiners and friends
# are a watermarking / detector-evasion tell; if a rewrite introduces them, the
# author should know.
_INVISIBLE = {
    "\u200b": "ZERO WIDTH SPACE",
    "\u200c": "ZERO WIDTH NON-JOINER",
    "\u200d": "ZERO WIDTH JOINER",
    "\u2060": "WORD JOINER",
    "\ufeff": "ZERO WIDTH NO-BREAK SPACE",
    "\u00ad": "SOFT HYPHEN",
    "\u180e": "MONGOLIAN VOWEL SEPARATOR",
}

# Cyrillic and Greek letters that render identically to Latin ones. Their
# presence in an otherwise-Latin document means someone substituted glyphs.
_HOMOGLYPHS = {
    "\u0430": "a", "\u0435": "e", "\u043e": "o", "\u0440": "p",
    "\u0441": "c", "\u0445": "x", "\u0443": "y", "\u0456": "i",
    "\u0410": "A", "\u0415": "E", "\u041e": "O", "\u0420": "P",
    "\u0421": "C", "\u0425": "X", "\u03bf": "o", "\u0391": "A",
    "\u0392": "B", "\u0397": "H", "\u039f": "O",
}


def fold(text: str) -> str:
    """NFKC-normalize and fold dash/quote/space variants. Run before tokenizing."""
    text = unicodedata.normalize("NFKC", text)
    return "".join(_FOLD.get(ch, ch) for ch in text)


def scan_glyphs(raw: str) -> list[dict]:
    """Find invisible and homoglyph characters in unfolded text."""
    findings = []
    for ch, name in _INVISIBLE.items():
        n = raw.count(ch)
        if n:
            findings.append({"char": repr(ch), "name": name, "count": n,
                             "kind": "invisible"})
    for ch, looks_like in _HOMOGLYPHS.items():
        n = raw.count(ch)
        if n:
            findings.append({"char": repr(ch), "name": unicodedata.name(ch, "?"),
                             "looks_like": looks_like, "count": n,
                             "kind": "homoglyph"})
    return findings


# --------------------------------------------------------------------------
# Tokenizers
# --------------------------------------------------------------------------

_MANTISSA = r"(?:\d+(?:,\d{3})*(?:\.\d+)?|\.\d+)"
_EXPONENT = r"(?:[eE][-+]?\d+)?"
# A sign attaches only after start/whitespace/([/=/:/,/; so `0.58-0.92` stays two
# unsigned endpoints while `b = -0.45` keeps its sign. The second branch has an
# explicit letter guard so identifier fragments (H2, v2.7, Model-A7) are not
# counted as prose numbers.
NUMBER_RE = re.compile(
    rf"(?:(?<=[\s(\[=:,;])|^)-?{_MANTISSA}{_EXPONENT}%?"
    rf"|(?<![A-Za-z\d.]){_MANTISSA}{_EXPONENT}%?"
)

REF_MARKER_RE = re.compile(r"<!--\s*ref:([A-Za-z][A-Za-z0-9_:-]*)(?:\s[^>]*)?-->")
SQUARE_CITE_RE = re.compile(r"\[(?:\d+[-,;\s]*)+\]")
# (Smith, 2020) / (Li & Chen, 2023, p. 44) / (Okonkwo et al., 2019)
PAREN_CITE_RE = re.compile(
    r"\(\s*[A-Z][\w'\u2019-]*(?:\s+(?:et\s+al\.?|and|&)\s*[A-Z]?[\w'\u2019-]*)*"
    r"\s*,\s*(?:n\.d\.|\d{4}[a-z]?)[^)]*\)"
)
# Smith (2020) / Al-Masri et al. (2019) / Okonkwo and Vidal (2021)
NARRATIVE_CITE_RE = re.compile(
    r"\b([A-Z][\w'\u2019-]+(?:\s+(?:et\s+al\.?|and|&)\s+[A-Z]?[\w'\u2019-]+)*)"
    r"\s*\((\d{4}[a-z]?)\)"
)

# Removal of any of these upgrades a claim from qualified to unconditional.
HEDGES = [
    "may", "might", "could", "appears to", "seems to", "tends to",
    "suggests", "indicates", "is consistent with", "are consistent with",
    "tentative", "preliminary", "exploratory", "provisional",
    "potentially", "arguably", "presumably", "plausibly",
    "in our sample", "in this sample", "for this cohort", "in this context",
    "under the conditions tested", "within the scope of",
    "cannot establish", "does not establish", "limited to",
    "approximately", "roughly", "estimated",
    "about",  # numeric-context only; see HEDGE_OVERRIDES
]

# A few hedge words are ambiguous with ordinary function words. "About" hedges
# only when it quantifies ("about 40 sites"); as a preposition ("not just about
# speed") it carries no epistemic load and would flood the report with noise.
HEDGE_OVERRIDES = {
    "about": r"\babout\s+(?=[-]?[\d$\u00a3\u20ac])",
}

# Ordered weakest to strongest. A verb leaving one rung and appearing in another
# is a claim-strength move and needs author authorization.
LADDER = [
    ("1-consistent", ["is consistent with", "are consistent with", "may suggest",
                      "appears to", "seems to", "points toward"]),
    ("2-associated", ["associated with", "correlates with", "correlated with",
                      "relates to", "related to", "linked to", "co-occurs with"]),
    ("3-predicts",   ["predicts", "predicted", "predictive of", "forecasts"]),
    ("4-contributes", ["contributes to", "contributed to", "plays a role in"]),
    ("5-affects",    ["affects", "influences", "leads to", "shapes", "drives",
                      "reduces", "increases", "improves", "lowers", "raises"]),
    ("6-causes",     ["causes", "caused", "determines", "demonstrates that",
                      "proves", "establishes", "confirms", "shows that"]),
]


def _phrase_re(phrase: str) -> re.Pattern:
    return re.compile(r"\b" + r"\s+".join(re.escape(w) for w in phrase.split()) + r"\b",
                      re.IGNORECASE)


_HEDGE_RES = [
    (h, re.compile(HEDGE_OVERRIDES[h], re.IGNORECASE) if h in HEDGE_OVERRIDES
     else _phrase_re(h))
    for h in HEDGES
]
_LADDER_RES = [(rung, [(p, _phrase_re(p)) for p in phrases])
               for rung, phrases in LADDER]


def numbers(text: str) -> Counter:
    return Counter(m.group(0).strip() for m in NUMBER_RE.finditer(text))


def citations(text: str) -> Counter:
    c = Counter()
    for m in REF_MARKER_RE.finditer(text):
        c[f"ref:{m.group(1)}"] += 1
    body = REF_MARKER_RE.sub(" ", text)
    for m in SQUARE_CITE_RE.finditer(body):
        c[re.sub(r"\s+", "", m.group(0))] += 1
    for m in PAREN_CITE_RE.finditer(body):
        c[re.sub(r"\s+", " ", m.group(0)).strip()] += 1
    for m in NARRATIVE_CITE_RE.finditer(body):
        author = re.sub(r"\s+", " ", m.group(1)).strip()
        c[f"{author} ({m.group(2)})"] += 1
    return c


def hedges(text: str) -> Counter:
    return Counter({h: n for h, rx in _HEDGE_RES if (n := len(rx.findall(text)))})


def rungs(text: str) -> Counter:
    c = Counter()
    for rung, pats in _LADDER_RES:
        total = sum(len(rx.findall(text)) for _, rx in pats)
        if total:
            c[rung] = total
    return c


# --------------------------------------------------------------------------
# Comparison
# --------------------------------------------------------------------------

def diff(before: Counter, after: Counter) -> dict:
    """Return dropped / added / changed-count entries between two multisets."""
    dropped, added, changed = {}, {}, {}
    for key in set(before) | set(after):
        b, a = before.get(key, 0), after.get(key, 0)
        if b == a:
            continue
        if a == 0:
            dropped[key] = b
        elif b == 0:
            added[key] = a
        else:
            changed[key] = {"before": b, "after": a}
    return {"dropped": dropped, "added": added, "changed": changed}


def _empty(d: dict) -> bool:
    return not (d["dropped"] or d["added"] or d["changed"])


def analyze(original_raw: str, revised_raw: str) -> dict:
    o, r = fold(original_raw), fold(revised_raw)
    report = {
        "numbers": diff(numbers(o), numbers(r)),
        "citations": diff(citations(o), citations(r)),
        "hedges": diff(hedges(o), hedges(r)),
        "claim_rungs": diff(rungs(o), rungs(r)),
        "glyphs": scan_glyphs(revised_raw),
    }
    # Severity: numbers and citations are near-always defects. Hedge drops and
    # rung movement are the subtle-corruption class. Added hedges are usually
    # harmless overhedging, so they do not by themselves count as a finding.
    blocking = (
        not _empty(report["numbers"])
        or not _empty(report["citations"])
        or bool(report["hedges"]["dropped"])
        or not _empty(report["claim_rungs"])
        or bool(report["glyphs"])
    )
    report["clean"] = not blocking
    return report


# --------------------------------------------------------------------------
# Rendering
# --------------------------------------------------------------------------

def _section(title: str, d: dict, note: str = "") -> list[str]:
    if _empty(d):
        return [f"  {title:<12} ok"]
    lines = [f"  {title:<12} {'DIFFERENCES'}"]
    for key, n in sorted(d["dropped"].items()):
        lines.append(f"      dropped   {key!r} x{n}")
    for key, n in sorted(d["added"].items()):
        lines.append(f"      added     {key!r} x{n}")
    for key, v in sorted(d["changed"].items()):
        lines.append(f"      count     {key!r} {v['before']} -> {v['after']}")
    if note:
        lines.append(f"      note: {note}")
    return lines


def render(report: dict) -> str:
    out = ["Invariant check: original -> revised", ""]
    out += _section("numbers", report["numbers"],
                    "every numeric token must survive a stylistic edit")
    out += _section("citations", report["citations"],
                    "a rewrite must not orphan, add, or re-attribute a citation")
    out += _section("hedges", report["hedges"],
                    "a dropped hedge upgrades the claim; added hedges may be overhedging")
    out += _section("claim rungs", report["claim_rungs"],
                    "movement in either direction misrepresents the author")

    if report["glyphs"]:
        out.append(f"  {'glyphs':<12} DIFFERENCES")
        for g in report["glyphs"]:
            if g["kind"] == "invisible":
                out.append(f"      invisible {g['name']} x{g['count']}")
            else:
                out.append(f"      homoglyph {g['name']} (reads as "
                           f"{g['looks_like']!r}) x{g['count']}")
        out.append("      note: edited prose should contain neither")
    else:
        out.append(f"  {'glyphs':<12} ok")

    out.append("")
    out.append("CLEAN - no invariant differences detected" if report["clean"]
               else "REVIEW - differences above need author sign-off or reversal")
    out.append("Advisory only: exact-token conservation cannot see negation, "
               "comparison\ndirection, or paraphrase drift. Read the text too.")
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Check that a stylistic rewrite preserved the original's claims.")
    ap.add_argument("original", type=Path)
    ap.add_argument("revised", type=Path)
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--strict", action="store_true",
                    help="exit 1 when any difference is found")
    args = ap.parse_args(argv)

    for p in (args.original, args.revised):
        if not p.is_file():
            print(f"error: no such file: {p}", file=sys.stderr)
            return 2

    report = analyze(args.original.read_text(encoding="utf-8", errors="replace"),
                     args.revised.read_text(encoding="utf-8", errors="replace"))

    text = (json.dumps(report, indent=2, ensure_ascii=False) if args.json
            else render(report))
    try:
        print(text)
        sys.stdout.flush()
    except BrokenPipeError:
        # Output was piped into something that closed early (head, less).
        # Not an error condition; suppress the interpreter's shutdown warning.
        try:
            sys.stdout.close()
        except BrokenPipeError:
            pass
        return 0

    return 1 if (args.strict and not report["clean"]) else 0


if __name__ == "__main__":
    sys.exit(main())

# Prose Polish

[![ci](https://github.com/Rohtanza/prose-polish/actions/workflows/ci.yml/badge.svg)](https://github.com/Rohtanza/prose-polish/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

An agent skill for Claude, Cursor, Codex, Gemini CLI, Copilot, Windsurf and any agent that reads `SKILL.md` or `AGENTS.md`.

Removes AI-generated writing patterns while provably preserving what the text claims.

Built by merging two skills that disagreed with each other: a **humanizer** (28 patterns from Wikipedia's *Signs of AI writing*, plus detection theory around perplexity, burstiness, discourse scaffolding, and cognitive markers) and an **academic research toolkit** whose own writing-quality reference states flatly: *"This is NOT a humanizer. We do not aim to fool AI detectors."*

The disagreement is the interesting part, and resolving it is what this skill is.

## The problem with each parent

The humanizer's advice is effective and, applied to anything with a claim in it, destructive. "Express uncertainty," "have opinions," "reach for secondary word choices," "let some mess in," "add a parenthetical aside" — run that over a research paper and you get prose that reads better and says something different. Hedges vanish. `Associated with` becomes `drives`. A citation slides one sentence during a restructure and now supports a claim its source never made. None of it shows up as damage.

The academic toolkit had the antidote — a claim-strength ladder, protected hedging categories, a deterministic token-conservation checker — but deliberately declined to do the rewriting. Its checklist fixes vocabulary and rhythm and stops there.

So: **the humanizer's diagnostic depth, bounded by the academic side's integrity invariants, with the guarantee made mechanical rather than aspirational.**

## What's new in the merge

| | Humanizer | Academic | Prose Polish |
|---|---|---|---|
| Pattern catalog | 28 | flagged terms + throat-clearing | 31, with discipline exceptions |
| Register | one implicit (blog) | scholarly only | 3 profiles + per-section targets |
| Claim preservation | none | ladder, advisory | E1–E7, checked |
| Verification | LLM self-audit | token conservation script | both gates, required |
| Fabrication | encouraged | n/a | prohibited (E3) |
| Glyph tricks | n/a | detected | prohibited (E5) |

Three things the merge adds that neither parent had:

**Register profiles.** The humanizer's techniques assume a blog. Contractions, fragments, opening with *But*, parenthetical asides — correct for an essay, disqualifying in a methods section. Scholarly / professional / conversational profiles gate which techniques are available, with per-section targets so a Discussion gets high sentence variance and a Methods section is left uniform, because procedural text is *supposed* to be metronomic.

**The discipline exception.** `Robust` is a flagged AI word and also a technical term in statistics. `Paradigm shift` is Kuhn's. `Significant` in a results section means *p* below threshold and cannot be softened. A false positive here does more damage than the pattern.

**Mechanical verification.** `skills/prose-polish/scripts/check_invariants.py` diffs numbers, citations, hedges, claim-strength rungs, and glyphs between the original and the rewrite. Stdlib only, no install.

## The checker

```bash
python3 skills/prose-polish/scripts/check_invariants.py original.md revised.md
python3 skills/prose-polish/scripts/check_invariants.py original.md revised.md --strict   # exit 1 on findings
python3 skills/prose-polish/scripts/check_invariants.py original.md revised.md --json
```

On a rewrite that reads better and quietly overclaims:

```
numbers      dropped '17.3%' x1 · added '17%' x1
citations    dropped 'Smith (2020)' x1 · added 'Smith (2021)' x1
hedges       dropped 'may' · 'in our sample' · 'preliminary' · 'cannot establish'
claim rungs  dropped '2-associated' x1 · added '6-causes' x1
glyphs       ok
```

Design notes:

- **Fold before split.** NFKC normalization and dash folding happen before tokenizing, so a fullwidth `４２` can neither smuggle a changed value past the comparison nor false-flag an unchanged one.
- **Glyph scan.** Zero-width characters and Cyrillic homoglyphs are reported. Edited prose should contain neither, whatever produced it.
- **Advisory, not a gate.** A difference isn't automatically a defect — the author may have authorized it. The checker surfaces; the human judges. What it prevents is the *silent* version.
- **Necessary, not sufficient.** Token conservation is blind to negation, comparison direction, quantifier scope, and paraphrase drift. Those need a reading pass, and a clean run is never a fidelity guarantee.

## What it won't do

**Fabricate authorship.** No invented anecdotes, opinions, or experiences. "That number surprised me" is the most effective humanizing device there is, and it's a false statement about a real person published under their name.

**Glyph tricks.** Zero-width characters and homoglyph substitution do nothing for a reader, corrupt search and screen readers, and are treated as misconduct in exactly the settings where people reach for them.

If your own writing is getting false-flagged by a detector — which happens often, especially to non-native English writers and to formulaic technical prose — this skill helps, and keeping draft history is the evidence that actually settles a dispute. If the goal is submitting machine-written work where that's prohibited, editing the prose doesn't change the authorship question.

## Install

### Claude Code (plugin, recommended)

```
/plugin marketplace add Rohtanza/prose-polish
/plugin install prose-polish@prose-polish
```

Or copy the skill folder directly:

```bash
git clone https://github.com/Rohtanza/prose-polish && cp -r prose-polish/skills/prose-polish ~/.claude/skills/
```

### Claude.ai and Claude Desktop

Download `prose-polish.zip` from the [latest release](https://github.com/Rohtanza/prose-polish/releases/latest), then upload it under **Settings → Capabilities → Skills**.

### Any agent, one command

```bash
curl -fsSL https://raw.githubusercontent.com/Rohtanza/prose-polish/main/install.sh | bash
```

With no arguments the installer puts the skill in the user-level skills folder of every agent it finds (`~/.claude/skills`, `~/.cursor/skills`, `~/.codex/skills`). Name agents to pick (piped: `... | bash -s claude cursor`), or install into a single project:

```bash
./install.sh claude cursor                 # user-level, only these
./install.sh --project . cursor windsurf   # project-level
./install.sh --project . all
```

Works with the [`skills` CLI](https://github.com/vercel-labs/skills) too: `npx skills add Rohtanza/prose-polish`.

### Per agent

| Agent | How it loads | Installed to |
|---|---|---|
| Claude Code | native skill / plugin | `~/.claude/skills/` or `.claude/skills/` |
| Claude.ai / Desktop | uploaded zip | Settings → Skills |
| Cursor | native skill + project rule | `~/.cursor/skills/`, `.cursor/rules/prose-polish.mdc` |
| OpenAI Codex | native skill | `~/.codex/skills/` |
| Gemini CLI | extension | `gemini extensions install https://github.com/Rohtanza/prose-polish` |
| GitHub Copilot | instructions file | `.github/instructions/prose-polish.instructions.md` |
| Windsurf | rule | `.windsurf/rules/prose-polish.md` |
| Others (Aider, OpenCode, Zed, Amp…) | `AGENTS.md` | `AGENTS.md` snippet |

Rule-based agents (Cursor rules, Windsurf, Copilot, `AGENTS.md`) get a short rule that points at a shared copy of the skill in `.agents/skills/prose-polish/`, so the full instructions, references, and checker are all available.

The checker needs only Python 3, standard library.

## Layout

```
prose-polish/
├── skills/prose-polish/               # the skill itself (portable, agent-neutral)
│   ├── SKILL.md                       # process, techniques, two gates, worked example
│   ├── references/
│   │   ├── integrity_invariants.md    # E1–E7: read first, every time
│   │   ├── register_profiles.md       # 3 registers, per-section targets, exceptions
│   │   ├── patterns.md                # all 31 patterns, before/after
│   │   └── voice_calibration.md       # 6-dimension profile from writing samples
│   └── scripts/check_invariants.py    # deterministic verification, stdlib only
├── .claude-plugin/                    # Claude Code plugin + marketplace manifests
├── gemini-extension.json, GEMINI.md   # Gemini CLI extension
├── integrations/                      # Cursor, Windsurf, Copilot, AGENTS.md rules
├── install.sh                         # multi-agent installer
├── tools/package.sh                   # builds the Claude.ai upload zip
└── tests/                             # checker smoke tests (run in CI)
```

## Use

```
Polish this draft: [text]
Humanize this — it's for a journal, so keep every hedge intact.
Edit this for style. Here are two things I've written before, match my voice: [samples]
```

Voice calibration takes 2–3 samples of the author's own writing and matches sentence rhythm, hedging preferences, connectives, citation style, and quirks. Personalization, not disguise — and a warning if the samples look AI-drafted themselves, since calibrating against those reproduces what you're removing.

## Sources

Pattern catalog derived from [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) (WikiProject AI Cleanup). Claim-strength ladder, protected-hedging categories, token conservation, and fold-before-split normalization from academic writing-integrity practice.

## License

MIT. See [LICENSE](LICENSE).

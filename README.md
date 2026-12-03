<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" alt="Prose Polish. Remove the AI. Keep every claim." width="100%">
</picture>

[Install](#install) &nbsp;·&nbsp; [Usage](#usage) &nbsp;·&nbsp; [How it works](#how-it-works) &nbsp;·&nbsp; [Checker](#the-checker) &nbsp;·&nbsp; [Releases](https://github.com/Rohtanza/prose-polish/releases)

</div>

<br>

Prose Polish is an agent skill that edits AI-drafted writing so it reads like a person wrote it, without changing what the text claims. Every rewrite keeps its numbers, citations, hedges and claim strength, and a deterministic checker verifies that before the text is handed back.

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo-dark.svg">
  <img src="assets/demo-light.svg" alt="Demo: AI patterns are removed; the checker confirms every number, citation and hedge is unchanged." width="100%">
</picture>

## Why

Most humanizers improve the prose by quietly changing the claim. The same paragraph, checked by the same script:

| | Typical humanizer | Prose Polish |
|---|---|---|
| Output | Adaptive scheduling cuts latency across 42 deployments: a 17% improvement. | The results suggest adaptive scheduling may be associated with reduced latency in our sample of 42 deployments: a 17.3% improvement. |
| Numbers | `17.3%` became `17%` | unchanged |
| Hedges | `may`, `in our sample` dropped | unchanged |
| Claim strength | "associated with" became "cuts" | unchanged |

## Capabilities

| | |
|---|---|
| **31 patterns** | Significance inflation, AI vocabulary, rule of three, negative parallelisms, em-dash overuse, throat-clearing, chatbot artifacts, generic conclusions. Each with a before and after. |
| **7 integrity invariants** | No dropped hedges, no claim-strength drift, no altered numbers, no moved citations, no invented experience, no hidden characters. |
| **3 registers** | Scholarly, professional and conversational profiles control which techniques apply, with targets per section. |
| **Voice calibration** | Matches rhythm, hedging and phrasing from two or three samples of your own writing. |
| **Deterministic checker** | A standard-library Python script that diffs the original and the rewrite. |

## Install

**Claude Code**

```
/plugin marketplace add Rohtanza/prose-polish
/plugin install prose-polish@prose-polish
```

**Claude.ai and Claude Desktop**

Download `prose-polish.zip` from the [latest release](https://github.com/Rohtanza/prose-polish/releases/latest) and upload it in Settings → Capabilities → Skills.

**Cursor, Codex and other agents**

```bash
curl -fsSL https://raw.githubusercontent.com/Rohtanza/prose-polish/main/install.sh | bash
```

This installs into every supported agent found on the machine. To choose agents or install into a single project:

```bash
./install.sh claude cursor
./install.sh --project ~/my-paper all
```

With the [skills CLI](https://github.com/vercel-labs/skills): `npx skills add Rohtanza/prose-polish`.

<details>
<summary>Supported agents</summary>
<br>

| Agent | Mechanism | Location |
|---|---|---|
| Claude Code | Skill or plugin | `~/.claude/skills/` |
| Claude.ai, Claude Desktop | Uploaded skill | Settings → Skills |
| Cursor | Skill and project rule | `~/.cursor/skills/`, `.cursor/rules/` |
| OpenAI Codex | Skill | `~/.codex/skills/` |
| Gemini CLI | Extension | `gemini extensions install https://github.com/Rohtanza/prose-polish` |
| GitHub Copilot | Instructions file | `.github/instructions/` |
| Windsurf | Rule | `.windsurf/rules/` |
| Aider, OpenCode, Zed, Amp | `AGENTS.md` | Project root |

</details>

## Usage

Ask in plain language. The skill activates on requests such as *humanize*, *make this less AI*, *polish my writing* or *edit my paper*.

```text
Polish this draft: …
Humanize this for a journal. Keep every hedge.
Edit for style and match my voice from these two samples: …
```

## How it works

1. **Classify** the genre, audience and register.
2. **Inventory** what must survive: numbers, citations, hedges, claim verbs, defined terms.
3. **Calibrate** to the author's voice when samples are provided.
4. **Scan** against the 31 patterns, respecting discipline-specific exceptions.
5. **Rewrite** vocabulary, rhythm, transitions and voice within the register's limits.
6. **Verify** through two gates: an adversarial self-review and the invariant checker.
7. **Deliver** the revised text with a short record of what changed.

Documents longer than about 500 words are rewritten section by section, so the style doesn't drift back toward the model's defaults.

## The checker

```bash
python3 skills/prose-polish/scripts/check_invariants.py original.md revised.md
python3 skills/prose-polish/scripts/check_invariants.py original.md revised.md --strict
python3 skills/prose-polish/scripts/check_invariants.py original.md revised.md --json
```

| Check | Detects |
|---|---|
| Numbers | `17.3%` rounded to `17%`, a missing sample size |
| Citations | A changed year, a citation that moved or disappeared |
| Hedges | `may`, `in our sample`, `preliminary` removed |
| Claim strength | `associated with` raised to `causes` |
| Glyphs | Zero-width characters, Cyrillic look-alikes |

Text is Unicode-normalized before comparison, so a full-width digit can neither hide a change nor cause a false alarm. `--strict` exits with status 1 on any difference, for use in CI.

The checker reports; the author decides. It can't detect negation, comparison direction or paraphrase drift, so a clean result never replaces reading the text.

## Principles

Prose Polish does not invent anecdotes, opinions or experiences, and does not insert hidden characters to fool detectors. If your own writing is being falsely flagged as AI-generated, it helps, and keeping draft history is the evidence that resolves a dispute. It does not change who wrote a piece.

## Repository

```
skills/prose-polish/     The skill: SKILL.md, references, checker
.claude-plugin/          Claude Code plugin and marketplace
integrations/            Cursor, Windsurf, Copilot and AGENTS.md rules
gemini-extension.json    Gemini CLI extension
install.sh               Installer for all agents
tools/                   Release packaging and README assets
tests/                   Checker tests, run in CI
```

## Credits

Pattern catalog derived from [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). Claim-strength ladder, protected hedging and token conservation come from academic writing-integrity practice.

<br>

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
  <img src="assets/logo-light.svg" width="56" alt="Prose Polish">
</picture>
<br><br>
<sub>Created by <a href="https://github.com/Rohtanza">Muhammad Rehan</a>. Released under the <a href="LICENSE">MIT License</a>.</sub>
</div>

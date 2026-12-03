<div align="center">

<img src="assets/banner.svg" alt="Prose Polish: remove the AI, keep every claim" width="100%">

<br>

[![CI](https://img.shields.io/github/actions/workflow/status/Rohtanza/prose-polish/ci.yml?branch=main&style=for-the-badge&label=checks&logo=githubactions&logoColor=white&color=10B981)](https://github.com/Rohtanza/prose-polish/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/Rohtanza/prose-polish?style=for-the-badge&color=7C3AED&logo=github)](https://github.com/Rohtanza/prose-polish/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-4338CA?style=for-the-badge)](LICENSE)
[![Stars](https://img.shields.io/github/stars/Rohtanza/prose-polish?style=for-the-badge&color=F43F5E&logo=github)](https://github.com/Rohtanza/prose-polish/stargazers)

[![Claude Code](https://img.shields.io/badge/Claude_Code-plugin-D97757?style=flat-square&logo=anthropic&logoColor=white)](#-claude-code)
[![Claude.ai](https://img.shields.io/badge/Claude.ai-skill-D97757?style=flat-square&logo=claude&logoColor=white)](#-claudeai--claude-desktop)
[![Cursor](https://img.shields.io/badge/Cursor-skill_+_rule-000000?style=flat-square&logo=cursor&logoColor=white)](#-every-other-agent)
[![Codex](https://img.shields.io/badge/Codex-skill-412991?style=flat-square&logo=openai&logoColor=white)](#-every-other-agent)
[![Gemini CLI](https://img.shields.io/badge/Gemini_CLI-extension-4285F4?style=flat-square&logo=googlegemini&logoColor=white)](#-every-other-agent)
[![Copilot](https://img.shields.io/badge/Copilot-instructions-24292F?style=flat-square&logo=githubcopilot&logoColor=white)](#-every-other-agent)
[![Windsurf](https://img.shields.io/badge/Windsurf-rule-0B9A8D?style=flat-square&logo=windsurf&logoColor=white)](#-every-other-agent)
[![Python](https://img.shields.io/badge/checker-stdlib_only-3776AB?style=flat-square&logo=python&logoColor=white)](skills/prose-polish/scripts/check_invariants.py)

### An agent skill that makes AI-drafted writing read like a person wrote it,<br>and **proves** it didn't change what the text claims.

[**Install**](#-install) · [**See it work**](#-see-it-work) · [**Why it exists**](#-why-it-exists) · [**How it works**](#%EF%B8%8F-how-it-works) · [**The checker**](#-the-checker)

</div>

<img src="assets/divider.svg" width="100%" height="6" alt="">

## 🎬 See it work

<div align="center">
<img src="assets/demo.svg" alt="Animated demo: AI patterns are highlighted and removed, protected claims stay, and the checker reports clean" width="92%">
</div>

<br>

Most "humanizers" make text sound better by quietly making it **say something else**. Here's the same paragraph run through a typical humanizer and through Prose Polish, checked by the same script:

<table>
<tr>
<th width="50%">😬 Typical humanizer</th>
<th width="50%">✨ Prose Polish</th>
</tr>
<tr>
<td>

> Adaptive scheduling cuts latency across 42 deployments: a 17% improvement (Okonkwo et al., 2019).

```diff
  numbers      DIFFERENCES
- dropped   '17.3%'
+ added     '17%'
  hedges       DIFFERENCES
- dropped   'in our sample'
- dropped   'may'
  claim rungs  DIFFERENCES
- dropped   '2-associated'
```
**Reads better. Says something the study never found.**

</td>
<td>

> The results suggest adaptive scheduling may be associated with reduced latency in our sample of 42 deployments: a 17.3% improvement (Okonkwo et al., 2019).

```diff
+ numbers      ok
+ citations    ok
+ hedges       ok
+ claim rungs  ok
+ glyphs       ok
+ CLEAN
```
**The fluff is gone. Every claim survives.**

</td>
</tr>
</table>

<img src="assets/divider.svg" width="100%" height="6" alt="">

## ✨ Features

<table>
<tr>
<td width="33%" valign="top">

### 🔍 31 patterns
Significance inflation, AI vocabulary, rule of three, negative parallelisms, em-dash overuse, throat-clearing, chatbot artifacts, generic conclusions, with before/after examples for each.

</td>
<td width="33%" valign="top">

### 🛡️ 7 integrity invariants
No dropped hedges, no claim-strength drift, no altered numbers, no orphaned citations, no fabricated experience, no glyph tricks.

</td>
<td width="33%" valign="top">

### 🧪 A real checker
A deterministic Python script diffs numbers, citations, hedges, claim rungs and glyphs between versions. Standard library only.

</td>
</tr>
<tr>
<td width="33%" valign="top">

### 🎚️ 3 registers
Scholarly, professional and conversational profiles decide which techniques are allowed, with targets per section: a Discussion gets variety, a Methods section stays uniform.

</td>
<td width="33%" valign="top">

### 🎙️ Voice calibration
Give it 2 or 3 samples of your own writing and it matches your rhythm, hedging habits, connectives and quirks. It warns you if the samples look AI-drafted.

</td>
<td width="33%" valign="top">

### 🔌 Works everywhere
Claude Code, Claude.ai, Cursor, Codex, Gemini CLI, Copilot, Windsurf, and any agent that reads `SKILL.md` or `AGENTS.md`.

</td>
</tr>
</table>

<img src="assets/divider.svg" width="100%" height="6" alt="">

## 📦 Install

### 🟠 Claude Code

```
/plugin marketplace add Rohtanza/prose-polish
/plugin install prose-polish@prose-polish
```

### 🟠 Claude.ai / Claude Desktop

Download **`prose-polish.zip`** from the [latest release](https://github.com/Rohtanza/prose-polish/releases/latest) and upload it under **Settings → Capabilities → Skills**.

### 🌈 Every other agent

One command installs it into every agent found on your machine (`~/.claude`, `~/.cursor`, `~/.codex`):

```bash
curl -fsSL https://raw.githubusercontent.com/Rohtanza/prose-polish/main/install.sh | bash
```

<details>
<summary><b>Pick agents, or install into one project</b></summary>

<br>

```bash
git clone https://github.com/Rohtanza/prose-polish && cd prose-polish
./install.sh claude cursor                 # user-level, only these
./install.sh --project ~/my-paper cursor   # project-level
./install.sh --project ~/my-paper all      # every supported agent
```

Piped from curl, pass agent names with `bash -s`: `curl ... | bash -s claude cursor`.

The [`skills` CLI](https://github.com/vercel-labs/skills) works too: `npx skills add Rohtanza/prose-polish`.

</details>

<details>
<summary><b>Where each agent gets it</b></summary>

<br>

| Agent | How it loads | Location |
|---|---|---|
| **Claude Code** | native skill / plugin | `~/.claude/skills/` or `.claude/skills/` |
| **Claude.ai / Desktop** | uploaded zip | Settings → Skills |
| **Cursor** | native skill + project rule | `~/.cursor/skills/`, `.cursor/rules/prose-polish.mdc` |
| **OpenAI Codex** | native skill | `~/.codex/skills/` |
| **Gemini CLI** | extension | `gemini extensions install https://github.com/Rohtanza/prose-polish` |
| **GitHub Copilot** | instructions file | `.github/instructions/prose-polish.instructions.md` |
| **Windsurf** | rule | `.windsurf/rules/prose-polish.md` |
| **Aider, OpenCode, Zed, Amp…** | `AGENTS.md` | `AGENTS.md` snippet |

Rule-based agents get a short rule pointing at a shared copy in `.agents/skills/prose-polish/`, so they still see the full instructions, references and checker.

</details>

## 💬 Use

Just ask. The skill triggers on things like *humanize*, *less AI*, *polish my writing*, *edit my paper*, *sounds robotic*.

```text
Polish this draft: [text]
Humanize this. It's for a journal, so keep every hedge intact.
Edit this for style. Here are two things I've written before, match my voice: [samples]
```

<img src="assets/divider.svg" width="100%" height="6" alt="">

## 🤔 Why it exists

Prose Polish came from merging two skills that disagreed with each other: a **humanizer** (28 patterns from Wikipedia's *Signs of AI writing*, plus detection theory around perplexity, burstiness, discourse scaffolding and cognitive markers) and an **academic research toolkit** whose own writing-quality reference says flatly: *"This is NOT a humanizer."*

The humanizer's advice works, and applied to anything with a claim in it, it does damage. "Express uncertainty", "have opinions", "let some mess in": run that over a research paper and you get prose that reads better and says something different. Hedges vanish. `Associated with` becomes `drives`. A citation slides one sentence during a restructure and now supports a claim its source never made. None of it looks like damage.

The academic toolkit had the antidote (a claim-strength ladder, protected hedging categories, a token-conservation checker) but declined to do any rewriting.

> [!IMPORTANT]
> **Prose Polish = the humanizer's diagnostic depth, bounded by the academic side's integrity invariants, with the guarantee made mechanical instead of aspirational.**

| | Humanizer | Academic toolkit | **Prose Polish** |
|---|:---:|:---:|:---:|
| Pattern catalog | 28 | flagged terms | **31 + discipline exceptions** |
| Registers | blog only | scholarly only | **3 profiles + per-section targets** |
| Claim preservation | ❌ | advisory ladder | ✅ **E1–E7, checked** |
| Verification | LLM self-audit | token script | ✅ **both gates, required** |
| Fabricated anecdotes | ⚠️ encouraged | n/a | 🚫 **prohibited** |
| Glyph tricks | n/a | detected | 🚫 **prohibited** |

<details>
<summary><b>Three things neither parent had</b></summary>

<br>

**Register profiles.** The humanizer's techniques assume a blog. Contractions, fragments, opening with *But*: fine in an essay, disqualifying in a methods section. Profiles gate which techniques are available, with per-section targets.

**The discipline exception.** `Robust` is a flagged AI word and also a term in statistics. `Paradigm shift` is Kuhn's. `Significant` in a results section means *p* below threshold and cannot be softened. A false positive here does more damage than the pattern.

**Mechanical verification.** The checker diffs numbers, citations, hedges, claim-strength rungs and glyphs between original and rewrite.

</details>

## ⚙️ How it works

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#7C3AED','primaryTextColor':'#ffffff','primaryBorderColor':'#4338CA','lineColor':'#A78BFA','fontFamily':'ui-sans-serif, system-ui'}}}%%
flowchart LR
    A[📖 Read &<br>classify register] --> B[🛡️ Inventory<br>invariants]
    B --> C[🎙️ Calibrate<br>voice]
    C --> D[🔍 Scan<br>31 patterns]
    D --> E[✍️ Rewrite]
    E --> F{Two gates}
    F -->|Gate 1| G[🕵️ Adversarial<br>self-audit]
    F -->|Gate 2| H[🧪 Invariant<br>checker]
    G --> I[✅ Revise &<br>deliver]
    H --> I
    classDef gate fill:#F43F5E,stroke:#BE123C,color:#fff
    classDef done fill:#10B981,stroke:#047857,color:#fff
    class F gate
    class I done
```

Rewrites address four dimensions: **vocabulary** (replace downward, not sideways), **rhythm** (vary sentence and paragraph length within the register's limits), **discourse** (connect ideas through content, not `Moreover`), and **voice** (recover the author's stance, never invent one). Documents over ~500 words are rewritten section by section so the text doesn't drift back toward the model's defaults.

## 🧪 The checker

```bash
python3 skills/prose-polish/scripts/check_invariants.py original.md revised.md
python3 skills/prose-polish/scripts/check_invariants.py original.md revised.md --strict   # exit 1 on findings
python3 skills/prose-polish/scripts/check_invariants.py original.md revised.md --json
```

| Checks | What it catches |
|---|---|
| 🔢 **numbers** | `17.3%` → `17%`, a dropped sample size |
| 📚 **citations** | `Smith (2020)` → `Smith (2021)`, a citation that moved or vanished |
| 🌫️ **hedges** | `may`, `in our sample`, `preliminary` quietly removed |
| 🪜 **claim rungs** | `associated with` → `causes` (rung 2 → rung 6) |
| 👻 **glyphs** | zero-width characters, Cyrillic homoglyphs |

- **Fold before split.** NFKC normalization and dash folding happen before tokenizing, so a fullwidth `４２` can't hide a changed value or raise a false alarm.
- **Advisory, not a gate.** A difference isn't automatically a defect; the author may have asked for it. The checker surfaces changes, the human judges. What it prevents is the *silent* version.

> [!WARNING]
> **Necessary, not sufficient.** Token conservation can't see negation, comparison direction, quantifier scope or paraphrase drift. Those need a reading pass. A clean run is never a fidelity guarantee.

## 🚫 What it won't do

> [!CAUTION]
> **Fabricate authorship.** No invented anecdotes, opinions or experiences. "That number surprised me" is the most effective humanizing trick there is, and it's a false statement about a real person published under their name.
>
> **Glyph tricks.** Zero-width characters and homoglyph swaps do nothing for a reader, break search and screen readers, and count as misconduct in exactly the places people reach for them.

If your own writing is getting false-flagged by a detector (common for non-native English writers and formulaic technical prose), this skill helps, and keeping draft history is the evidence that settles a dispute. If the goal is submitting machine-written work where that's prohibited, editing the prose doesn't change the authorship question.

<img src="assets/divider.svg" width="100%" height="6" alt="">

## 🗂️ Repository layout

```
prose-polish/
├── skills/prose-polish/               # the skill (portable, agent-neutral)
│   ├── SKILL.md                       # process, techniques, two gates, worked example
│   ├── references/
│   │   ├── integrity_invariants.md    # E1–E7: read first, every time
│   │   ├── register_profiles.md       # 3 registers, per-section targets
│   │   ├── patterns.md                # all 31 patterns, before/after
│   │   └── voice_calibration.md       # 6-dimension voice profile
│   └── scripts/check_invariants.py    # deterministic verification
├── .claude-plugin/                    # Claude Code plugin + marketplace
├── gemini-extension.json, GEMINI.md   # Gemini CLI extension
├── integrations/                      # Cursor, Windsurf, Copilot, AGENTS.md rules
├── install.sh                         # multi-agent installer
├── assets/                            # logo + animated SVGs (tools/make_assets.py)
├── tools/package.sh                   # builds the Claude.ai upload zip
└── tests/                             # checker smoke tests, run in CI
```

## 📚 Sources

Pattern catalog derived from [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) (WikiProject AI Cleanup). Claim-strength ladder, protected-hedging categories, token conservation and fold-before-split normalization come from academic writing-integrity practice.

<img src="assets/divider.svg" width="100%" height="6" alt="">

<div align="center">

<img src="assets/logo.svg" width="96" alt="Prose Polish logo">

### Made by **Muhammad Rehan** · [@Rohtanza](https://github.com/Rohtanza)

If Prose Polish saved a paper from saying something it didn't mean, a ⭐ helps others find it.

<sub>MIT License · <a href="LICENSE">LICENSE</a></sub>

</div>

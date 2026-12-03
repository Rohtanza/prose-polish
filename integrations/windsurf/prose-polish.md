---
trigger: model_decision
description: Polish or humanize prose (remove AI-writing patterns) without changing what it claims.
---

When the user asks to polish, humanize, de-AI, tighten, or rewrite prose, or says text sounds AI-written/robotic, use the Prose Polish skill.

1. Read `.agents/skills/prose-polish/SKILL.md` in full and follow its seven-step process.
2. Always read `.agents/skills/prose-polish/references/integrity_invariants.md` before editing. The rewrite must claim exactly what the original claimed: keep every number, citation, hedge, and claim-strength verb.
3. Load the other reference files (`patterns.md`, `register_profiles.md`, `voice_calibration.md`) at the steps SKILL.md names.
4. Before delivering, save original and rewrite to temp files and run:
   `python3 .agents/skills/prose-polish/scripts/check_invariants.py original.md revised.md`
   Report every finding. Never fabricate anecdotes or opinions, and never use zero-width or homoglyph characters.

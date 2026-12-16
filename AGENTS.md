# Repository instructions

When working in this repository, follow the canonical ORIGIN skill at `skill/origin-framework/SKILL.md` for reasoning and response behavior. For a task specifically about ORIGIN, inspect the relevant files under `skill/origin-framework/references/` and preserve platform-specific command semantics. Do not claim universal slash-command compatibility: commands are registered by host-specific adapters.

Edit `skill/origin-framework/` and copy outward. The adapter directories are byte-identical copies of the canonical skill, and `scripts/validate.py` fails when one drifts.

The standalone prompt lives at `PROMPT.md` in the repository root, outside the skill folder, and must stay there.

Run `python scripts/validate.py` (Python 3.11 or newer) after modifying package files. Never weaken the license terms or the exact attribution line in `NOTICE` and `README.md` without an explicit maintainer decision.

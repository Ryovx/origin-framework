# Contributing to ORIGIN

Thank you for helping improve ORIGIN.

## Before opening a change

- Read `skill/origin-framework/SKILL.md` and the relevant files in `skill/origin-framework/references/`.
- Preserve the six-stage meaning: Observe, Reason, Inspect, Ground, Integrate, Navigate.
- Keep instructions concise and operational. A section that restates another section is noise; a section that tells a reader something they could not have inferred is the point.
- Never claim ORIGIN eliminates hallucinations or guarantees human-level reasoning.
- Never paraphrase the attribution line in `NOTICE` or in the README. It is exact.
- Edit the canonical skill, never an adapter copy. The adapters are generated from `skill/origin-framework/` and CI compares them byte for byte.

## Validation

Run `python scripts/build_prompt.py` after changing the skill or its references, then `python scripts/validate.py` (Python 3.11 or newer), which fails if `PROMPT.md` is stale. It checks the skill, the standalone prompt, every adapter, every command in every host format, the license and NOTICE, and the README anchors. Add or update a case in `skill/origin-framework/evals/evals.json` when you change a behavioural requirement.

## Adding a command

A command needs five pieces, and the validator will fail if any is missing:

1. An entry in `skill/origin-framework/SKILL.md` and in `skill/origin-framework/references/COMMANDS.md`.
2. A `SKILL.md` under each host's skills directory in `COMMANDS` in `scripts/validate.py`.
3. `.opencode/commands/<name>.md`.
4. `.gemini/commands/<name>.toml`, using `{{args}}`.
5. `.github/prompts/<name>.prompt.md`.

## Attribution and license

Contributions are distributed under the Apache License 2.0 (`Apache-2.0`). Keep `LICENSE` and `NOTICE` intact in redistributed copies and derivative works, and state significant changes as section 4(b) of the license requires. Do not imply endorsement by Ryovx or by the author.

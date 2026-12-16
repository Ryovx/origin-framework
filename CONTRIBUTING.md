# Contributing to ORIGIN

## Before opening a change

- Read `skill/SKILL.md` and the relevant files in `skill/references/`.
- Preserve the six stages: Observe, Reason, Inspect, Ground, Integrate, Navigate.
- Keep instructions operational. A section that restates another section is noise.
- Never claim ORIGIN eliminates hallucinations or guarantees correct reasoning.
- Never paraphrase the attribution line in `NOTICE` or in the README. It is exact.
- Edit `skill/`, never an adapter copy. The adapters are generated from it and CI compares them byte for byte.

## Validation

Run `python scripts/build_prompt.py`, then `python scripts/validate.py` (Python 3.11 or newer). The validator fails if `PROMPT.md` is stale, if an adapter has drifted, if a path named in the documentation does not exist, or if a README link does not resolve. Add or update a case in `skill/evals/evals.json` when you change a behavioural requirement.

## Adding a command

A command needs five pieces, and the validator fails if any is missing:

1. An entry in `skill/SKILL.md` and in `skill/references/COMMANDS.md`.
2. A `SKILL.md` under each host's skills directory listed in `SKILL_HOSTS` in `scripts/validate.py`.
3. `skill/.opencode/commands/<name>.md`.
4. `skill/.gemini/commands/<name>.toml`, using `{{args}}`.
5. `.github/prompts/<name>.prompt.md`.

## Attribution and license

Contributions are distributed under the Apache License 2.0 (`Apache-2.0`). Keep `LICENSE` and `NOTICE` intact in redistributed copies and derivative works, and state significant changes as section 4(b) of the license requires. Do not imply endorsement by Ryovx or by the author.

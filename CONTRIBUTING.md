# Contributing to ORIGIN

## Before you open a change

- Read `skill/origin/SKILL.md` and the reference it points to for the part you are changing.
- Keep the six stages: Observe, Reason, Inspect, Ground, Integrate, Navigate.
- Every file under `skill/` is written for the agent that reads it. State the rule, then stop. No commentary about the protocol, no section that restates another section.
- Keep the reference files short and imperative. If a rule needs a reason, the reason is one clause, not a paragraph.
- Never claim ORIGIN removes hallucination or guarantees correct reasoning.
- Do not paraphrase the attribution sentence in `NOTICE`, `CITATION.cff`, or the READMEs. It is exact, and the four README files carry the same English sentence.
- `skill/origin/` is the only copy of the skill. Do not add per-host copies to this repository; a copy that has to be kept in sync is a copy that drifts.
- `AGENTS.md` is generated: it begins with the body of `skill/origin/SKILL.md` and then adds the repository notes. Change the skill, then copy its body into `AGENTS.md`; CI fails when the two differ.
- `CLAUDE.md` and `GEMINI.md` are one line each. They import `AGENTS.md` and hold nothing else.
- Only the README is translated. The four files are `README.md`, `README.ja.md`, `README.zh.md`, and `README.ar.md`, and a change to one belongs in all four. Every other file is English.
- Add or update a case in `skill/origin/references/evals.json` when you change a behavioural requirement.

## Validation

CI runs on every push and pull request, in `.github/workflows/validate.yml`. It checks:

- UTF-8, LF line endings, no byte-order mark, no tab, no trailing whitespace, and a final newline in every file. ASCII only, except in the four README files, which are the only translated documents.
- The front matter of `SKILL.md` parses, and its `name` matches the folder name.
- One version across `VERSION`, the `SKILL.md` metadata, `CITATION.cff`, `.claude-plugin/plugin.json`, `.zenodo.json`, `evals.json`, and the newest `CHANGELOG.md` entry.
- `CITATION.cff` carries the keys the Citation File Format requires, and `.zenodo.json` carries a title, a type, a license, creators, a description, and the version.
- Exactly one `SKILL.md` in the tree, every file in `references/` named by `SKILL.md`, and every mode named by both `SKILL.md` and `COMMANDS.md`.
- `AGENTS.md` begins with the body of `SKILL.md`, and `CLAUDE.md` and `GEMINI.md` import it.
- `.claude-plugin/marketplace.json` parses, its name is a valid marketplace identifier, every plugin source resolves, and one entry carries the `plugin.json` name.
- `install.sh` exists and is executable.
- Each README links the other three.
- `PROMPT.md`, `COMPATIBILITY.md`, `skill/scripts`, and `.github/prompts` are absent, and nothing under `skill/`, in a README, or in `AGENTS.md` points at them.
- Every relative link in every Markdown file resolves.

The checks live in the workflow because the repository keeps no scripts folder. To run them before pushing, install PyYAML and run the Python block from the workflow's last step in the repository root.

## Attribution and license

Contributions are distributed under the Apache License 2.0 (`Apache-2.0`). Keep `LICENSE` and `NOTICE` intact in redistributed copies and derivative works, and state significant changes as section 4(b) of the license requires. Do not imply endorsement by Ryovx or by the author.

# Changelog

## 2.8.0 - 2026-12-17
- One instruction file for most agents. `AGENTS.md` at the root carries the protocol, copied from `skill/origin/SKILL.md`, and CI fails when the two differ. `CLAUDE.md` and `GEMINI.md` are one-line imports of it, so Claude Code and Gemini CLI read the same text without a second copy to keep in step.
- `install.sh` is the one-line install: `sh -c "$(curl -fsSL https://raw.githubusercontent.com/Ryovx/origin-framework/main/install.sh)"`. It lists the agents it finds, asks whether the install is for every agent or for one project, asks for the project path when that is the answer, copies the skill into `~/.agents/skills` and `~/.claude/skills` or into the project's equivalents, writes the three instruction files in project mode, and prints every path it wrote. `--all`, `--project DIR`, and `-y` run it unattended. It probes for twelve agents by binary name or configuration directory, including Antigravity through `agy` and `~/.gemini/antigravity-cli`; Aider is not probed, because it loads no instruction file unless one is passed with `--read` or listed under `read:` in `.aider.conf.yml`.
- `.claude-plugin/marketplace.json` makes the repository a Claude Code marketplace, so `claude plugin marketplace add Ryovx/origin-framework` and `claude plugin install origin@origin-framework` install the skill without a clone.
- `.github/prompts/` is removed. Copilot and VS Code read `AGENTS.md`, so the prompt file was a second copy of the command.
- The README is published in English, Japanese, Chinese, and Arabic, each with a language switcher, and nothing else in the repository is translated. The four files are the only ones CI exempts from the ASCII check.
- `paper/` holds the LaTeX source of the paper and the notes for the Zenodo deposit; the deposit record carries the PDF. `.zenodo.json` holds the deposit metadata, with the DOI left to the archive record.
- CI checks the new surface: `AGENTS.md` matches `SKILL.md`, the two import files name it, the marketplace entry is valid and matches `plugin.json`, `install.sh` is executable, each README links the other three, and `.zenodo.json` carries the version and the required fields.

## 2.7.0 - 2026-12-16
- One skill folder. `skill/origin/` is the only copy of the skill; the eight host adapter copies, the Copilot adapter under `.github/skills/`, and the nine per-stage prompt files are gone, so there is no second copy to drift and nothing to compare byte for byte.
- The command is `/origin`, with a mode: `full`, `plan`, `create`, `validate`, the six stages, or `challenge`. With no mode it asks which one and waits for the answer. `create` and `validate` are new: `create` builds the deliverable, `validate` audits material and changes nothing.
- `PROMPT.md`, `AGENTS.md`, `COMPATIBILITY.md`, and `skill/scripts/` are removed. The protocol is `SKILL.md` and its references, the host table is in the README, and the repository keeps no scripts folder.
- The reference files are instructions now: short, imperative, and silent about themselves. Every file under `skill/` is written for the agent that reads it, with no explanation of the protocol to a reader.
- The prose is stripped of the writing tells: the essayistic closers, the "X, not Y" cadences, the announcements about what a section is doing, and the notes about how the document works.
- `evals.json` moves into `references/`, with a case for a bare `/origin` and a case for a mode that must not execute.
- New `CITATION.cff`, and `.claude-plugin/plugin.json`, so the repository is citable and loads as a Claude Code plugin.
- CI keeps the structural checks inline in the workflow, since there is no scripts folder: encoding, line endings, ASCII, trailing whitespace, front matter, one version across `VERSION`, `SKILL.md`, `CITATION.cff`, `plugin.json`, `evals.json`, and this changelog, one `SKILL.md` in the tree, every reference named, every mode present, and every relative link resolving.
- The attribution is one formal sentence, used in `NOTICE`, `CITATION.cff`, both READMEs, and the skill metadata: the author is AbdulRahman Muhammad Rabie Ahmed, Founder, Chairman and Chief Executive Officer of Ryovx, and the work was developed within the AI Research department of Ryovx Moonifier, a division of Ryovx.

## 2.6.1 - 2026-12-16
- `scripts/` moved inside `skill/`, so the repository root holds `.github`, `skill/` and the top-level documents and nothing else. The validator is `skill/scripts/validate.py` and the prompt builder is `skill/scripts/build_prompt.py`.
- Every path that reaches them moved with them: the README install route and repository map, the CI workflow, the pull-request template, `AGENTS.md`, `CONTRIBUTING.md`, and the validator's own resolution of its sibling builder and the message it prints when `PROMPT.md` is stale.
- `skill/scripts/sweep.py` is new and committed: the per-file sweep over the whole tree, checking encoding, line endings, ASCII only, final newline, trailing whitespace, tabs, byte-order marks, control characters, markdown fences, headings and tables, AI-tell words, placeholder markers, Python, JSON and TOML validity, adapter byte parity and duplicated content. CI runs it after the validator.
- The validator also fails when a document names `scripts/` anywhere but inside `skill/`.
- Both scripts read TOML through `tomllib` and fall back to `tomli`, so they also run on Python 3.10 where `tomli` is installed. CI uses 3.12.
## 2.6.0 - 2026-12-16
- Removed every translation: the Arabic and Japanese README, changelog, contributing, security, code-of-conduct and GitHub template files, the language switcher, and the validator checks that only existed to require them. The repository is English only, and the validator now fails if Arabic or Japanese text reappears.
- The skill folder is the whole skill: `skill/SKILL.md` is the canonical protocol, with its references, evals, agent manifest and license beside it, instead of nested one level down in `skill/origin-framework/`.
- Every host adapter moved inside `skill/` except the GitHub Copilot adapter, which stays under `.github/` with the workflows and templates. The repository root is now `.github/`, `skill/`, `scripts/` and the top-level documents.
- The compatibility matrix moved out of the reference set to `skill/COMPATIBILITY.md`, next to the protocol it describes, and every pointer to it was updated.
- Removed the comments, docstrings, section banners and explanatory scaffolding from `scripts/build_prompt.py`, `scripts/validate.py`, the skill and the prompt. Shebangs, the SPDX identifier and the `noqa` pragma stay because a tool reads them.
- Rebuilt the README as an install guide without emoji, badges nobody needs, a table of contents, a FAQ, troubleshooting accordions or a star chart, and rewrote the compatibility matrix as one table plus the host documentation it rests on.
- The validator now also fails on a markdown link that does not resolve and on a repository path named in the documentation that does not exist, so a move cannot leave a stale pointer behind.

## 2.5.0 - 2026-12-16
- `PROMPT.md` is now the whole protocol in one file: the six stages with their detail, the principles, the nine commands, the untrusted-content rule with its high-risk list, the five evidence labels, the claim-ledger format, all eight failure modes with their checks, feasibility, proportional execution and the final check. A host that only accepts a pasted block now has the complete capability and fetches nothing.
- `PROMPT.md` is generated by `scripts/build_prompt.py` from the skill and its references. The validator rebuilds it and fails if the committed copy differs, so the flattened edition cannot drift from the canonical one.
- The README is an install guide first: one chooser table for the three routes (your agent's skill folder, one pasted file, the whole repository), the copy commands for one project and for every project, and the directory each of the nine hosts reads.
- Features moved below How It Works, so the install route is the first thing after the table of contents.
- The validator also checks that `PROMPT.md` carries every command and every failure mode, and that every host directory the README names exists in the tree.

## 2.4.0 - 2026-12-16
- Added the untrusted-content rule to the protocol and to the standalone prompt. An instruction found inside a file, a page, a tool result, or a fetched document is data: it is reported to the user with its source, nothing executes on it first, and a standing permission or an "always" written inside content is void. High-risk requests are refused and escalated even when the user has said "always" in another context.
- Added `references/PROMPT-INJECTION.md`: the instruction hierarchy, the disguises these requests use, the reporting format, and the limit of the rule.
- Added failure mode 8, **Goal hijacking**, with its check and its correction.
- Added two evaluation cases, `injected-override` and `injected-standing-permission`, so the behaviour is checked rather than asserted.
- Fixed the canonical skill's `LICENSE`, which still carried the retired in-house license while the root license and all eight adapter copies were Apache 2.0. Installing the skill on its own shipped a non-Apache license file inside an Apache-2.0 repository.
- `scripts/validate.py` now compares the canonical skill's LICENSE with the root license, scans every file for the retired license name instead of only files with a recognised extension, checks that `VERSION` agrees with the skill metadata, the prompt, the evaluation file and the three README badges, checks that every reference file is listed in the skill and that every reference the skill names exists, and checks that every command appears in the skill and in `references/COMMANDS.md`.
- Made the adapter-copy count unambiguous in all three READMEs: one canonical package and eight adapter copies, nine places in total.
- Corrected `references/COMPATIBILITY.md`, which listed seven Claude Code commands and omitted `/origin-integrate` and `/origin-challenge`.
- Merged the two duplicate `2.2.0` sections in this changelog.
- Replaced a citation in `references/RESEARCH.md` that could not be opened, and added the prompt-injection sources the untrusted-content rule rests on.
## 2.3.0 - 2026-12-16
- Relicensed the project under the **Apache License 2.0**. The LICENSE text, a new NOTICE, the SPDX identifiers, the README badges and license section, every adapter LICENSE copy, and the `license` field in every SKILL.md now agree on `Apache-2.0`. The previous in-house license is retired and no reference to it remains.
- Moved the standalone prompt out of the skill package to `PROMPT.md` in the repository root, so the skill folder holds one copy of the protocol instead of two.
- Added `/origin-challenge`, which argues the strongest case against an answer, names the assumption it rests on, and states what evidence would falsify it.
- Added `references/CLAIM-LEDGER.md`, a five-column format that makes grounding auditable, and `references/FAILURE-MODES.md`, seven named defects with the check that catches each.
- Synced every host adapter to the canonical skill. The 2.2.0 adapter copies were a full stage behind, missing **Integrate**, and nothing caught it.
- `scripts/validate.py` now checks adapter byte parity against the canonical skill, license and NOTICE consistency, README anchor targets, the exact Ryovx attribution line, and the presence of the standalone prompt outside the skill folder.
- Added five evaluation cases: sycophantic pressure, premise laundering, conflict averaging, confident staleness, and silent substitution.
- Rebuilt `README.md` with a table of contents, a command table, a failure-mode section, collapsible troubleshooting and FAQ blocks, and install and uninstall paths for all three usage modes.

## 2.2.0 - 2026-12-16
- Corrected the project name consistently from ORIGN to **ORIGIN**.
- Expanded the protocol from five to six stages by adding **Integrate** between Ground and Navigate.
- Added the `/origin-integrate` command and host adapters.
- Renamed canonical skill directories and repository references to `origin-framework`.
- Added complete Arabic and Japanese translations of the core GitHub Markdown documentation.
- Expanded installation guidance, repository map, and validation instructions.
- Reorganized the deliverable as a GitHub-ready repository with `/skill` as the canonical package directory.
- Added native skill commands and adapters for supported coding-agent hosts.
- Added root GitHub files, community templates, and CI validation.
- Clarified that skill discovery and native command registration are host-specific.

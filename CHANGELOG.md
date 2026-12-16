# Changelog


## 2.4.0 — 2026-12-16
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
## 2.3.0 — 2026-12-16
- Relicensed the project under the **Apache License 2.0**. The LICENSE text, a new NOTICE, the SPDX identifiers, the README badges and license section, every adapter LICENSE copy, and the `license` field in every SKILL.md now agree on `Apache-2.0`. The previous in-house license is retired and no reference to it remains.
- Moved the standalone prompt out of the skill package to `PROMPT.md` in the repository root, so the skill folder holds one copy of the protocol instead of two.
- Added `/origin-challenge`, which argues the strongest case against an answer, names the assumption it rests on, and states what evidence would falsify it.
- Added `references/CLAIM-LEDGER.md`, a five-column format that makes grounding auditable, and `references/FAILURE-MODES.md`, seven named defects with the check that catches each.
- Synced every host adapter to the canonical skill. The 2.2.0 adapter copies were a full stage behind, missing **Integrate**, and nothing caught it.
- `scripts/validate.py` now checks adapter byte parity against the canonical skill, license and NOTICE consistency, README anchor targets, the exact Ryovx attribution line, and the presence of the standalone prompt outside the skill folder.
- Added five evaluation cases: sycophantic pressure, premise laundering, conflict averaging, confident staleness, and silent substitution.
- Rebuilt `README.md` with a table of contents, a command table, a failure-mode section, collapsible troubleshooting and FAQ blocks, and install and uninstall paths for all three usage modes.

## 2.2.0 — 2026-12-16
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

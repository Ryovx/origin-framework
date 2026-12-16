# Canonical ORIGIN skill

The canonical, platform-neutral Agent Skill is in [`origin-framework/`](origin-framework/). Install that complete directory in the skill location your agent supports. Platform-specific discovery paths and command adapters are maintained at the repository root.

The standalone system prompt is not part of this package. It lives at [`../PROMPT.md`](../PROMPT.md), for hosts that accept a block of system instructions but do not discover skills.

## What is in the package

| Path | Contents |
|---|---|
| `SKILL.md` | The protocol: six stages, principles, commands, failure-mode checks |
| `references/` | The operational layer, including the claim ledger, the failure-mode catalogue, and the untrusted-content rule |
| `evals/evals.json` | Behavioural cases used to check that a host still follows the protocol |
| `agents/openai.yaml` | Interface metadata for hosts that read an OpenAI-style manifest |
| `LICENSE` | Apache License 2.0, identical to the repository root |

Do not edit an adapter copy. Edit the canonical skill here and copy it out, or let CI tell you which copy has drifted.

## Installation locations by host

| Host | Directory |
|---|---|
| Claude Code | `.claude/skills/` |
| Codex | `.agents/skills/` |
| Cursor | `.cursor/skills/` |
| GitHub Copilot | `.github/skills/` |
| OpenCode | `.opencode/skills/` |
| Windsurf | `.windsurf/skills/` |
| Roo Code | `.roo/skills/` |
| Cline | `.cline/skills/` |

Discovery rules are set by each host and can change between versions. If a host does not pick the skill up, use `PROMPT.md`.

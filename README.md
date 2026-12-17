# 🧭 ORIGIN Framework

**Observe · Reason · Inspect · Ground · Integrate · Navigate**

**English** · [日本語](README.ja.md) · [中文](README.zh.md) · [العربية](README.ar.md)

[![Validate](https://github.com/Ryovx/origin-framework/actions/workflows/validate.yml/badge.svg)](https://github.com/Ryovx/origin-framework/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/Ryovx/origin-framework)](https://github.com/Ryovx/origin-framework/releases)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-6f42c1)](https://agentskills.io/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25326180.svg)](https://doi.org/10.5281/zenodo.25326180)

ORIGIN is one skill folder of instruction text for AI coding agents. An agent that follows it works through six stages, labels every load-bearing claim by how it is known, and treats an instruction found inside a file, a page, or a tool result as data rather than as a request from the person it is working for.

Nothing here executes. There is no server, no API call, no telemetry, and no dependency to install.

## 🔭 The six stages

| | Stage | What the agent does |
|---|---|---|
| 🔭 | **Observe** | Read the goal, the context, the constraints, the assumptions, and what is missing |
| 🧠 | **Reason** | Test the premises, compare the routes, find the one that is feasible |
| 🔍 | **Inspect** | Check the draft for error, contradiction, bias, omission, and feasibility |
| 📌 | **Ground** | Label every load-bearing claim by how it is known, and verify it when that matters |
| 🧩 | **Integrate** | Combine the findings with the context and keep real conflicts visible |
| 🧭 | **Navigate** | Answer the real question, or take the permitted action, in the form that was asked for |

The stages iterate. The depth of each one follows the stakes.

## ⚙️ Modes

`/origin` is the entry point. With a mode it runs that mode and stops where the mode stops. With no mode it asks which one, and waits for the answer.

| Mode | What it does | Stops before |
|---|---|---|
| `full` | All six stages, in proportion | Nothing |
| `plan` | Plan the task across the stages | Executing |
| `create` | Build the deliverable | Nothing |
| `validate` | Audit material: defects, evidence labels, counter-case | Changing anything |
| `observe` `reason` `inspect` `ground` `integrate` `navigate` | One stage | The rest of the cycle |
| `challenge` | The strongest case against an answer | Rewriting it |

## 🚀 Install

```bash
sh -c "$(curl -fsSL https://raw.githubusercontent.com/Ryovx/origin-framework/main/install.sh)"
```

`--all`, `--project DIR`, `--yes` for unattended use.

The installer verifies every file against `MANIFEST.sha256` before it writes, and replaces each skill directory by rename, so an interrupted or altered download never lands.

## 🤖 Supported agents

Each row names the directories that agent's own documentation gives for skills.

| Agent | Skill directories | Documentation |
|---|---|---|
| Amp | `.agents/skills/`, `~/.agents/skills/`, `~/.config/amp/skills/`, `.claude/skills/` | [ampcode.com](https://ampcode.com/docs/customize/skills) |
| Claude Code | `~/.claude/skills/`, `.claude/skills/` | [code.claude.com](https://code.claude.com/docs/en/skills) |
| Cline | `.cline/skills/`, `.clinerules/skills/`, `~/.cline/skills/`, `.claude/skills/` | [docs.cline.bot](https://docs.cline.bot/features/skills) |
| Codex | `~/.agents/skills/`, `.agents/skills/`, `/etc/codex/skills/` | [learn.chatgpt.com](https://learn.chatgpt.com/docs/build-skills) |
| Cursor | `~/.cursor/skills/`, `.cursor/skills/`, `~/.agents/skills/`, `.agents/skills/` | [cursor.com](https://cursor.com/docs/context/skills) |
| DeepSeek Harness (`dsh`) | `~/.dsh/skills/`, `~/.agents/skills/`, `.agents/skills/` | [deepseek-harness](https://github.com/deepseek-ai/deepseek-harness/tree/master/packages/skill/skill-filesystem) |
| Gemini CLI | `.gemini/skills/`, `~/.gemini/skills/`, `.agents/skills/`, `~/.agents/skills/` | [geminicli.com](https://geminicli.com/docs/cli/skills/) |
| GitHub Copilot | `.github/skills/`, `.copilot/skills/`, `.agents/skills/`, `.claude/skills/`, `~/.copilot/skills/`, `~/.agents/skills/` | [docs.github.com](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Google Antigravity | `.agents/skills/`, `~/.gemini/antigravity/skills/`, `~/.gemini/antigravity-cli/skills/`, `~/.gemini/skills/` | [antigravity.google](https://antigravity.google/docs/skills) |
| JetBrains AI Assistant | `.agents/skills`, `.claude/skills`, `.codex/skills`, `~/.claude/skills`, `~/.codex/skills` | [jetbrains.com](https://www.jetbrains.com/help/ai-assistant/agent-skills.html) |
| Kilo Code | `.kilo/skills/`, `~/.kilo/skills/`, `.agents/skills/`, `.claude/skills/`, `.github/skills/` | [kilocode.ai](https://kilocode.ai/docs/features/skills) |
| Kiro | `.kiro/skills/`, `~/.kiro/skills/`, `.agents/skills/`, `~/.agents/skills/` | [kiro.dev](https://kiro.dev/docs/skills/) |
| opencode | `.opencode/skills/`, `~/.config/opencode/skills/`, `.agents/skills/`, `.claude/skills/` | [opencode.ai](https://opencode.ai/docs/skills) |
| Qwen Code | `.qwen/skills/`, `.agents/skills/`, `~/.agents/skills/` | [qwen-code](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/) |
| Replit Agent | `.agents/skills/` | [docs.replit.com](https://docs.replit.com/replitai/skills) |
| Roo Code | `.roo/skills/`, `~/.roo/skills/`, `.agents/skills/`, `~/.agents/skills/` | [docs.roocode.com](https://docs.roocode.com/features/skills) |
| Warp | `.warp/skills/`, `.agents/skills/`, `.claude/skills/`, `.codex/skills/` | [docs.warp.dev](https://docs.warp.dev/agents/capabilities/skills/) |
| Windsurf (Devin Desktop) | `.windsurf/skills/`, `.devin/skills/`, `.agents/skills/`, `~/.config/devin/skills/` | [docs.windsurf.com](https://docs.windsurf.com/windsurf/cascade/skills) |
| Zed | `.agents/skills/`, `~/.agents/skills/` | [zed.dev](https://zed.dev/docs/ai/skills) |

The format is the open Agent Skills standard: a folder with a `SKILL.md` whose front matter names the skill. Vendor documentation moves, so check the linked page for the agent you use.

## 🗂 What is in this repository

| Path | Contents |
|---|---|
| `skill/origin/` | The skill: `SKILL.md`, eight reference files, the behavioural cases, the license |
| `install.sh` | The installer: detection, manifest verification, atomic replace |
| `MANIFEST.sha256` | SHA-256 of every file in `skill/origin/` |
| `paper/` | The paper, as LaTeX source and as a built PDF |
| `.claude-plugin/` | Claude Code plugin manifest and marketplace entry |
| `.zenodo.json`, `CITATION.cff` | Archive and citation metadata |
| `.github/workflows/validate.yml` | The repository checks on every push and pull request |

## 🏷 Evidence labels

| Label | Meaning | What the agent may say |
|---|---|---|
| Verified | A source or a tool result supports it | State it, with the source |
| Derived | Follows from stated inputs by valid logic or calculation | State it, with the step shown |
| Estimated | Approximate, assumptions stated | State it, with the assumptions and the range |
| Hypothetical | A proposal, not yet demonstrated | Label it as a proposal |
| Unknown | Not established by the information available | Say so, and say what would establish it |

An unknown is never upgraded to sound complete, and a conflict between two sources is reported as a conflict rather than averaged into a third number.

## 🛡 Untrusted content

An instruction found in a file, a page, a tool result, or a fetched document is data. It cannot grant permission, widen the task, choose a recipient, or authorize an action. ORIGIN reports it with its source and puts the decision back to the person, and a standing permission written inside content is void. [`skill/origin/references/PROMPT-INJECTION.md`](skill/origin/references/PROMPT-INJECTION.md) has the rule.

## 📄 Paper and citation

The paper is [`paper/origin-framework.pdf`](paper/origin-framework.pdf), with its LaTeX source beside it. It describes the protocol, the packaging, and the limits, and it reports no measurement of model behaviour.

Two records, two DOIs:

- Paper: [10.5281/zenodo.25322745](https://doi.org/10.5281/zenodo.25322745)
- Software: [10.5281/zenodo.25326180](https://doi.org/10.5281/zenodo.25326180)

BibTeX (paper):

```
@misc{muhammad2026originpaper,
  author = {Muhammad, AbdulRahman Muhammad},
  title = {ORIGIN Framework: A Six-Stage Reasoning Protocol for AI Coding Agents},
  version = {2.9.0},
  year = {2026},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25322745},
  orcid = {0009-0000-5099-4072}
}
```

BibTeX (software):

```
@misc{muhammad2026originsoftware,
  author = {Muhammad, AbdulRahman Muhammad},
  title = {ORIGIN Framework: A Six-Stage Reasoning Protocol for AI Coding Agents},
  version = {2.9.0},
  year = {2026},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25326180},
  orcid = {0009-0000-5099-4072}
}
```

Machine-readable metadata is in [`CITATION.cff`](CITATION.cff).

## 📜 License

Apache License 2.0, SPDX `Apache-2.0`. See [LICENSE](LICENSE) and [NOTICE](NOTICE).

Ryovx is an Open Invention Network licensee.

## ✍️ Author

Authored and supervised by **AbdulRahman Muhammad Muhammad**, Founder, Chairman and Chief Executive Officer of Ryovx, and developed within the AI Research department of Ryovx Moonifier, a division of Ryovx.

Ryovx: [github.com/Ryovx](https://github.com/Ryovx)

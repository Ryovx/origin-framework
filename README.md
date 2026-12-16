# 🧭 ORIGIN Framework

**Observe · Reason · Inspect · Ground · Integrate · Navigate**

**English** · [日本語](README.ja.md) · [中文](README.zh.md) · [العربية](README.ar.md)

[![Validate](https://github.com/Ryovx/origin-framework/actions/workflows/validate.yml/badge.svg)](https://github.com/Ryovx/origin-framework/actions/workflows/validate.yml)
[![Version](https://img.shields.io/badge/version-2.8.0-6f42c1)](VERSION)
[![License](https://img.shields.io/badge/license-Apache--2.0-000000)](LICENSE)
[![Agents](https://img.shields.io/badge/agents-12-2f81f7)](#-supported-agents)
[![Install](https://img.shields.io/badge/install-one%20line-2ea44f)](#-install)

ORIGIN is a set of instructions for AI coding agents. An agent that follows it works through six stages, labels each claim by how it knows it, and treats an instruction found inside a file or a page as data rather than as a request from the person it is working for.

It is text. One skill folder and three instruction files. Nothing runs: no server, no API call, no telemetry, no dependency to install.

## 📦 What is in this repository

| Path | What it is |
|---|---|
| `skill/origin/` | The skill: `SKILL.md`, eight reference files, the behavioural cases, and the license |
| `AGENTS.md` | The same protocol as one instruction file, read by most coding agents |
| `CLAUDE.md` | One line: an import of `AGENTS.md`, for Claude Code |
| `GEMINI.md` | The same import, for Gemini CLI |
| `install.sh` | The one-line installer |
| `.claude-plugin/` | Claude Code plugin manifest and marketplace entry |
| `paper/` | The paper, and the notes for the deposit |
| `.zenodo.json` | Archive metadata for Zenodo |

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

What the line does, in order:

1. Looks for the coding agents installed on this machine, and prints the ones it found.
2. Asks whether to install for every agent or for one project.
3. If the answer is one project, asks for its path. The default is your home directory.
4. Copies the skill into the directories those agents read. For a project it also writes `AGENTS.md`, `CLAUDE.md`, and `GEMINI.md` into the project root.
5. Prints every path it wrote, and how to start.

The `sh -c "$(curl ...)"` form is deliberate. With `curl ... | sh` the script reads its questions from the pipe, so the answers never arrive; this form leaves the terminal in place. Unattended installs take `--all`, `--project DIR`, or `-y`.

Nothing is written outside the skill directories and, in project mode, the project you named. A file that already exists is left unchanged and reported as skipped.

### Claude Code plugin

```bash
claude plugin marketplace add Ryovx/origin-framework
claude plugin install origin@origin-framework
```

The marketplace entry is `.claude-plugin/marketplace.json`; the plugin manifest is `.claude-plugin/plugin.json`.

### Manual install

```bash
git clone https://github.com/Ryovx/origin-framework.git
mkdir -p ~/.agents/skills ~/.claude/skills
cp -R origin-framework/skill/origin ~/.agents/skills/origin
cp -R origin-framework/skill/origin ~/.claude/skills/origin
```

For one project, use `<project>/.agents/skills/origin` and `<project>/.claude/skills/origin`, and copy `AGENTS.md`, `CLAUDE.md`, and `GEMINI.md` to the project root. Keep the folder name `origin`: the folder name is the command name.

## 🤖 Supported agents

One instruction file covers most agents, because the file they read is the same. Each row states the file that agent's own documentation names.

| Agent | Reads | Where |
|---|---|---|
| Claude Code | `CLAUDE.md`, which imports `AGENTS.md` | Project root |
| Codex | `AGENTS.md` | Project root, and `~/.codex/AGENTS.md` |
| Cursor | `AGENTS.md` | Project root and subdirectories |
| GitHub Copilot | `AGENTS.md` | Anywhere in the repository |
| Gemini CLI | `GEMINI.md`, which imports `AGENTS.md` | Project root |
| Antigravity | `AGENTS.md` | Project root |
| Windsurf (Devin Desktop) | `AGENTS.md` | Project root |
| Cline | `AGENTS.md` | Project root, and `~/.agents/AGENTS.md` |
| Zed | `AGENTS.md` | Project root, when no earlier file in its list is present |
| Amp | `AGENTS.md` | Working directory and its parents |
| opencode | `AGENTS.md` | Project root |
| goose | `AGENTS.md` | Project root, and `~/.config/goose/` |

The [AGENTS.md](https://agents.md/) format is stewarded by the Agentic AI Foundation; its site lists further tools that read it, including Kiro, Junie, Jules, Factory, and Roo Code. Vendor documentation changes, so check yours.

The same skill folder also works through the skills directories, which need no instruction file:

| Directory | Documented by |
|---|---|
| `.agents/skills/` and `~/.agents/skills/` | Codex, Cursor, Gemini CLI, Antigravity, GitHub Copilot, VS Code, opencode, goose, Amp |
| `.claude/skills/` and `~/.claude/skills/` | Claude Code, and the agents above for compatibility |

## 🗂 Repository layout

| Path | Contents |
|---|---|
| `skill/origin/SKILL.md` | The protocol and the `/origin` command |
| `skill/origin/references/` | Modes, principles, grounding, claim ledger, failure modes, untrusted content, feasibility, sources, and the behavioural cases in `evals.json` |
| `skill/origin/agents/openai.yaml` | Interface metadata for hosts that read an OpenAI-style manifest |
| `.github/workflows/validate.yml` | Repository checks on every push and pull request |
| `CITATION.cff` | Citation metadata |
| `NOTICE` | Attribution and license notice |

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

The paper is in [`paper/`](paper/README.md). It describes the design, the file set, and the limits, and it is deposited with the release. The metadata for a citation is in [`CITATION.cff`](CITATION.cff), and `.zenodo.json` carries the archive metadata. The DOI is minted by Zenodo when the archive is published; it is not part of this repository before then.

## 📜 License

Apache License 2.0, SPDX `Apache-2.0`. See [LICENSE](LICENSE) and [NOTICE](NOTICE).

## ✍️ Author

Authored and supervised by **AbdulRahman Muhammad Rabie Ahmed**, Founder, Chairman and Chief Executive Officer of Ryovx, and developed within the AI Research department of Ryovx Moonifier, a division of Ryovx.

Ryovx: [github.com/Ryovx](https://github.com/Ryovx)

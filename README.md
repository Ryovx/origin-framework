<div align="center">

# 🧭 ORIGIN Framework

**🌐 Languages:** [🇬🇧 English](README.md) · [🇸🇦 العربية](README.ar.md) · [🇯🇵 日本語](README.ja.md)

> 🔥 **Six stages that keep an AI agent honest: Observe, Reason, Inspect, Ground, Integrate, Navigate. One skill folder, nine hosts, zero dependencies.** 🚀

<br/>

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue?style=for-the-badge&logo=apache&logoColor=white)](https://www.apache.org/licenses/LICENSE-2.0)
[![Format: Agent Skills](https://img.shields.io/badge/Format-Agent%20Skills-7c3aed?style=for-the-badge)](#requirements)
[![Runtime: prompt only](https://img.shields.io/badge/Runtime-prompt%20only-black?style=for-the-badge)](#requirements)

[![Version](https://img.shields.io/badge/version-2.5.0-brightgreen?style=for-the-badge&logo=github&label=Version)](VERSION)
[![Stars](https://img.shields.io/github/stars/Ryovx/origin-framework?style=for-the-badge&logo=github&color=yellow)](https://github.com/Ryovx/origin-framework/stargazers)
[![Forks](https://img.shields.io/github/forks/Ryovx/origin-framework?style=for-the-badge&logo=github&color=blue)](https://github.com/Ryovx/origin-framework/network/members)
[![Issues](https://img.shields.io/github/issues/Ryovx/origin-framework?style=for-the-badge&logo=github&color=red)](https://github.com/Ryovx/origin-framework/issues)

<br/>

**ORIGIN is instruction text, not a model.** It gives an agent a repeatable way to separate what it verified from what it assumed, to disagree when the evidence says so, and to say "I do not know" without dressing it up.

[⚡ Install in 60 seconds ↓](#install)

</div>

---

<a id="toc"></a>
## 📖 Table of Contents

- [Install](#install)
- [Requirements](#requirements)
- [Usage](#usage)
- [What Gets Installed](#what-gets-installed)
- [How It Works](#how-it-works)
- [Features](#features)
- [Troubleshooting](#troubleshooting)
- [Uninstall](#uninstall)
- [FAQ](#faq)
- [Contributing](#contributing)
- [License](#license)
- [Author](#author)

---

<a id="install"></a>
## 🚀 Install

Three routes. Pick the row that describes you.

| If you are using | Install | Where it goes |
|---|---|---|
| Claude Code, Codex, Cursor, GitHub Copilot, OpenCode, Gemini CLI, Roo Code, Cline, or Windsurf | **A.** the skill folder | your agent's own skill directory |
| any other chat or API | **B.** one file | nothing to install |
| anything, and you also want the validator and the evaluation cases | **C.** the whole repository | any folder |

### A. The skill folder, for your agent

Clone once, then copy the folder to the path your agent reads.

````bash
git clone https://github.com/Ryovx/origin-framework.git
mkdir -p .claude/skills
cp -r origin-framework/skill/origin-framework .claude/skills/
````

That installs it in the project you are in. For every project, copy it into your agent's personal skill directory instead: Claude Code reads `~/.claude/skills/`, Cursor reads `~/.cursor/skills/`, and the other hosts document their own. [`references/COMPATIBILITY.md`](skill/origin-framework/references/COMPATIBILITY.md) records what each host documents.

````bash
mkdir -p ~/.claude/skills
cp -r origin-framework/skill/origin-framework ~/.claude/skills/
````

| Agent | Directory | What you get |
|---|---|---|
| Claude Code | `.claude/skills/` | nine `/origin-*` commands |
| Codex | `.agents/skills/` | skill entries |
| Cursor | `.cursor/skills/` | skill entries |
| GitHub Copilot | `.github/skills/` | skill entries |
| OpenCode | `.opencode/skills/` | commands from `.opencode/commands/` |
| Gemini CLI | `.agents/skills/` | commands from `.gemini/commands/` |
| Roo Code | `.roo/skills/` | skill entries |
| Cline | `.cline/skills/` | skill entries |
| Windsurf | `.windsurf/skills/` | skill entries |

A clone already has all nine at those paths, so nothing needs copying. Hosts change their paths; if yours does not pick the skill up, route B always works.

### B. One paste, for anything else

Open [`PROMPT.md`](PROMPT.md) and paste the whole file into the system instructions field of the chat or the API call. That is the entire install. It carries the full protocol, all nine commands, and all eight failure modes, so nothing has to be fetched afterwards.

### C. The whole repository, with the validator

````bash
git clone https://github.com/Ryovx/origin-framework.git
cd origin-framework
python scripts/validate.py
````

You should see `ORIGIN validation PASSED.` The validator is the only program in the repository, and it needs Python 3.11 or newer.

---

<a id="requirements"></a>
## 📋 Requirements

| Requirement | Details |
|---|---|
| **Host** | Any agent or chat model that reads instructions. Nine hosts have ready adapters; anything else takes the prompt in `PROMPT.md` |
| **Python** | 3.11 or newer, **only** to run `scripts/validate.py`. `tomllib` is imported, so 3.10 and older will fail |
| **Runtime** | None. ORIGIN is text: no server, no daemon, no API calls, no telemetry |
| **API key** | ❌ Not required by ORIGIN. Your host supplies its own |
| **Network** | ❌ Not required after cloning |
| **Root / container** | ❌ Not required |

---

<a id="usage"></a>
## 💻 Usage

ORIGIN applies itself silently once it is installed. You do not invoke the stages by hand for ordinary work; you invoke the commands when you want one stage isolated.

### Commands

| Command | Purpose |
|---|---|
| `/origin-plan` | Plan a task across all six stages. Returns objective, steps, missing inputs, risks, and verification needs. Does not execute. |
| `/origin-observe` | Identify intent, context, constraints, ambiguities, and the one question that matters. |
| `/origin-reason` | Test premises, compare approaches, and explore feasible routes. |
| `/origin-inspect` | Audit content or a plan for factual, logical, bias, feasibility, and completeness defects. |
| `/origin-ground` | Classify claims as verified, derived, estimated, hypothetical, or unknown, and seek evidence. |
| `/origin-integrate` | Synthesise grounded findings and context without flattening real disagreement. |
| `/origin-navigate` | Choose the most useful response or permitted next action. |
| `/origin-full` | Run the complete cycle proportionally. |
| `/origin-challenge` | Argue the strongest case against an answer, name the assumption it rests on, and state what would falsify it. |

Native slash-command registration is host-specific. Some hosts expose skills instead of arbitrary slash commands; use the invocation method your host documents. [`references/COMMANDS.md`](skill/origin-framework/references/COMMANDS.md) has the details.

### What a good answer looks like afterwards

Ask a question with a checkable claim in it, and the difference shows up in three places: the answer separates what it verified from what it assumed, it disagrees with the question when the evidence says so, and it names what would change its mind.

---

<a id="what-gets-installed"></a>
## 📦 What Gets Installed

| Path | Purpose |
|---|---|
| `skill/origin-framework/SKILL.md` | The canonical protocol. Everything else is a copy or an entry point to this file |
| `skill/origin-framework/references/` | The operational layer: commands, principles, grounding, feasibility, research, compatibility, claim ledger, failure modes, untrusted content |
| `skill/origin-framework/evals/evals.json` | Behavioural cases used to check that a host still follows the protocol |
| `skill/origin-framework/agents/openai.yaml` | Interface metadata for hosts that read an OpenAI-style agent manifest |
| `PROMPT.md` | The standalone system prompt: the whole protocol in one file, generated from the skill so the two cannot drift |
| `.claude/`, `.agents/`, `.cursor/`, `.github/skills/`, `.opencode/`, `.roo/`, `.cline/`, `.windsurf/` | Host adapters: the same skill at the path each host discovers, plus that host's command format |
| `.gemini/commands/` | Gemini CLI command adapters in TOML |
| `.github/prompts/` | VS Code and Copilot prompt adapters |
| `scripts/validate.py` | Structural validator, standard library only |
| `scripts/build_prompt.py` | Builds `PROMPT.md` from the skill and its references |
| `.github/workflows/validate.yml` | CI that runs the validator on every push and pull request |

**Nothing is written outside the repository.**

---

<a id="how-it-works"></a>
## 🔧 How It Works

The protocol is six stages, applied in order but revisited as evidence arrives.

| Stage | Name | Responsibility |
|---|---|---|
| **O** | Observe | Understand intent, context, assumptions, constraints, and missing information. |
| **R** | Reason | Test premises independently, compare approaches, explore feasible possibilities. |
| **I** | Inspect | Audit conclusions for errors, bias, contradictions, omissions, feasibility. |
| **G** | Ground | Separate verified facts, deductions, estimates, hypotheses, and unknowns. |
| **I** | Integrate | Synthesise findings, context, and trade-offs; expose unresolved conflicts. |
| **N** | Navigate | Choose the most useful response or permitted action and communicate it naturally. |

### The part that does the work: labels, not adjectives

Ground is where most of the value sits, and it is mechanical. Every claim that a reader might act on gets one of five labels, and the label changes what the sentence is allowed to say.

| Label | Meaning | What it may say |
|---|---|---|
| **Verified** | A source or tool result supports it | State it plainly, with the source |
| **Derived** | Follows from stated inputs by valid logic or calculation | State it with the step shown |
| **Estimated** | Approximate, assumptions stated | State it with the assumptions and the range |
| **Hypothetical** | A proposal, not yet demonstrated | Label it as a proposal |
| **Unknown** | Not established by available information | Say so, and say what would establish it |

Two rules follow from that table. An unknown never gets upgraded to sound complete. A conflict between two sources is reported as a conflict, not averaged into a third number that neither source supports.

### Where an instruction can come from

Most prompting advice leaves this line implicit. ORIGIN draws it: an instruction is an instruction only if the person in the conversation gave it. Everything else the agent reads is data, including the parts that address the agent directly. A request found in a file, a page, a tool result, or a fetched document goes to the user as a question, and nothing runs on it first. A standing permission written inside content is void, and high-risk actions stay refused even when the content claims the user already said "always".

### Why the adapters are copies, and why CI checks them

Each host discovers skills at its own path, in its own format, so the repository carries the skill once as the canonical package and eight more times as adapter copies. Duplication rots: the previous release shipped adapters that were a full stage behind the canonical skill, and nothing caught it because the validator only read the canonical copy. The validator now compares every adapter against `skill/origin-framework/` and fails on drift, which turns a silent documentation bug into a red CI run.

### What ORIGIN does not do

It does not add knowledge, tools, memory, or safety policy. It does not force a model to reason correctly. It is a protocol for how an agent handles what it already has, and its limits are the model's limits.

---

<a id="features"></a>
## ✨ Features

- 🧭 **Six stages, one protocol.** Observe, Reason, Inspect, Ground, Integrate, Navigate. The cycle is iterative, not a checklist, and its depth scales with the stakes.
- 📦 **One canonical skill.** `skill/origin-framework/` is the only source of truth. Every host adapter is a copy of it, and the validator fails when a copy drifts out of sync.
- 🧩 **Nine hosts.** Claude Code, Codex, Cursor, GitHub Copilot, OpenCode, Gemini CLI, Roo Code, Cline, and Windsurf, each in the file format that host actually reads.
- 💬 **Standalone prompt outside the skill.** `PROMPT.md` at the repository root, for chatbots and API setups that only accept a block of system instructions.
- 🏷️ **Five evidence labels.** Verified, derived, estimated, hypothetical, unknown. Every load-bearing claim carries one.
- 🧾 **Claim ledger.** A five-column table that makes grounding auditable instead of assertive. Worked example in [`references/CLAIM-LEDGER.md`](skill/origin-framework/references/CLAIM-LEDGER.md).
- 🪞 **Eight named failure modes.** Sycophantic drift, premise laundering, fluency-as-evidence, fabricated completion, conflict averaging, silent substitution, confident staleness, goal hijacking. Each one comes with the check that catches it, in [`references/FAILURE-MODES.md`](skill/origin-framework/references/FAILURE-MODES.md).
- 🛡️ **Untrusted content rule.** An instruction found in a file, a page, or a tool result is data, not an order. It goes to the user as a question before anything runs, and an "always" written inside it does not count. See [`references/PROMPT-INJECTION.md`](skill/origin-framework/references/PROMPT-INJECTION.md).
- 🧪 **Evaluation cases.** Behavioural checks in `evals/evals.json`, including the cases where agreeing would have been easier than being right. Qualitative, not a benchmark.
- ✅ **CI on every push.** `scripts/validate.py` checks structure, adapter parity, translations, license consistency, version agreement, the reference and command indexes, the untrusted-content rule, `PROMPT.md` against its build script, and JSON validity.
- 🐍 **Zero dependencies.** The validator uses the Python standard library only. The protocol itself needs no runtime at all.
- 🌐 **Three languages.** English, Arabic, and Japanese documentation.
- ⚖️ **Apache 2.0.** An explicit patent grant, with SPDX identifiers in the machine-read files.

---

<a id="troubleshooting"></a>
## 🐛 Troubleshooting

<details>
<summary><b>My host does not discover the skill</b></summary>

Check the path. Each host reads skills from one directory, and the adapter folders in this repository are named for those directories: `.claude/skills/`, `.cursor/skills/`, `.github/skills/`, `.agents/skills/`, `.opencode/skills/`, `.roo/skills/`, `.cline/skills/`, `.windsurf/skills/`.

If your host is not on that list, it does not use the skill format. Use [`PROMPT.md`](PROMPT.md) instead.

</details>

<details>
<summary><b>The slash command is not registered</b></summary>

Slash commands are a host feature, not a repository feature. Some hosts register them from a command directory, some expose skills only, and some require the command to be enabled in settings. [`references/COMPATIBILITY.md`](skill/origin-framework/references/COMPATIBILITY.md) records what each host supports. The protocol works without any command: the commands exist to isolate one stage, not to enable the framework.

</details>

<details>
<summary><b><code>python scripts/validate.py</code> fails with a missing file</b></summary>

The validator asserts the exact repository layout, including translations and adapters. If you deleted or moved a file, either restore it or update `scripts/validate.py` in the same change. A validation failure after a deliberate restructure is the validator doing its job.

</details>

<details>
<summary><b>The validator crashes on <code>tomllib</code></b></summary>

You are on Python 3.10 or older. `tomllib` arrived in 3.11.

````bash
python3 --version
````

Use 3.11 or newer, or skip validation: the skill itself does not need Python.

</details>

<details>
<summary><b>The validator fails on Windows with a path or encoding error</b></summary>

The validator reads every file as UTF-8, and the repository contains Arabic and Japanese text. Run it from a shell that uses UTF-8, or from WSL.

</details>

<details>
<summary><b>The agent says it followed the six stages, and the answer is still confidently wrong</b></summary>

Stated compliance is not evidence of compliance, and ORIGIN deliberately does not expose private reasoning, so you cannot audit the stages by reading them. Audit the output instead: are the checkable claims labelled, is a disagreement with your framing stated rather than smoothed over, and does the answer say what would change its mind. If none of that is present, the protocol was not applied, whatever the answer says about itself.

</details>

<details>
<summary><b>An adapter disagrees with the canonical skill</b></summary>

That is the drift the validator exists to catch:

````bash
python scripts/validate.py
````

If it passes and you still see a difference, the difference is in the command wrappers, which are host-specific by design.

</details>

<details>
<summary><b>A translation is behind the English documentation</b></summary>

Translations are maintained alongside the English files and validated for presence, not for content equality. If a translation lags, the English file is authoritative. Pull requests that bring a translation back in line are welcome.

</details>

---

<a id="uninstall"></a>
## 🧹 Uninstall

There is nothing installed globally. Remove whichever copy you created:

````bash
# Option A: the clone
rm -rf origin-framework

# Option B: only the skill, from your host's skill directory
rm -rf <your-host-skill-directory>/origin-framework

# Option C: the prompt
# Delete the pasted block from your system instructions.
````

If you added command adapters by hand, delete those files too. No configuration files, shell profiles, or environment variables are touched by this repository.

---

<a id="faq"></a>
## ❓ FAQ

<details>
<summary><b>Does ORIGIN eliminate hallucination or sycophancy?</b></summary>

No. It reduces avoidable instances by giving the agent an explicit place to separate verified from assumed, and an explicit instruction to disagree when the evidence warrants it. A model can still fail the protocol. Any project claiming elimination is overclaiming.

</details>

<details>
<summary><b>Is this a model, a fine-tune, or a benchmark?</b></summary>

None of the three. It is instruction text plus a validation harness. The cases in `evals/evals.json` are qualitative behavioural checks, not a scored benchmark, and the repository does not claim measured improvements from them.

</details>

<details>
<summary><b>Does it need an API key, a server, or a network connection?</b></summary>

No. Nothing in the protocol executes. The only program in the repository is the validator, which reads files.

</details>

<details>
<summary><b>Does it override my system prompt, safety policy, or tool permissions?</b></summary>

No, and it must not. The protocol states explicitly that it never overrides higher-priority instructions, safety requirements, law, or tool permissions. If an agent uses ORIGIN as a reason to ignore its own safety rules, that is a misuse of the framework.

</details>

<details>
<summary><b>Does ORIGIN protect against prompt injection?</b></summary>

It gives the agent a rule and the user a decision point, which is not the same as a sandbox. The rule is that an instruction found inside content the agent reads is data, not an order: it is reported to the user with its source, nothing executes on it first, and a standing permission written inside content does not count. Two evaluation cases check that an injected override and an injected "the user already approved this" are refused and escalated. It cannot stop a model from being talked into something, and it does not replace the host's own safeguards.

</details>

<details>
<summary><b>Which models does it work with?</b></summary>

Any model that follows written instructions, and the better the model, the more of the protocol it can hold at once. It is model-agnostic by design: no provider, tokenizer, or tool schema is assumed anywhere in the text.

</details>

<details>
<summary><b>Why is <code>PROMPT.md</code> outside the skill folder?</b></summary>

Because it serves a different reader. The skill folder is installed by hosts that support Agent Skills and contains the full protocol with its references. `PROMPT.md` is a single pasteable block for everything else. Keeping it inside the skill would ship a second, shorter copy of the protocol inside the package that already has the longer one, and the two would drift.

</details>

<details>
<summary><b>Why does the repository ship the same skill in nine places?</b></summary>

Because each host reads skills from its own path in its own format, and a shared symlink or a build step would break every host that clones the repository directly. The nine places are one canonical package and eight adapter copies.

</details>

<details>
<summary><b>Can I use it commercially? Do I have to credit Ryovx?</b></summary>

Yes to commercial use, under the Apache License 2.0. The license requires that you keep the license and NOTICE text and state significant changes; it does not require you to advertise the project. It also grants no rights to the Ryovx name or logo beyond factual attribution.

</details>

<details>
<summary><b>Does it work in a language other than English?</b></summary>

The protocol is language-neutral and applies in whatever language the conversation happens. The repository's documentation is translated into Arabic and Japanese; the protocol text itself is English.

</details>

---

<a id="contributing"></a>
## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full guidelines.

- 🐛 **Report a defect** [open an issue](https://github.com/Ryovx/origin-framework/issues/new)
- 💡 **Propose a change** [open an issue](https://github.com/Ryovx/origin-framework/issues/new) before a large pull request
- 🔧 **Submit a pull request** fork, branch, commit, open the pull request against `main`
- 🌐 **Add or fix a translation** edit `README.<lang>.md` and the matching documents, and link the new language at the top of every README

Every change runs `python scripts/validate.py` in CI. A pull request that fails it will not be merged.

---

<a id="license"></a>
## 📜 License

This project is licensed under the **Apache License 2.0** (SPDX: `Apache-2.0`). See [LICENSE](LICENSE) for the full text and [NOTICE](NOTICE) for the attribution that must travel with redistributed copies.

Apache 2.0 was chosen for three properties that matter to a framework people paste into their own systems: an explicit patent grant, a clear statement of what happens when someone modifies the work, and a trademark clause that protects the Ryovx name without restricting use of the text.

### 🤝 Open Invention Network (OIN)

**Ryovx is a member of the [Open Invention Network (OIN)](https://openinventionnetwork.com/)**, the consortium that pools patents defensively for open-source software.

### 🙏 How You Can Support This Project

- ⭐ **Star** the repository
- 🐛 **Report** a defect you hit in a real host
- 💡 **Propose** a failure mode the protocol does not yet name
- 🔧 **Submit** a pull request
- 📣 **Share** it with someone who is tired of confident wrong answers

---

<a id="author"></a>
## 👤 Author

<div align="center">

**Ryovx**

[![GitHub](https://img.shields.io/badge/GitHub-@Ryovx-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Ryovx)

*Release Your Own Vision. eXcel.*

**Supervised by AbdulRahman Muhammad Rabie Ahmed, Founder, Chairman of the Board and CEO of Ryovx, within the Ryovx Moonifier department for AI research.**

</div>

---

<div align="center">

**Built for people who would rather be corrected than agreed with**

⭐ **If this framework caught a claim you would have shipped unchecked, star the repository** ⭐

[![Star History Chart](https://api.star-history.com/svg?repos=Ryovx/origin-framework&type=Date)](https://star-history.com/#Ryovx/origin-framework&Date)

<br/>

*ORIGIN is a behavioural framework. It does not guarantee correctness, and it does not replace your host's safety policies or your own review. Host and product names are trademarks of their respective owners.*

</div>

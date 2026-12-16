#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Ryovx (AbdulRahman Muhammad Rabie Ahmed)
"""Build PROMPT.md from the canonical skill and its references.

PROMPT.md is the flattened edition of the skill: the same protocol, labels,
commands, failure modes and untrusted-content rule in one pasteable file. It is
generated, never hand-edited, so the two cannot drift. `scripts/validate.py`
rebuilds it in memory and fails if the committed copy differs.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skill/origin-framework"
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()

HEADER = """# ORIGIN \u2014 Standalone System Prompt

**Observe, Reason, Inspect, Ground, Integrate, Navigate**
**By Ryovx | Author: AbdulRahman Muhammad Rabie Ahmed | Version {version}**

Paste this file into the system instructions of any chat or API setup. It carries the whole protocol, so nothing here needs fetching. Hosts that read a skill directory install `skill/origin-framework/` instead, which is the canonical source this file is built from."""

INDEX = """## What this file does not replace

The skill folder holds the same protocol plus three things a pasted prompt cannot use: the host compatibility matrix (`references/COMPATIBILITY.md`), the sources the design rests on (`references/RESEARCH.md`), and a longer form of the principles (`references/PRINCIPLES.md`). Install the skill folder when your host reads skills; paste this file when it does not."""


def body(text, heading, keep_heading=False):
    """Return the section under an exact heading, up to the next heading of the same or higher level."""
    lines = text.split("\n")
    if heading not in lines:
        raise SystemExit(f"build_prompt: heading not found: {heading!r}")
    level = len(heading) - len(heading.lstrip("#"))
    start = lines.index(heading)
    out = [heading] if keep_heading else []
    for line in lines[start + 1:]:
        m = re.match(r"^(#{1,6}) ", line)
        if m and len(m.group(1)) <= level:
            break
        out.append(line)
    return "\n".join(out).strip("\n")


def between(text, start_heading, end_heading):
    """Return the text between two exact headings, exclusive."""
    lines = text.split("\n")
    if start_heading not in lines or end_heading not in lines:
        raise SystemExit(f"build_prompt: heading not found: {start_heading!r} or {end_heading!r}")
    a, b = lines.index(start_heading), lines.index(end_heading)
    return "\n".join(lines[a + 1:b]).strip("\n")


def main():
    skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    grounding = (SKILL_DIR / "references/GROUNDING.md").read_text(encoding="utf-8")
    ledger = (SKILL_DIR / "references/CLAIM-LEDGER.md").read_text(encoding="utf-8")
    modes = (SKILL_DIR / "references/FAILURE-MODES.md").read_text(encoding="utf-8")
    injection = (SKILL_DIR / "references/PROMPT-INJECTION.md").read_text(encoding="utf-8")
    feasibility = (SKILL_DIR / "references/FEASIBILITY.md").read_text(encoding="utf-8")

    intro = between(skill, "# ORIGIN Framework", "## Six-stage protocol")
    intro = "\n".join(l for l in intro.split("\n") if not l.startswith("**Observe, Reason")).strip()
    dash = " \u2014 "  # the separator SKILL.md uses in its stage headings
    stage_titles = [f"{letter}{dash}{name}" for letter, name in (
        ("O", "OBSERVE"), ("R", "REASON"), ("I", "INSPECT"),
        ("G", "GROUND"), ("I", "INTEGRATE"), ("N", "NAVIGATE"))]
    stages = [body(skill, f"### {s}") for s in stage_titles]
    mode_sections = [body(modes, f"## {n}. {t}") for n, t in (
        (1, "Sycophantic drift"), (2, "Premise laundering"), (3, "Fluency as evidence"),
        (4, "Fabricated completion"), (5, "Conflict averaging"), (6, "Silent substitution"),
        (7, "Confident staleness"), (8, "Goal hijacking"))]
    mode_titles = ["Sycophantic drift", "Premise laundering", "Fluency as evidence",
                   "Fabricated completion", "Conflict averaging", "Silent substitution",
                   "Confident staleness", "Goal hijacking"]

    parts = [HEADER.format(version=VERSION), "", intro, ""]
    parts += ["## Six stages", "", body(skill, "## Six-stage protocol"), ""]
    for title, text in zip(stage_titles, stages):
        parts += [f"### {title}", "", text, ""]
    parts += ["## Principles", "", between(skill, "## Prime principles", f"### {stage_titles[0]}"), ""]
    parts += ["## Commands", "", body(skill, "## Command interface"), ""]
    parts += ["## Untrusted content", "",
              body(skill, "## Untrusted content"), "",
              "### The instruction hierarchy", "", body(injection, "## The instruction hierarchy"), "",
              "### What it usually looks like", "", body(injection, "## What it usually looks like"), "",
              "### High-risk requests", "", body(injection, "## High-risk requests"), "",
              "### Legitimate requests inside content", "", body(injection, "## Legitimate requests inside content"), "",
              "### Reporting one", "", body(injection, "## Reporting one"), "",
              "### The limit", "", body(injection, "## The limit"), ""]
    parts += ["## Grounding labels", "",
              body(grounding, "## Evidence labels"), "",
              body(grounding, "## Verification workflow"), ""]
    parts += ["## Claim ledger", "",
              body(ledger, "## When to build one"), "",
              body(ledger, "## Format"), ""]
    parts += ["## Failure modes", "",
              "Check each of these against a draft before it becomes an answer.", ""]
    for n, (title, text) in enumerate(zip(mode_titles, mode_sections), 1):
        parts += [f"### {n}. {title}", "", text, ""]
    parts += [body(modes, "## The review order"), ""]
    parts += ["## Feasibility", "",
              body(feasibility, "## Diagnose the limit"), "",
              body(feasibility, "## Possibility-first sequence"), ""]
    parts += ["## Proportional execution", "", body(skill, "## Proportional execution"), ""]
    parts += ["## Final check", "", body(skill, "## Final response check"), ""]
    parts += [INDEX, ""]

    text = "\n".join(parts)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.rstrip("\n") + "\n"


if __name__ == "__main__":
    target = ROOT / "PROMPT.md"
    generated = main()
    if "--check" in sys.argv:
        current = target.read_text(encoding="utf-8") if target.is_file() else ""
        if current != generated:
            print("PROMPT.md is out of date. Run: python scripts/build_prompt.py")
            sys.exit(1)
        print("PROMPT.md is up to date.")
    else:
        target.write_text(generated, encoding="utf-8")
        print(f"Wrote PROMPT.md ({len(generated.splitlines())} lines).")

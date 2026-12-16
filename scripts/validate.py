#!/usr/bin/env python3
"""Dependency-free structural validator for the ORIGIN repository."""
from pathlib import Path
import json, re, sys, tomllib
ROOT=Path(__file__).resolve().parents[1]
errors=[]
def check(ok,msg):
    if not ok: errors.append(msg)
def read(rel):
    p=ROOT/rel
    check(p.is_file(),f"Missing file: {rel}")
    return p.read_text(encoding="utf-8") if p.is_file() else ""
canonical=read("skill/origin-framework/SKILL.md")
check(canonical.startswith("---\n"),"Canonical SKILL.md must start with YAML frontmatter.")
front=canonical.split("---",2)[1] if canonical.startswith("---\n") else ""
check(re.search(r"(?m)^name:\s*origin-framework\s*$",front) is not None,"Canonical skill name must be origin-framework.")
check("ORIGIN" in canonical and "six-stage" in canonical,"Canonical skill must define ORIGIN as six stages.")
for stage in ("OBSERVE","REASON","INSPECT","GROUND","INTEGRATE","NAVIGATE"):
    check(stage in canonical,f"Missing ORIGIN stage: {stage}")
for phrase in ("Show, Don't Tell","Truth-Based Agreement","Ask The User","Possibility-First Thinking"):
    check(phrase in canonical,f"Missing core principle: {phrase}")
prompt=read("skill/origin-framework/PROMPT.md")
for stage in ("OBSERVE","REASON","INSPECT","GROUND","INTEGRATE","NAVIGATE"):
    check(stage in prompt,f"PROMPT.md missing {stage}")
commands=["origin-plan","origin-observe","origin-reason","origin-inspect","origin-ground","origin-integrate","origin-navigate","origin-full"]
hosts={"Claude Code":".claude/skills","Codex":".agents/skills","Cursor":".cursor/skills","GitHub Copilot":".github/skills","Windsurf":".windsurf/skills","Roo Code":".roo/skills","Cline":".cline/skills"}
for host,directory in hosts.items():
    base=ROOT/directory
    check((base/"origin-framework/SKILL.md").is_file(),f"{host}: canonical skill missing")
    for cmd in commands: check((base/cmd/"SKILL.md").is_file(),f"{host}: {cmd} missing")
for cmd in commands:
    check(bool(read(f".opencode/commands/{cmd}.md").strip()),f"OpenCode: {cmd} missing")
    gp=ROOT/".gemini/commands"/f"{cmd}.toml"
    check(gp.is_file(),f"Gemini CLI: {cmd} missing")
    if gp.is_file():
        try:
            d=tomllib.loads(gp.read_text(encoding="utf-8")); check(bool(d.get("prompt","").strip()),f"Gemini CLI: {cmd} has no prompt"); check("{{args}}" in d.get("prompt",""),f"Gemini CLI: {cmd} must use {{{{args}}}}")
        except Exception as e: errors.append(f"Gemini CLI TOML invalid ({cmd}): {e}")
    check((ROOT/".github/prompts"/f"{cmd}.prompt.md").is_file(),f"VS Code prompt adapter missing: {cmd}")
for rel in ["skill/origin-framework/references/COMMANDS.md","skill/origin-framework/references/PRINCIPLES.md","skill/origin-framework/references/GROUNDING.md","skill/origin-framework/references/FEASIBILITY.md","skill/origin-framework/references/RESEARCH.md","skill/origin-framework/references/COMPATIBILITY.md","README.md","README.ar.md","README.ja.md","LICENSE","CHANGELOG.md","CONTRIBUTING.md","SECURITY.md","CODE_OF_CONDUCT.md","AGENTS.md","AGENTS.ar.md","AGENTS.ja.md",".github/workflows/validate.yml","skill/README.md"]: read(rel)
try: json.loads(read("skill/origin-framework/evals/evals.json"))
except Exception as e: errors.append(f"Evaluation JSON invalid: {e}")
lic=read("LICENSE")
for phrase in ("Ryovx OA License 1.0","AbdulRahman Muhammad Rabie Ahmed","Founder of Ryovx"): check(phrase in lic,f"Root license missing: {phrase}")
for lang in ("ar","ja"):
    for doc in ("README","CHANGELOG","CONTRIBUTING","CODE_OF_CONDUCT","SECURITY","LICENSE"):
        check((ROOT/f"{doc}.{lang}.md").is_file(),f"Missing {lang} translation: {doc}")
if errors:
    print("ORIGIN validation FAILED:"); [print(" - "+e) for e in errors]; sys.exit(1)
print("ORIGIN validation PASSED.")
print(f"Checked six-stage skill, standalone prompt, {len(commands)} commands, {len(hosts)} Agent Skills adapters, OpenCode, Gemini CLI, VS Code prompt adapters, references, evaluations, and English/Arabic/Japanese GitHub docs.")

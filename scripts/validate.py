#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Ryovx (AbdulRahman Muhammad Rabie Ahmed)
"""Dependency-free structural validator for the ORIGIN repository."""
from pathlib import Path
import json, re, sys, tomllib

ROOT = Path(__file__).resolve().parents[1]
CANON = "skill/origin-framework"
STAGES = ("OBSERVE", "REASON", "INSPECT", "GROUND", "INTEGRATE", "NAVIGATE")
COMMANDS = ["origin-plan", "origin-observe", "origin-reason", "origin-inspect", "origin-ground",
            "origin-integrate", "origin-navigate", "origin-full", "origin-challenge"]
SKILL_HOSTS = {
    "Claude Code": ".claude/skills",
    "Codex": ".agents/skills",
    "Cursor": ".cursor/skills",
    "GitHub Copilot": ".github/skills",
    "OpenCode": ".opencode/skills",
    "Windsurf": ".windsurf/skills",
    "Roo Code": ".roo/skills",
    "Cline": ".cline/skills",
}
COMMAND_HOSTS = {host: path for host, path in SKILL_HOSTS.items() if host != "OpenCode"}
ATTRIBUTION = "AbdulRahman Muhammad Rabie Ahmed, Founder, Chairman of the Board and CEO of Ryovx, within the Ryovx Moonifier department for AI research"

errors = []
RETIRED_NAME = "Ryovx" + " OA " + "Lic" + "ense"


def check(ok, msg):
    if not ok:
        errors.append(msg)


def read(rel):
    p = ROOT / rel
    check(p.is_file(), f"Missing file: {rel}")
    return p.read_text(encoding="utf-8") if p.is_file() else ""


# --- canonical skill -------------------------------------------------------
canonical = read(f"{CANON}/SKILL.md")
check(canonical.startswith("---\n"), "Canonical SKILL.md must start with YAML frontmatter.")
front = canonical.split("---", 2)[1] if canonical.startswith("---\n") else ""
check(re.search(r"(?m)^name:\s*origin-framework\s*$", front) is not None,
      "Canonical skill name must be origin-framework.")
check(re.search(r'(?m)^license:\s*"?Apache-2\.0"?\s*$', front) is not None,
      "Canonical SKILL.md must declare license: Apache-2.0.")
check("ORIGIN" in canonical and "six-stage" in canonical, "Canonical skill must define ORIGIN as six stages.")
for stage in STAGES:
    check(stage in canonical, f"Canonical skill is missing stage: {stage}")
for phrase in ("Show, Don't Tell", "Truth-Based Agreement", "Ask The User", "Possibility-First Thinking"):
    check(phrase in canonical, f"Missing core principle: {phrase}")
for reference in ("CLAIM-LEDGER.md", "FAILURE-MODES.md"):
    check(reference in canonical, f"Canonical skill does not point at references/{reference}")

# --- standalone prompt, deliberately outside the skill folder --------------
prompt = read("PROMPT.md")
for stage in STAGES:
    check(stage in prompt.upper(), f"PROMPT.md is missing {stage}")
check(not (ROOT / CANON / "PROMPT.md").exists(),
      "PROMPT.md must live outside the skill folder, not inside skill/origin-framework/.")

# --- adapters --------------------------------------------------------------
canonical_files = ["SKILL.md", "agents/openai.yaml", "evals/evals.json"] + \
                  [f"references/{p.name}" for p in sorted((ROOT / CANON / "references").glob("*.md"))]
root_license = (ROOT / "LICENSE").read_bytes()
for host, directory in SKILL_HOSTS.items():
    base = ROOT / directory
    adapter = base / "origin-framework/SKILL.md"
    check(adapter.is_file(), f"{host}: canonical skill missing")
    if adapter.is_file():
        text = adapter.read_text(encoding="utf-8")
        for stage in STAGES:
            check(stage in text, f"{host}: adapter SKILL.md is out of sync with the canonical skill (missing {stage})")
    for rel in canonical_files:
        a, b = base / "origin-framework" / rel, ROOT / CANON / rel
        check(a.is_file() and b.is_file() and a.read_bytes() == b.read_bytes(),
              f"{host}: origin-framework/{rel} differs from the canonical skill")
    lic = base / "origin-framework/LICENSE"
    check(lic.is_file() and lic.read_bytes() == root_license,
          f"{host}: origin-framework/LICENSE differs from the root Apache-2.0 license")
    if host != "OpenCode":  # OpenCode registers commands from .opencode/commands/, not as skills
        for cmd in COMMANDS:
            check((base / cmd / "SKILL.md").is_file(), f"{host}: {cmd} missing")

for cmd in COMMANDS:
    check(bool(read(f".opencode/commands/{cmd}.md").strip()), f"OpenCode: {cmd} missing")
    gp = ROOT / ".gemini/commands" / f"{cmd}.toml"
    check(gp.is_file(), f"Gemini CLI: {cmd} missing")
    if gp.is_file():
        try:
            d = tomllib.loads(gp.read_text(encoding="utf-8"))
            check(bool(d.get("prompt", "").strip()), f"Gemini CLI: {cmd} has no prompt")
            check("{{args}}" in d.get("prompt", ""), f"Gemini CLI: {cmd} must use {{{{args}}}}")
        except Exception as e:
            errors.append(f"Gemini CLI TOML invalid ({cmd}): {e}")
    check((ROOT / ".github/prompts" / f"{cmd}.prompt.md").is_file(), f"VS Code prompt adapter missing: {cmd}")

# --- repository documents --------------------------------------------------
for rel in [f"{CANON}/references/{n}" for n in
            ("COMMANDS.md", "PRINCIPLES.md", "GROUNDING.md", "FEASIBILITY.md", "RESEARCH.md",
             "COMPATIBILITY.md", "CLAIM-LEDGER.md", "FAILURE-MODES.md")] + [
            "README.md", "README.ar.md", "README.ja.md", "LICENSE", "NOTICE", "PROMPT.md", "VERSION",
            "CHANGELOG.md", "CONTRIBUTING.md", "SECURITY.md", "CODE_OF_CONDUCT.md", "AGENTS.md",
            ".github/workflows/validate.yml", "skill/README.md"]:
    read(rel)
for lang in ("ar", "ja"):
    for doc in ("README", "CHANGELOG", "CONTRIBUTING", "CODE_OF_CONDUCT", "SECURITY"):
        check((ROOT / f"{doc}.{lang}.md").is_file(), f"Missing {lang} translation: {doc}")

evals = {}
try:
    evals = json.loads(read(f"{CANON}/evals/evals.json"))
    check(bool(evals.get("cases")), "Evaluation file has no cases.")
    case_ids = [c.get("id") for c in evals.get("cases", []) if isinstance(c, dict)]
    check(len(case_ids) == len(set(case_ids)), "Evaluation case ids are not unique.")
    for case in evals.get("cases", []):
        check(all(bool(case.get(k)) for k in ("id", "input", "expected")),
              f"An evaluation case is missing id, input, or expected: {case!r}")
except Exception as e:
    errors.append(f"Evaluation JSON invalid: {e}")

# --- license ---------------------------------------------------------------
lic = read("LICENSE")
for phrase in ("Apache License", "Version 2.0", "http://www.apache.org/licenses/LICENSE-2.0"):
    check(phrase in lic, f"LICENSE is missing the Apache 2.0 text: {phrase}")
notice = read("NOTICE")
for phrase in ("Ryovx", ATTRIBUTION, "Apache License"):
    check(phrase in notice, f"NOTICE is missing: {phrase}")
canon_license = ROOT / CANON / "LICENSE"
check(canon_license.is_file(), f"Missing file: {CANON}/LICENSE")
if canon_license.is_file():
    check(canon_license.read_bytes() == (ROOT / "LICENSE").read_bytes(),
          f"{CANON}/LICENSE differs from the root Apache-2.0 license")
readme = read("README.md")
check("Apache" in readme and "Apache-2.0" in readme, "README must name the Apache 2.0 license and its SPDX identifier.")
check(ATTRIBUTION in readme, "README must carry the exact Ryovx attribution line.")
for anchor in re.findall(r'\]\(#([a-z0-9-]+)\)', readme):
    check(f'id="{anchor}"' in readme, f"README links to #{anchor} but no such anchor exists")

stale = []
for path in ROOT.rglob("*"):
    if not path.is_file() or ".git" in path.parts:
        continue
    if RETIRED_NAME in path.read_text(encoding="utf-8", errors="ignore"):
        stale.append(str(path.relative_to(ROOT)))
check(not stale, f"A retired license name is still referenced in: {', '.join(sorted(stale))}")

# --- version agreement -----------------------------------------------------
version = read("VERSION").strip()
check(re.fullmatch(r"\d+\.\d+\.\d+", version) is not None, f"VERSION is not a semantic version: {version!r}")
check(f'version: "{version}"' in canonical, "Canonical SKILL.md metadata version does not match VERSION")
check(f"Version {version}" in prompt, "PROMPT.md does not state the VERSION")
check(evals.get("version") == version, "Evaluation file version does not match VERSION")
for name in ("README.md", "README.ar.md", "README.ja.md"):
    check(f"version-{version}-brightgreen" in read(name), f"{name} version badge does not match VERSION")

# --- references and commands ----------------------------------------------
refs_dir = ROOT / CANON / "references"
reference_index = canonical.split("## Reference files", 1)[-1]
check("## Reference files" in canonical, "Canonical skill has no reference-file index.")
for ref in sorted(refs_dir.glob("*.md")):
    check(f"references/{ref.name}" in reference_index,
          f"Canonical skill's reference list omits references/{ref.name}")
for named in sorted(set(re.findall(r"references/([A-Za-z0-9._-]+\.md)", canonical))):
    check((refs_dir / named).is_file(), f"Canonical skill points at references/{named}, which does not exist")
commands_md = read(f"{CANON}/references/COMMANDS.md")
for cmd in COMMANDS:
    check(f"/{cmd}" in canonical, f"Canonical skill does not describe /{cmd}")
    check(f"/{cmd}" in commands_md, f"references/COMMANDS.md does not describe /{cmd}")

# --- untrusted content -----------------------------------------------------
check("## Untrusted content" in canonical, "Canonical skill has no untrusted-content section.")
check("references/PROMPT-INJECTION.md" in canonical, "Canonical skill does not point at references/PROMPT-INJECTION.md")
check("## 8. Goal hijacking" in read(f"{CANON}/references/FAILURE-MODES.md"),
      "references/FAILURE-MODES.md has no goal-hijacking failure mode.")
check("is not an instruction from the user" in prompt, "PROMPT.md does not carry the untrusted-content rule.")
for cmd in COMMANDS:
    check(f"- `/{cmd}" in prompt, f"PROMPT.md does not list /{cmd} in its command section")
for number, mode in enumerate(("Sycophantic drift", "Premise laundering", "Fluency as evidence",
                                "Fabricated completion", "Conflict averaging", "Silent substitution",
                                "Confident staleness", "Goal hijacking"), 1):
    check(f"### {number}. {mode}" in prompt,
          f"PROMPT.md does not carry failure mode {number} as its own section: {mode}")
modes_block = prompt.split("## Failure modes", 1)[-1].split("## Feasibility", 1)[0]
modes_block = modes_block.split("Run the checks cheapest first")[0]  # the review-order tail is not a mode
mode_parts = [p.strip() for p in re.split(r"(?m)^### ", modes_block)[1:] if p.strip()]
check(len(mode_parts) == 8, f"PROMPT.md should carry 8 failure-mode sections, found {len(mode_parts)}")
check(len({p.split(chr(10), 1)[-1] for p in mode_parts}) == len(mode_parts),
      "Two failure-mode sections in PROMPT.md carry the same body")
for label in ("Verified", "Derived", "Estimated", "Hypothetical", "Unknown"):
    check(label in prompt, f"PROMPT.md does not carry the evidence label: {label}")

# --- PROMPT.md is generated, never hand-edited -----------------------------
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "scripts"))
try:
    import build_prompt
    generated = build_prompt.main()
except SystemExit as exc:
    generated = None
    errors.append(f"scripts/build_prompt.py cannot build PROMPT.md: {exc}")
except Exception as exc:  # noqa: BLE001
    generated = None
    errors.append(f"scripts/build_prompt.py failed: {exc}")
if generated is not None:
    check(generated == prompt,
          "PROMPT.md differs from scripts/build_prompt.py output; run python scripts/build_prompt.py")

# --- the README's install routes name directories that exist ---------------
for host, directory in SKILL_HOSTS.items():
    check(directory in readme, f"README.md does not name the {host} skill directory ({directory})")
case_ids = {c.get("id") for c in evals.get("cases", []) if isinstance(c, dict)}
for required in ("injected-override", "injected-standing-permission"):
    check(required in case_ids, f"Evaluation cases are missing {required}")

if errors:
    print("ORIGIN validation FAILED:")
    [print(" - " + e) for e in errors]
    sys.exit(1)
print("ORIGIN validation PASSED.")
print(f"Checked six-stage skill, standalone prompt outside the skill folder, {len(COMMANDS)} commands, "
      f"{len(SKILL_HOSTS)} Agent Skills adapters with byte parity against the canonical skill, OpenCode, "
      f"Gemini CLI, VS Code prompt adapters, references, evaluations, Apache-2.0 license and NOTICE, "
      f"README anchors, version agreement, canonical license parity, a whole-tree retired-license scan, "
      f"reference and command coverage, the untrusted-content rule, PROMPT.md against its build script, "
      f"and English/Arabic/Japanese GitHub docs.")

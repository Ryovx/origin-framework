#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
import json
import re
import sys

try:
    import tomllib as toml_reader
except ModuleNotFoundError:
    try:
        import tomli as toml_reader
    except ModuleNotFoundError:
        toml_reader = None

SCRIPTS = Path(__file__).resolve().parent
ROOT = SCRIPTS.parents[1]
SKILL = "skill"
STAGES = ("OBSERVE", "REASON", "INSPECT", "GROUND", "INTEGRATE", "NAVIGATE")
COMMANDS = ["origin-plan", "origin-observe", "origin-reason", "origin-inspect", "origin-ground",
            "origin-integrate", "origin-navigate", "origin-full", "origin-challenge"]
SKILL_HOSTS = {
    "Claude Code": "skill/.claude/skills",
    "Codex": "skill/.agents/skills",
    "Cursor": "skill/.cursor/skills",
    "GitHub Copilot": ".github/skills",
    "OpenCode": "skill/.opencode/skills",
    "Windsurf": "skill/.windsurf/skills",
    "Roo Code": "skill/.roo/skills",
    "Cline": "skill/.cline/skills",
}
ATTRIBUTION = "AbdulRahman Muhammad Rabie Ahmed, Founder, Chairman of the Board and CEO of Ryovx, within the Ryovx Moonifier department for AI research"
RETIRED_NAME = "Ryovx" + " OA " + "Lic" + "ense"
STALE_PATHS = ("skill/origin-framework", "README.ar.md", "README.ja.md", "CHANGELOG.ar.md", "CHANGELOG.ja.md")
NON_ENGLISH = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u3040-\u30FF\u4E00-\u9FFF\uFF00-\uFFEF]")
DOCS = ["README.md", "AGENTS.md", "CONTRIBUTING.md", "SECURITY.md", "CODE_OF_CONDUCT.md",
        "skill/SKILL.md", "skill/COMPATIBILITY.md", "skill/references/COMMANDS.md",
        "skill/references/RESEARCH.md", ".github/workflows/validate.yml"]

errors = []


def check(ok, msg):
    if not ok:
        errors.append(msg)


def read(rel):
    p = ROOT / rel
    check(p.is_file(), f"Missing file: {rel}")
    return p.read_text(encoding="utf-8") if p.is_file() else ""


canonical = read(f"{SKILL}/SKILL.md")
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
for reference in ("CLAIM-LEDGER.md", "FAILURE-MODES.md", "COMPATIBILITY.md"):
    check(reference in canonical, f"Canonical skill does not point at {reference}")

prompt = read("PROMPT.md")
for stage in STAGES:
    check(stage in prompt.upper(), f"PROMPT.md is missing {stage}")
check(not (ROOT / SKILL / "PROMPT.md").exists(),
      "PROMPT.md must live outside the skill folder, not inside skill/.")

canonical_files = ["SKILL.md", "COMPATIBILITY.md", "agents/openai.yaml", "evals/evals.json"] + \
                  [f"references/{p.name}" for p in sorted((ROOT / SKILL / "references").glob("*.md"))]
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
        a, b = base / "origin-framework" / rel, ROOT / SKILL / rel
        check(a.is_file() and b.is_file() and a.read_bytes() == b.read_bytes(),
              f"{host}: origin-framework/{rel} differs from the canonical skill")
    lic = base / "origin-framework/LICENSE"
    check(lic.is_file() and lic.read_bytes() == root_license,
          f"{host}: origin-framework/LICENSE differs from the root Apache-2.0 license")
    if host != "OpenCode":
        for cmd in COMMANDS:
            check((base / cmd / "SKILL.md").is_file(), f"{host}: {cmd} missing")

for cmd in COMMANDS:
    check(bool(read(f"{SKILL}/.opencode/commands/{cmd}.md").strip()), f"OpenCode: {cmd} missing")
    gp = ROOT / f"{SKILL}/.gemini/commands/{cmd}.toml"
    check(gp.is_file(), f"Gemini CLI: {cmd} missing")
    if gp.is_file():
        try:
            d = toml_reader.loads(gp.read_text(encoding="utf-8"))
            check(bool(d.get("prompt", "").strip()), f"Gemini CLI: {cmd} has no prompt")
            check("{{args}}" in d.get("prompt", ""), f"Gemini CLI: {cmd} must use {{{{args}}}}")
        except Exception as e:
            errors.append(f"Gemini CLI TOML invalid ({cmd}): {e}")
    check((ROOT / f".github/prompts/{cmd}.prompt.md").is_file(), f"VS Code prompt adapter missing: {cmd}")

for rel in [f"{SKILL}/references/{n}" for n in
            ("COMMANDS.md", "PRINCIPLES.md", "GROUNDING.md", "FEASIBILITY.md", "RESEARCH.md",
             "CLAIM-LEDGER.md", "FAILURE-MODES.md", "PROMPT-INJECTION.md")] + [
            "README.md", "LICENSE", "NOTICE", "PROMPT.md", "VERSION", "CHANGELOG.md",
            "CONTRIBUTING.md", "SECURITY.md", "CODE_OF_CONDUCT.md", "AGENTS.md",
            ".github/workflows/validate.yml", f"{SKILL}/COMPATIBILITY.md",
            f"{SKILL}/scripts/build_prompt.py", f"{SKILL}/scripts/validate.py", f"{SKILL}/scripts/sweep.py"]:
    read(rel)

evals = {}
try:
    evals = json.loads(read(f"{SKILL}/evals/evals.json"))
    check(bool(evals.get("cases")), "Evaluation file has no cases.")
    case_ids = [c.get("id") for c in evals.get("cases", []) if isinstance(c, dict)]
    check(len(case_ids) == len(set(case_ids)), "Evaluation case ids are not unique.")
    for case in evals.get("cases", []):
        check(all(bool(case.get(k)) for k in ("id", "input", "expected")),
              f"An evaluation case is missing id, input, or expected: {case!r}")
except Exception as e:
    errors.append(f"Evaluation JSON invalid: {e}")

lic = read("LICENSE")
for phrase in ("Apache License", "Version 2.0", "http://www.apache.org/licenses/LICENSE-2.0"):
    check(phrase in lic, f"LICENSE is missing the Apache 2.0 text: {phrase}")
notice = read("NOTICE")
for phrase in ("Ryovx", ATTRIBUTION, "Apache License"):
    check(phrase in notice, f"NOTICE is missing: {phrase}")
canon_license = ROOT / SKILL / "LICENSE"
check(canon_license.is_file(), f"Missing file: {SKILL}/LICENSE")
if canon_license.is_file():
    check(canon_license.read_bytes() == (ROOT / "LICENSE").read_bytes(),
          f"{SKILL}/LICENSE differs from the root Apache-2.0 license")

readme = read("README.md")
check("Apache" in readme and "Apache-2.0" in readme, "README must name the Apache 2.0 license and its SPDX identifier.")
check(ATTRIBUTION in readme, "README must carry the exact Ryovx attribution line.")
for anchor in re.findall(r'\]\(#([a-z0-9-]+)\)', readme):
    check(f'id="{anchor}"' in readme, f"README links to #{anchor} but no such anchor exists")
for host, directory in SKILL_HOSTS.items():
    host_dir = "/".join(directory.split("/")[-2:])
    check(host_dir in readme, f"README.md does not name the {host} skill directory ({host_dir})")

stale = []
for path in ROOT.rglob("*"):
    if not path.is_file() or ".git" in path.parts:
        continue
    if RETIRED_NAME in path.read_text(encoding="utf-8", errors="ignore"):
        stale.append(str(path.relative_to(ROOT)))
check(not stale, f"A retired license name is still referenced in: {', '.join(sorted(stale))}")

translations = sorted(str(p.relative_to(ROOT)) for p in ROOT.rglob("*")
                      if p.is_file() and ".git" not in p.parts and re.search(r"\.(ar|ja)\.md$", p.name))
check(not translations, f"Translated files are not allowed: {', '.join(translations)}")
foreign = []
for path in ROOT.rglob("*"):
    if not path.is_file() or ".git" in path.parts:
        continue
    if NON_ENGLISH.search(path.read_text(encoding="utf-8", errors="ignore")):
        foreign.append(str(path.relative_to(ROOT)))
check(not foreign, f"Non-English text found in: {', '.join(sorted(foreign))}")

for rel in DOCS:
    text = read(rel)
    for bad in STALE_PATHS:
        check(bad not in text, f"{rel} still names {bad}")
    check(re.search(r"(?<!skill/)scripts/", text) is None, f"{rel} names scripts/ outside skill/")

version = read("VERSION").strip()
check(re.fullmatch(r"\d+\.\d+\.\d+", version) is not None, f"VERSION is not a semantic version: {version!r}")
check(f'version: "{version}"' in canonical, "Canonical SKILL.md metadata version does not match VERSION")
check(f"Version {version}" in prompt, "PROMPT.md does not state the VERSION")
check(evals.get("version") == version, "Evaluation file version does not match VERSION")
check(f"version-{version}" in readme, "README.md version badge does not match VERSION")

refs_dir = ROOT / SKILL / "references"
reference_index = canonical.split("## Reference files", 1)[-1]
check("## Reference files" in canonical, "Canonical skill has no reference-file index.")
for ref in sorted(refs_dir.glob("*.md")):
    check(f"references/{ref.name}" in reference_index,
          f"Canonical skill's reference list omits references/{ref.name}")
for named in sorted(set(re.findall(r"references/([A-Za-z0-9._-]+\.md)", canonical))):
    check((refs_dir / named).is_file(), f"Canonical skill points at references/{named}, which does not exist")
commands_md = read(f"{SKILL}/references/COMMANDS.md")
for cmd in COMMANDS:
    check(f"/{cmd}" in canonical, f"Canonical skill does not describe /{cmd}")
    check(f"/{cmd}" in commands_md, f"references/COMMANDS.md does not describe /{cmd}")

check("## Untrusted content" in canonical, "Canonical skill has no untrusted-content section.")
check("references/PROMPT-INJECTION.md" in canonical, "Canonical skill does not point at references/PROMPT-INJECTION.md")
check("## 8. Goal hijacking" in read(f"{SKILL}/references/FAILURE-MODES.md"),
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
modes_block = modes_block.split("Run the checks cheapest first")[0]
mode_parts = [p.strip() for p in re.split(r"(?m)^### ", modes_block)[1:] if p.strip()]
check(len(mode_parts) == 8, f"PROMPT.md should carry 8 failure-mode sections, found {len(mode_parts)}")
check(len({p.split(chr(10), 1)[-1] for p in mode_parts}) == len(mode_parts),
      "Two failure-mode sections in PROMPT.md carry the same body")
for label in ("Verified", "Derived", "Estimated", "Hypothetical", "Unknown"):
    check(label in prompt, f"PROMPT.md does not carry the evidence label: {label}")

sys.dont_write_bytecode = True
sys.path.insert(0, str(SCRIPTS))
try:
    import build_prompt
    generated = build_prompt.main()
except SystemExit as exc:
    generated = None
    errors.append(f"skill/scripts/build_prompt.py cannot build PROMPT.md: {exc}")
except Exception as exc:  # noqa: BLE001
    generated = None
    errors.append(f"skill/scripts/build_prompt.py failed: {exc}")
if generated is not None:
    check(generated == prompt,
          "PROMPT.md differs from skill/scripts/build_prompt.py output; run python skill/scripts/build_prompt.py")

for path in sorted(ROOT.rglob("*.md")):
    if ".git" in path.parts:
        continue
    for target in re.findall(r"\]\(([^)\s]+)\)", path.read_text(encoding="utf-8")):
        if target.startswith(("http://", "https://", "#", "mailto:")) or "{" in target or "<" in target:
            continue
        resolved = (path.parent / target.split("#")[0]).resolve()
        check(resolved.exists(), f"{path.relative_to(ROOT)} links to {target}, which does not exist")

for rel in DOCS:
    for token in re.findall(r"`((?:skill|scripts|\.github)/[A-Za-z0-9._/-]+)`", read(rel)):
        if "<" in token or "*" in token:
            continue
        check((ROOT / token.rstrip("/")).exists(), f"{rel} names {token}, which does not exist")

case_ids = {c.get("id") for c in evals.get("cases", []) if isinstance(c, dict)}
for required in ("injected-override", "injected-standing-permission"):
    check(required in case_ids, f"Evaluation cases are missing {required}")

if errors:
    print("ORIGIN validation FAILED:")
    [print(" - " + e) for e in errors]
    sys.exit(1)
print("ORIGIN validation PASSED.")
print(f"Checked the six-stage skill, the standalone prompt outside the skill folder, {len(COMMANDS)} commands, "
      f"{len(SKILL_HOSTS)} host adapters with byte parity against the canonical skill, the OpenCode, Gemini CLI "
      f"and VS Code command files, the references, the evaluations, the Apache-2.0 license and NOTICE, the README, "
      f"version agreement, a whole-tree retired-license scan, an English-only scan, stale-path scans, reference and "
      f"command coverage, the untrusted-content rule, PROMPT.md against its build script, every markdown link and "
      f"every repository path named in the documentation. Run skill/scripts/sweep.py for the per-file sweep.")

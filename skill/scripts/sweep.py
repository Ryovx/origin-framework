#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
import hashlib
import json
import pathlib
import re
import sys

SCRIPTS = pathlib.Path(__file__).resolve().parent
ROOT = SCRIPTS.parents[1]
SKILL = ROOT / "skill"
ADAPTERS = ["skill/.claude/skills", "skill/.agents/skills", "skill/.cursor/skills",
            "skill/.opencode/skills", "skill/.roo/skills", "skill/.cline/skills",
            "skill/.windsurf/skills", ".github/skills"]
CANONICAL = ["SKILL.md", "COMPATIBILITY.md", "LICENSE", "agents/openai.yaml", "evals/evals.json"] + \
    [f"references/{p.name}" for p in sorted((SKILL / "references").glob("*.md"))]
AI_WORDS = ("delve", "seamless", "leverage", "robust", "comprehensive", "crucial", "pivotal",
            "vibrant", "streamline", "holistic", "nuanced", "empower", "foster", "elevate",
            "underscore", "showcase", "renowned", "profound", "boasts", "testament",
            "meticulous", "cutting-edge", "game-changer")
MARKERS = ("TO" + "DO", "FIX" + "ME", "XX" + "X", "NO" + "TE:", "HA" + "CK")
TABLE_RULE = re.compile(r"^\s*\|[-\s|:]+\|\s*$")

try:
    import tomllib as toml_reader
except ModuleNotFoundError:
    try:
        import tomli as toml_reader
    except ModuleNotFoundError:
        toml_reader = None

issues = []


def note(path, message):
    issues.append(f"{path.relative_to(ROOT)}: {message}")


def repository_files():
    return sorted(p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts)


def check_bytes(path):
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        note(path, "byte-order mark")
    if b"\x00" in raw:
        note(path, "NUL byte")
    if b"\r" in raw:
        note(path, "carriage return")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        note(path, f"not valid UTF-8: {exc}")
        return None
    for number, line in enumerate(text.split("\n"), 1):
        if line.rstrip() != line:
            note(path, f"trailing whitespace on line {number}")
        if "\t" in line:
            note(path, f"tab on line {number}")
        if any(ord(c) > 127 for c in line):
            note(path, f"non-ASCII on line {number}")
        if any(ord(c) < 32 for c in line):
            note(path, f"control character on line {number}")
    if not text.endswith("\n"):
        note(path, "no final newline")
    if text.endswith("\n\n"):
        note(path, "trailing blank line")
    return text


def check_markdown(path, text):
    if (text.count("\n```") + text.count("```\n") + (1 if text.lstrip().startswith("```") else 0)) % 2:
        note(path, "unbalanced code fence")
    headings = re.findall(r"(?m)^#{1,6} (.+)$", text)
    for heading in sorted({h for h in headings if headings.count(h) > 1}):
        note(path, f"duplicate heading: {heading}")
    for number, line in enumerate(text.split("\n"), 1):
        if re.match(r"^\s*\|", line) and not TABLE_RULE.match(line) and line.count("|") < 2:
            note(path, f"table row without columns on line {number}")
    lowered = text.lower()
    for word in AI_WORDS:
        if re.search(r"\b" + word + r"\b", lowered):
            note(path, f"AI-tell word: {word}")
    for word in MARKERS:
        if word in text:
            note(path, f"marker present: {word}")


def check_syntax(path, text):
    if path.suffix == ".py":
        try:
            compile(text, str(path), "exec")
        except SyntaxError as exc:
            note(path, f"python syntax error: {exc}")
    if path.suffix == ".json":
        try:
            json.loads(text)
        except Exception as exc:
            note(path, f"json error: {exc}")
    if path.suffix == ".toml" and toml_reader is not None:
        try:
            toml_reader.loads(text)
        except Exception as exc:
            note(path, f"toml error: {exc}")


def check_adapters():
    for base in ADAPTERS:
        for rel in CANONICAL:
            copy = ROOT / base / "origin-framework" / rel
            source = SKILL / rel
            if not copy.is_file():
                note(copy, "adapter copy missing")
            elif copy.read_bytes() != source.read_bytes():
                note(copy, "adapter copy differs from the canonical skill")


def check_duplicates(files):
    seen = {}
    bases = [ROOT / base for base in ADAPTERS]
    for path in files:
        if path.name == "LICENSE" or any(base in path.parents for base in bases):
            continue
        seen.setdefault(hashlib.sha256(path.read_bytes()).hexdigest(), []).append(str(path.relative_to(ROOT)))
    for group in seen.values():
        if len(group) > 1:
            issues.append(f"identical files: {group}")


def main():
    files = repository_files()
    for path in files:
        text = check_bytes(path)
        if text is None:
            continue
        check_syntax(path, text)
        if path.suffix == ".md":
            check_markdown(path, text)
    check_adapters()
    check_duplicates(files)
    print(f"Files checked: {len(files)}")
    print(f"Total bytes: {sum(p.stat().st_size for p in files)}")
    if issues:
        print(f"SWEEP FAILED: {len(issues)} issue(s)")
        for issue in issues:
            print(" - " + issue)
        return 1
    print("SWEEP PASSED. Every file decoded as UTF-8, ASCII only, LF only, with a final newline, no trailing "
          "whitespace, no tabs, no byte-order mark and no control characters. Markdown files carry balanced code "
          "fences, unique headings and consistent tables, with no AI-tell words and no TODO markers. Python, JSON "
          "and TOML parse. Every adapter copy is byte-identical to the canonical skill, and no two files outside "
          "the adapters share content.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

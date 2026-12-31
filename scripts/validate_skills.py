#!/usr/bin/env python3
"""
CI validator for ai-validator-skills repository.
Checks:
  1. catalog.json is valid JSON and every listed skill exists on disk.
  2. Every skills/*/SKILL.md on disk is registered in catalog.json.
  3. Every SKILL.md has valid YAML-like frontmatter (name, description, version, network, tags).
  4. Every SKILL.md includes required operational safety sections.
  5. Zero leaked private keys, API keys, or secret patterns.
"""

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog.json"
SKILLS_DIR = ROOT / "skills"

REQUIRED_FM_KEYS = {"name", "description", "version", "network", "tags"}
REQUIRED_SECTIONS = ["## When to Use", "## Safety Boundaries"]
SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"gho_[A-Za-z0-9]{20,}"),
    re.compile(r"0x[a-fA-F0-9]{64}"),
    re.compile(r"BEGIN (RSA|EC|OPENSSH) PRIVATE KEY"),
]

errors = []


def parse_frontmatter(text: str):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    fm = {}
    for line in text[4:end].splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm


def main():
    if not CATALOG.exists():
        print("FAIL: catalog.json missing")
        sys.exit(1)

    cat = json.loads(CATALOG.read_text(encoding="utf-8"))
    listed_paths = set()
    for item in cat.get("skills", []):
        rel = item.get("path", "")
        listed_paths.add(rel)
        p = ROOT / rel
        if not p.exists():
            errors.append(f"Catalog references missing file: {rel}")

    disk_skills = sorted(SKILLS_DIR.glob("*/SKILL.md"))
    if not disk_skills:
        errors.append("No skills/*/SKILL.md files found")

    for sp in disk_skills:
        rel = str(sp.relative_to(ROOT))
        if rel not in listed_paths:
            errors.append(f"Skill on disk not registered in catalog.json: {rel}")

        txt = sp.read_text(encoding="utf-8")
        fm = parse_frontmatter(txt)
        if not fm:
            errors.append(f"{rel}: missing or malformed YAML frontmatter")
        else:
            missing = REQUIRED_FM_KEYS - set(fm.keys())
            if missing:
                errors.append(f"{rel}: missing frontmatter keys {sorted(missing)}")

        for sec in REQUIRED_SECTIONS:
            if sec not in txt:
                errors.append(f"{rel}: missing required section '{sec}'")

        for pat in SECRET_PATTERNS:
            if pat.search(txt):
                errors.append(f"{rel}: potential secret/key matched pattern {pat.pattern}")

    if errors:
        print("VALIDATION FAILED:")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)

    print(f"OK: {len(disk_skills)} skills validated against catalog.json with 0 errors.")


if __name__ == "__main__":
    main()

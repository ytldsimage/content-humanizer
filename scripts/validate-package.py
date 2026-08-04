#!/usr/bin/env python3
"""Validate Humanizer's portable package surfaces without external dependencies."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SKILL = (ROOT / "SKILL.md").read_text()
README = (ROOT / "README.md").read_text()
PLUGIN = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())

# Progressive-disclosure reference files loaded on demand by SKILL.md.
REFERENCES = {
    "references/patterns.md": "the full 33-pattern catalog",
    "references/seo-preservation.md": "SEO and structure preservation",
    "references/voice.md": "voice calibration and personality",
    "references/detection.md": "false positives and human-writing signs",
    "references/examples.md": "standalone before/after rewrite examples",
}

# Per-file line budgets keep the always-loaded core lean and reference files portable.
LINE_BUDGETS = {
    "SKILL.md": 200,
    "references/patterns.md": 400,
    "references/seo-preservation.md": 200,
    "references/voice.md": 200,
    "references/detection.md": 200,
    "references/examples.md": 400,
}


def require(match: re.Match[str] | None, message: str) -> re.Match[str]:
    if match is None:
        raise SystemExit(message)
    return match


frontmatter = require(
    re.match(r"\A---\n(.*?)\n---\n", SKILL, re.DOTALL),
    "SKILL.md must start with YAML frontmatter",
).group(1)

for nonportable_key in ("compatibility:", "allowed-tools:"):
    if re.search(rf"(?m)^{re.escape(nonportable_key)}", frontmatter):
        raise SystemExit(f"Remove nonportable frontmatter key: {nonportable_key[:-1]}")

skill_version = require(
    re.search(r'(?m)^\s+version:\s*["\']([^"\']+)["\']\s*$', frontmatter),
    "SKILL.md metadata.version is missing",
).group(1)
readme_version = require(
    re.search(r"(?m)^- \*\*([0-9]+\.[0-9]+\.[0-9]+)\*\*", README),
    "README version history is missing",
).group(1)

versions = {skill_version, readme_version, str(PLUGIN.get("version", ""))}
if len(versions) != 1:
    raise SystemExit(f"Version mismatch: {sorted(versions)}")

# Every reference file must exist and be wired into SKILL.md's reference map.
for relpath in REFERENCES:
    if not (ROOT / relpath).exists():
        raise SystemExit(f"Missing reference file: {relpath}")
    if relpath not in SKILL:
        raise SystemExit(f"SKILL.md does not reference {relpath}")

# The numbered pattern catalog now lives in references/patterns.md.
patterns = (ROOT / "references" / "patterns.md").read_text()
pattern_numbers = [int(number) for number in re.findall(r"(?m)^### ([0-9]+)\. ", patterns)]
if pattern_numbers != list(range(1, 34)):
    raise SystemExit(f"Expected patterns 1-33 in references/patterns.md, found {pattern_numbers}")

readme_numbers = {int(number) for number in re.findall(r"(?m)^\| ([0-9]+) \|", README)}
if readme_numbers != set(range(1, 34)):
    raise SystemExit("README pattern table must contain patterns 1-33")

for relpath, budget in LINE_BUDGETS.items():
    lines = len((ROOT / relpath).read_text().splitlines())
    if lines > budget:
        raise SystemExit(f"{relpath} has {lines} lines, over its {budget}-line budget")

print(f"Humanizer package v{skill_version} is valid")

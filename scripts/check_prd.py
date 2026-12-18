#!/usr/bin/env python3
"""Validate PRD document contracts.

Checks that work in a fresh clone:
- BACKLOG.md has '## Priority tasks' and '## Roadmap' and keeps the task shape Daily Compass parses;
- relative Markdown links and local '#anchor' links point to existing files and headings;
- README.md keeps the canonical '## Shared Goals Repository Map' heading;
- no document references removed files.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ["README.md", "BACKLOG.md", "HISTORY.md", "RESEARCH.md", "AGENTS.md"]
TASK_LINES = ["- Owner:", "- Goal:", "- Next step:", "- Acceptance:", "- Link:"]
REMOVED = ["IMPLEMENTATION.md", "ACCEPTANCE.md"]
REPO_MAP_HEADING = "## Shared Goals Repository Map"


def github_slug(heading: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", heading)
    text = re.sub(r"[`*_~]", "", text).strip().lower()
    text = re.sub(r"[^\w\s-]", "", text)
    return re.sub(r"\s+", "-", text)


def collect_anchors(path: Path) -> set[str]:
    anchors: set[str] = set()
    counts: dict[str, int] = {}
    in_fence = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
        if not m:
            continue
        slug = github_slug(m.group(1))
        n = counts.get(slug, 0)
        counts[slug] = n + 1
        anchors.add(slug if n == 0 else f"{slug}-{n}")
    return anchors


def check_backlog() -> list[str]:
    text = (ROOT / "BACKLOG.md").read_text(encoding="utf-8")
    h2s = re.findall(r"(?m)^##\s+(.+?)\s*$", text)
    if h2s != ["Priority tasks", "Roadmap"]:
        return [
            f"BACKLOG.md must have exactly '## Priority tasks' and '## Roadmap', found: {h2s}"
        ]
    start = re.search(r"^##\s+Priority tasks\s*$", text, flags=re.M)
    roadmap_start = re.search(r"^##\s+Roadmap\s*$", text, flags=re.M)
    assert start is not None and roadmap_start is not None
    block = text[start.end() : roadmap_start.start()]
    errors: list[str] = []
    tasks = [s for s in re.split(r"(?m)^###\s+", block) if s.strip()]
    if not tasks:
        errors.append("BACKLOG.md has no tasks under '## Priority tasks'")
    for task in tasks:
        title = task.splitlines()[0].strip()
        if re.search(r"\]\([^)]+\)", title):
            errors.append(f"task heading must be plain text: '{title}'")
        body = [line for line in task.splitlines()[1:] if line.strip()]
        for prefix in TASK_LINES:
            if not any(line.startswith(prefix) for line in body):
                errors.append(f"task '{title}' missing line '{prefix}'")
        extra = [line for line in body if not any(line.startswith(p) for p in TASK_LINES)]
        if extra:
            errors.append(f"task '{title}' has lines outside the five-line format")
    roadmap = [
        line for line in text[roadmap_start.end() :].splitlines() if line.strip()
    ]
    if not roadmap:
        errors.append("BACKLOG.md has no lines under '## Roadmap'")
    for line in roadmap:
        if not re.match(r"^- \S.+", line) or "](#" in line:
            errors.append(f"roadmap line must be one plain '- ' line: '{line}'")
    return errors


def check_links(name: str, anchor_cache: dict[Path, set[str]]) -> list[str]:
    errors: list[str] = []
    src = ROOT / name
    text = src.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)]+)\)", text):
        if re.match(r"^[a-z]+:", target):
            continue
        if target.startswith("#"):
            target_path, anchor = src, target[1:]
        else:
            parts = target.split("#", 1)
            target_path = ROOT / parts[0]
            anchor = parts[1] if len(parts) == 2 else None
            if not target_path.exists():
                errors.append(f"{name}: broken link to '{parts[0]}'")
                continue
        if anchor is not None and target_path.suffix == ".md":
            anchors = anchor_cache.setdefault(target_path, collect_anchors(target_path))
            if anchor not in anchors:
                errors.append(f"{name}: broken anchor '#{anchor}' in '{target_path.name}'")
    return errors


def main() -> int:
    errors = check_backlog()
    anchor_cache: dict[Path, set[str]] = {}
    for name in DOCS:
        path = ROOT / name
        if not path.exists():
            errors.append(f"missing document {name}")
            continue
        errors += check_links(name, anchor_cache)
        text = path.read_text(encoding="utf-8")
        for removed in ([] if name == "HISTORY.md" else REMOVED):
            if removed in text:
                errors.append(f"{name} references removed file {removed}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if REPO_MAP_HEADING not in readme:
        errors.append(f"README.md missing '{REPO_MAP_HEADING}'")
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("prd check ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

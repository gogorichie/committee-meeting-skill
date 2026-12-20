#!/usr/bin/env python3
"""Check skill metadata and local Markdown links.

Usage: python3 tests/validate_repo.py [repo-root]
Prints one line per problem, starting with the file, and exits 1 if any are found.
"""
import re
import sys
from pathlib import Path

import yaml

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
SKIP_DIRS = {".git", "node_modules", "private", "output"}


def slug(heading):
    # GitHub-style anchor: lowercase, drop punctuation, spaces become hyphens.
    text = re.sub(r"[`*_]", "", heading.strip().lower())
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def anchors(md_path):
    found = set()
    in_code = False
    for line in md_path.read_text(encoding="utf-8").splitlines():
        if line.lstrip().startswith("```"):
            in_code = not in_code
        elif not in_code and (m := re.match(r"#{1,6}\s+(.*?)\s*#*\s*$", line)):
            found.add(slug(m.group(1)))
    return found


def check_skill(skill_dir, root, errors):
    skill_md = skill_dir / "SKILL.md"
    rel = skill_md.relative_to(root)
    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{rel}: missing YAML frontmatter between --- lines")
        return
    try:
        meta = yaml.safe_load(m.group(1))
    except yaml.YAMLError as e:
        errors.append(f"{rel}: frontmatter is not valid YAML: {e}".replace("\n", " "))
        return
    if not isinstance(meta, dict):
        errors.append(f"{rel}: frontmatter must be a mapping")
        return
    name = meta.get("name")
    for field in ("name", "description"):
        if not isinstance(meta.get(field), str) or not meta[field].strip():
            errors.append(f"{rel}: frontmatter needs a non-empty '{field}'")
    if isinstance(name, str):
        if not NAME_RE.match(name) or len(name) > 64:
            errors.append(f"{rel}: name '{name}' must be lowercase letters, digits and hyphens, at most 64 characters")
        if name != skill_dir.name:
            errors.append(f"{rel}: name '{name}' does not match folder '{skill_dir.name}'")
    desc = meta.get("description")
    if isinstance(desc, str) and len(desc) > 1024:
        errors.append(f"{rel}: description is {len(desc)} characters; the limit is 1024")

    agent = skill_dir / "agents" / "openai.yaml"
    if not agent.exists():
        return
    arel = agent.relative_to(root)
    try:
        data = yaml.safe_load(agent.read_text(encoding="utf-8"))
    except yaml.YAMLError as e:
        errors.append(f"{arel}: not valid YAML: {e}".replace("\n", " "))
        return
    iface = data.get("interface") if isinstance(data, dict) else None
    if not isinstance(iface, dict):
        errors.append(f"{arel}: needs an 'interface' mapping")
        return
    for field in ("display_name", "short_description", "default_prompt"):
        if not isinstance(iface.get(field), str) or not iface[field].strip():
            errors.append(f"{arel}: interface needs a non-empty '{field}'")
    prompt = iface.get("default_prompt")
    if isinstance(prompt, str) and isinstance(name, str) and f"${name}" not in prompt:
        errors.append(f"{arel}: default_prompt must mention ${name}")


def check_links(md_path, root, errors):
    rel = md_path.relative_to(root)
    in_code = False
    for n, line in enumerate(md_path.read_text(encoding="utf-8").splitlines(), 1):
        if line.lstrip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        for target in LINK_RE.findall(re.sub(r"`[^`]*`", "", line)):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                continue  # http, mailto and other external links are not checked
            path_part, _, anchor = target.partition("#")
            dest = (md_path.parent / path_part).resolve() if path_part else md_path
            if not dest.exists():
                errors.append(f"{rel}:{n}: broken link '{target}' (no file at {path_part})")
            elif anchor and dest.suffix == ".md" and anchor.lower() not in anchors(dest):
                errors.append(f"{rel}:{n}: broken link '{target}' (no heading '#{anchor}')")


def main(root):
    root = Path(root).resolve()
    errors = []
    skills = sorted((root / "skills").glob("*/SKILL.md"))
    if not skills:
        errors.append("skills/: no */SKILL.md found")
    for skill_md in skills:
        check_skill(skill_md.parent, root, errors)
    for md in sorted(root.rglob("*.md")):
        if not SKIP_DIRS.intersection(md.relative_to(root).parts):
            check_links(md, root, errors)
    for e in errors:
        print(e)
    if not errors:
        print("OK: skill metadata and local links are valid.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent))

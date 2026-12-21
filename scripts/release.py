"""Build a reviewed skill from Git. Only --draft or --publish can write to GitHub."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo

import yaml

NAME = "committee-meeting-skill"
ROOT = Path("skills") / NAME
REPO = os.getenv("GITHUB_REPOSITORY", "gogorichie/committee-meeting-skill")
NUMBER = r"(?:0|[1-9][0-9]*)"
VERSION = re.compile(rf"v{NUMBER}\.{NUMBER}\.{NUMBER}(?:-rc\.[1-9][0-9]*)?")
# Review each new public file before including it. Never walk the working folder.
FILES = (
    "SKILL.md", "LICENSE", "PRIVACY.md", "agents/openai.yaml",
    "assets/profile.example.yaml",
    "references/confidentiality.md", "references/continuity.md", "references/format.md",
    "references/follow-ups.md", "references/profiles.md",
    "references/motions.md", "references/validation.md",
    "references/local/.gitignore", "references/local/README.md",
    "scripts/validate_docx.py",
)


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def validate(folder, license_text):
    front = (folder / "SKILL.md").read_text().split("---", 2)
    if len(front) != 3 or front[0] or not front[2].strip():
        raise ValueError("Missing SKILL.md frontmatter or instructions")
    meta = yaml.safe_load(front[1])
    ui = yaml.safe_load((folder / "agents/openai.yaml").read_text())["interface"]
    if meta.get("name") != folder.name or not meta.get("description", "").strip():
        raise ValueError("Invalid skill name or description")
    if not ui.get("display_name") or not ui.get("short_description") or (
        "$" + NAME not in ui.get("default_prompt", "").split()
    ):
        raise ValueError("Invalid agents/openai.yaml metadata")
    if (folder / "LICENSE").read_bytes() != license_text or b"MIT License" not in license_text:
        raise ValueError("Packaged MIT license must match the repository license")
    for page in folder.rglob("*.md"):
        for link in re.findall(r"\]\(([^)]+)\)", page.read_text()):
            target = link.partition("#")[0]
            if not target or target.startswith(("https://", "http://")):
                continue
            path = (page.parent / target).resolve()
            if not path.is_relative_to(folder.resolve()) or not path.is_file():
                raise ValueError(f"{page.name} has an invalid package link to {link}")


def package(revision, tag, output):
    listing = git("ls-tree", "-r", "-z", revision, "--", str(ROOT))
    modes = {}
    for entry in listing.rstrip("\0").split("\0"):
        info, path = entry.split("\t", 1)
        modes[Path(path).relative_to(ROOT).as_posix()] = info.split()[0]
    if set(modes) != set(FILES) or set(modes.values()) - {"100644", "100755"}:
        raise ValueError("Skill tree differs from the reviewed list of regular files")
    target = output / f"{NAME}-{tag}.zip"
    with TemporaryDirectory(dir=output) as tmp:
        archive = Path(tmp) / target.name
        with ZipFile(archive, "w") as z:
            for filename in FILES:
                data = subprocess.check_output(["git", "show", f"{revision}:{ROOT}/{filename}"])
                # Use fixed metadata so reruns produce the same bytes.
                item = ZipInfo(f"{NAME}/{filename}")
                item.external_attr = int(modes[filename], 8) << 16
                z.writestr(item, data)
        with ZipFile(archive) as z:
            if z.namelist() != [f"{NAME}/{name}" for name in FILES] or z.testzip():
                raise ValueError("Invalid ZIP contents")
            z.extractall(tmp)
        validate(Path(tmp) / NAME, subprocess.check_output(["git", "show", f"{revision}:LICENSE"]))
        archive.replace(target)
    return target


def notes(revision, previous):
    span = f"refs/tags/{previous}..{revision}" if previous else revision
    groups = {key: [] for key in ("Breaking changes", "New features", "Fixes", "Other changes")}
    base = f"https://github.com/{REPO}"
    log = git("log", "--no-merges", "--format=%H%x00%s%x00%b%x00", span)
    fields = log.removesuffix("\0").split("\0") if log else []
    for i in range(0, len(fields), 3):
        sha, title, body = fields[i:i+3]
        sha = sha.strip()
        match = re.match(r"^(\w+)(?:\([^)]+\))?(!)?:\s+", title)
        if (match and match[2]) or re.search(r"^BREAKING[ -]CHANGE:", body, re.M):
            group = "Breaking changes"
        elif match and match[1] in ("feat", "fix"):
            group = "New features" if match[1] == "feat" else "Fixes"
        else:
            group = "Other changes"
        groups[group].append(f"- {title} ([{sha[:7]}]({base}/commit/{sha}))")
    lines = [f"Built from [{revision[:12]}]({base}/commit/{revision})."]
    if previous:
        lines.append(f"[Changes since {previous}]({base}/compare/{previous}...{revision})")
    else:
        lines.append("First release.")
    for group, items in groups.items():
        if items:
            lines.extend(["", f"## {group}", "", *items])
    return "\n".join(lines) + "\n"


def next_tag(revision):
    """Return the tag for a scheduled release, or None if the revision is already tagged."""
    if any(VERSION.fullmatch(t) for t in git("tag", "--points-at", revision).splitlines()):
        return None
    finals = [t for t in git("tag", "--list", "v*").splitlines()
              if VERSION.fullmatch(t) and "-rc." not in t]
    if not finals:
        return "v1.0.0"
    major, minor, patch = max(tuple(map(int, t[1:].split("."))) for t in finals)
    return f"v{major}.{minor}.{patch + 1}"


def gh(*args):
    return subprocess.check_output(["gh", *args], text=True)


def releases():
    page = 1
    while True:
        batch = json.loads(gh("api", f"repos/{REPO}/releases?per_page=100&page={page}"))
        yield from batch
        if len(batch) < 100:
            break
        page += 1


def draft(tag, revision, archive, note_file, existing, publish=False):
    if existing:
        if not existing["draft"]:
            print("Release is already published. Leaving it unchanged.")
            return
        if existing["target_commitish"] != revision:
            raise ValueError("Draft target differs from the checked revision. Inspect it manually.")
        for asset in existing["assets"]:
            if asset["name"] == archive.name:
                if asset["state"] != "uploaded":
                    raise ValueError("Inspect the unfinished upload before retrying")
                break
        else:
            # Resume a failed upload without replacing notes or other assets.
            gh("release", "upload", tag, str(archive), "--repo", REPO)
        if publish:
            gh("release", "edit", tag, "--repo", REPO, "--draft=false")
        else:
            print("Draft and asset exist. Leaving the draft for review.")
        return
    args = ["release", "create", tag, str(archive), "--repo", REPO,
            *([] if publish else ["--draft"]), "--verify-tag", "--target", revision, "--title", f"Committee Meeting Skill {tag}",
            "--notes-file", str(note_file)]
    if "-rc." in tag:
        args.append("--prerelease")
    print(gh(*args))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tag", nargs="?", help="vMAJOR.MINOR.PATCH or vMAJOR.MINOR.PATCH-rc.N")
    parser.add_argument("--output", type=Path, default=Path("output"))
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--draft", action="store_true", help="Create a draft for a pushed tag")
    mode.add_argument("--publish", action="store_true", help="Publish a release for a pushed tag")
    mode.add_argument("--previous", help="Previous release tag for a local dry run")
    mode.add_argument("--next", action="store_true",
                      help="Print the next patch tag for HEAD, or nothing if HEAD is tagged")
    args = parser.parse_args()
    if args.next:
        print(next_tag(git("rev-parse", "HEAD")) or "")
        return
    online = args.draft or args.publish
    if not VERSION.fullmatch(args.tag):
        parser.error("Invalid release tag")
    revision = git("rev-parse", "HEAD")
    previous = args.previous
    existing = None
    if online:
        if git("rev-parse", f"refs/tags/{args.tag}^{{commit}}") != revision:
            parser.error("Tag does not point to HEAD")
        subprocess.run(["git", "merge-base", "--is-ancestor", revision, "origin/main"], check=True)
        reachable = set(git("tag", "--merged", revision).splitlines())
        history = list(releases())
        existing = next((r for r in history if r["tag_name"] == args.tag), None)
        candidates = [r for r in history if not r["draft"] and r["tag_name"] != args.tag
                      and VERSION.fullmatch(r["tag_name"]) and r["tag_name"] in reachable]
        if candidates:
            previous = max(candidates, key=lambda r: r["published_at"])["tag_name"]
    if previous:
        if not VERSION.fullmatch(previous) or previous == args.tag:
            parser.error("Invalid previous release tag")
        subprocess.run(["git", "merge-base", "--is-ancestor", f"refs/tags/{previous}", revision],
                       check=True)
    args.output.mkdir(exist_ok=True, parents=True)
    archive = package(revision, args.tag, args.output)
    note_file = archive.with_suffix(".md")
    note_file.write_text(notes(revision, previous))
    print(f"{revision}\n{hashlib.sha256(archive.read_bytes()).hexdigest()}  {archive}\n{note_file}")
    if online:
        draft(args.tag, revision, archive, note_file, existing, args.publish)


if __name__ == "__main__":
    main()

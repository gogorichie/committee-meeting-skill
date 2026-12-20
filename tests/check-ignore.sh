#!/usr/bin/env bash
# Checks that private and generated files stay out of Git, and that safe made-up files can still be added.
set -u
cd "$(git rev-parse --show-toplevel)"
fail=0

private=(
  skills/committee-meeting-skill/references/local/garden-club.md
  skills/committee-meeting-skill/references/local/profile.yaml
  private/2026-03-09-agenda.md
  private/contacts.csv
  output/minutes.pdf
  "2026-03-09 Minutes.docx"
  "~\$minutes.docx"
  page-1.png
  minutes-preview.png
  meeting.vtt
  recording.m4a
  examples/sample-meeting/private/test.md
  tests/fixtures/output/test.docx
)
safe=(
  skills/committee-meeting-skill/references/local/README.md
  skills/committee-meeting-skill/references/local/.gitignore
  skills/committee-meeting-skill/references/format.md
  skills/committee-meeting-skill/assets/profile.example.yaml
  skills/committee-meeting-skill/assets/minutes-template.dotx
  examples/sample-meeting/transcript.md
  examples/sample-meeting/sample.docx
  tests/fixtures/broken-margins.docx
  tests/fixtures/meeting.vtt
)

for p in "${private[@]}"; do
  git check-ignore -q --no-index "$p" || { echo "Not ignored, but should be: $p"; fail=1; }
done
for p in "${safe[@]}"; do
  git check-ignore -q --no-index "$p" && { echo "Ignored, but should be allowed: $p"; fail=1; }
done

# The name list folder must stay protected when the skill is copied into another repository.
# Only its .gitignore and README are copied, so real name lists never leave this folder.
tmp=$(mktemp -d)
mkdir -p "$tmp/committee-meeting-skill/references/local"
cp skills/committee-meeting-skill/references/local/{.gitignore,README.md} "$tmp/committee-meeting-skill/references/local/"
git -C "$tmp" init -q
l=committee-meeting-skill/references/local
git -C "$tmp" check-ignore -q --no-index "$l/garden-club.md" || { echo "Copied skill: name lists are not ignored"; fail=1; }
for p in "$l/README.md" "$l/.gitignore"; do
  git -C "$tmp" check-ignore -q --no-index "$p" && { echo "Copied skill: $p is ignored, but should be allowed"; fail=1; }
done
rm -rf "$tmp"

# A file added with "git add -f" skips .gitignore. Catch it here, since release packages come from tracked files.
forced=$(git ls-files -ci --exclude-standard)
[ -n "$forced" ] && { echo "Tracked files that match private rules:"; echo "$forced"; fail=1; }

[ "$fail" = 0 ] && echo "OK: private files are ignored and safe files can be added."
exit "$fail"

# Ship It

The [release workflow](.github/workflows/release.yml) tests, builds and **publishes** a release. There is no draft step, so anything on `main` can ship on the next run. A tag is public as soon as it is pushed. Use a local dry run to check a change before it merges.

## Choose a version

Use [Semantic Versioning](https://semver.org/) for the behavior people rely on. This includes the default output, supported inputs, configuration and install paths. Use the largest change in the release.

| Change | When to use it | Example |
| --- | --- | --- |
| Patch | Restore documented behavior without requiring an update to user settings. | Correct a vote tally or fix a clipped footer. |
| Minor | Add an optional feature that keeps old prompts and settings working. | Support an extra output format on request. |
| Major | Require users to change an existing prompt, file layout or setting. | Change the default from Word to PDF or rename a required setting. |

Use a tag like `v1.2.3` or `v1.2.3-rc.1`. These are examples. Candidates start at 1. The workflow accepts only these two patterns. Never move an existing release tag. If a version needs a fix, cut a new one.

## Test without publishing

Start from a clean checkout of the reviewed commit. Follow [the contributor setup](CONTRIBUTING.md#check-your-change) first. Use full Git history for the notes.

```bash
git status --short
git rev-parse HEAD
python scripts/release.py v1.0.0-rc.1
python -m zipfile -l output/committee-meeting-skill-v1.0.0-rc.1.zip
```

This creates a local ZIP and a Markdown preview in `output/`. It prints the revision and ZIP checksum. It creates no tags or GitHub releases. For a later release, add `--previous v1.0.0` using the last published tag in this branch's history. Without that flag a dry run previews the first release.

The script reads the skill from the commit. An unexpected file, missing file or symbolic link in the skill stops the build. Review changes to `FILES` in [the script](scripts/release.py) when adding support files. The script extracts into a clean directory, checks the contents, links, metadata and MIT license, and keeps the local name-list safeguards. Never zip a working folder.

## Check a candidate

1. Compare the ZIP contents with the reviewed skill. Check for personal details, private records, fixtures and generated files. Verify the license and local ignore rules. Keep any sensitive findings private.
2. Extract into an empty directory. Follow [the install and verification steps](README.md#install-the-skill) with that copy. Run the [five fictional checks](tests/release-scenarios.md) and record the exact commit, checksum, platform, results and any failures on the release PR. Retest after fixes.
3. For v1.0.0, check the live issues on [the roadmap](https://github.com/gogorichie/committee-meeting-skill/issues/6). Verify the other ten blockers, including the private history review and the full behavior tests. Record the package checks on [the packaging issue](https://github.com/gogorichie/committee-meeting-skill/issues/22). Hold public distribution until all blockers are resolved and verified.
4. Review [Unreleased](CHANGELOG.md#unreleased), prepare the dated entry in the release PR and confirm the final revision on `main`. Repeat the dry run on that revision.

## Tag a release by hand

A maintainer with permission to push tags can tag the reviewed commit. These commands use example values. Set the actual tag and full reviewed commit ID first.

```bash
git fetch origin main --tags
git merge-base --is-ancestor "$REVISION" origin/main &&
  git tag -a "$TAG" "$REVISION" -m "Release $TAG" &&
  git push origin "refs/tags/$TAG"
```

GitHub Actions runs the privacy checks and offline tests, verifies the tag points to a commit on `main`, builds the ZIP and publishes the release. Candidates are marked as pre-releases. The job uses GitHub CLI and needs write access to repository contents.

The notes cover non-merge commits since the most recently published supported tag reachable from the revision. For a first release they cover all such commits. Conventional Commit subjects with `!` or a `BREAKING CHANGE:` footer take priority. Other commits appear under features, fixes or other changes. Each links to its commit.

Rerunning the same workflow leaves published releases alone. It can finish a draft left by an earlier failed run by attaching the missing ZIP and publishing it. Inspect any incomplete upload or unexpected target manually. Never overwrite a published asset.

## Weekly and manual releases

The workflow also runs every Sunday at 6 PM Central Standard Time. GitHub schedules in UTC, so it runs at 7 PM during daylight time. It can start a few minutes late. You can also start it from the **Actions** tab with **Run workflow** on `main`.

These runs tag the newest commit on `main` and publish it. They pick the next patch version, such as `v1.0.4` after `v1.0.3`. The first one is `v1.0.0`. Type a tag to choose a minor, major or candidate version instead. If `main` already has a release tag, the scheduled run does nothing. Every release is public right away, so keep `main` ready to ship.

## Check a published release

Check the release points to the expected commit. Compare the downloaded ZIP checksum with a dry run. Edit the generated notes for clarity, remove duplicates and include migration steps. If a release has a problem, ship a fix in a new version. If the workflow fails, inspect the job log and any leftover draft before retrying. Users can [roll back](https://gogorichie.github.io/committee-meeting-skill/guide.html#updates) to a previous clean ZIP.

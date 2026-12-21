# Contributing

Start with [the roadmap](https://github.com/gogorichie/committee-meeting-skill/issues/6) and [repository guidance](AGENTS.md). Pick a small change and explain which problem it solves.

## Where to work

- [SKILL.md](skills/committee-meeting-skill/SKILL.md) holds the main workflow. Put detailed rules and examples in [references](skills/committee-meeting-skill/references). Link them from the step that uses them.
- Keep [OpenAI settings](skills/committee-meeting-skill/agents/openai.yaml) in sync with the skill name and purpose.
- Write short sentences at about an eighth-grade reading level. Keep updates, decisions and next steps clear. Preserve user corrections and never turn discussion into approval.
- Add fictional cases in [examples](examples) and checks in [tests](tests). If you add a file to the skill, review the public file list in [the release script](scripts/release.py).

## Protect meeting records

Use invented names and facts in every issue, test and pull request. Never include real transcripts, contact details, credentials, confidential attachments or document previews. Keep private files and outputs in the [locations Git ignores](skills/committee-meeting-skill/PRIVACY.md). Check the staged diff before pushing. When reporting a bug, include the platform, version and expected result. For a feature, describe the need and how to tell it works.

## Check your change

Run these commands from the repository root using Git, Bash and Python 3.11 or newer. Install the YAML parser in a virtual environment.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
git diff --check
bash tests/check-ignore.sh
python -B -m unittest discover -s tests -p 'test_release.py' -v
```

- Run the [sample meeting](examples/sample-meeting/README.md) and any relevant [accuracy cases](examples/record-accuracy/README.md). Compare decisions, amounts, owners and dates. Keep test connections offline. Use simulated tools for follow-ups.
- If the output changes, render representative DOCX files with LibreOffice or a document renderer. Inspect each page for clipping, blank pages, awkward breaks and correct draft footers. Check that the general copy contains no restricted details.
- Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/), such as `fix: keep the original motion outcome` or `feat: add a vote summary`. Update [Unreleased](CHANGELOG.md#unreleased) for user-facing changes.
- If Codex, ChatGPT, or another OpenAI tool helped create the change, end each affected commit message with the trailer `AI-Tool: Codex`. Leave a blank line before the trailers.
- After committing locally, run `python scripts/release.py v1.0.0-rc.1` as a dry run. It reads the committed revision. It checks the packaged references, YAML, skill name and license. Review the ZIP contents and generated notes in `output/`.

Open a pull request against `main`. Link the issue and state what you checked, what passed and what you could not test. See [the release guide](RELEASING.md) for version and publishing steps.

## Dependency updates

[Dependabot](.github/dependabot.yml) checks GitHub Actions and [Python release tools](requirements.txt) on the first day of each month at 8 a.m. Central time. It groups available version updates into one pull request. Keep Python version pins in that file so contributors and the release workflow use the same versions. Review the upstream changes and run the checks above before merging an update.

## GitHub Pages guide

The public guide lives in [docs/index.html](docs/index.html). It needs no build step.
Serve the site locally with `python3 -m http.server 8000 --bind 127.0.0.1 --directory docs`.
Check the assistant guides, ZIP link, example topics and copy button on narrow and wide screens.

In **Settings → Pages**, select **GitHub Actions** as the source. The [Pages workflow](.github/workflows/pages.yml) publishes only `docs/` when that folder or the workflow changes on `main`. To redeploy, open **Actions → Deploy GitHub Pages → Run workflow** and select `main`.

Keep asset paths relative so they work under the repository name. When updating the
featured release, change both the ZIP link and the displayed version in the guide.

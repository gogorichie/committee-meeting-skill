# Tests

Run these checks before you open a pull request. GitHub runs the same checks on every pull request in [validate.yml](../.github/workflows/validate.yml).

## Set up once

You need Python 3 and Node.js.

```sh
pip install pyyaml python-docx
```

## Run the checks

```sh
python3 tests/validate_repo.py             # skill name, frontmatter, openai.yaml, local links
python3 tests/test_validate_repo.py        # proves the check above catches mistakes
npx --yes markdownlint-cli2@0.25.0 "**/*.md"   # Markdown style
python3 tests/test_validate_docx.py        # Word format check on a good and a broken sample
python3 tests/test_check_cross_org.py      # cross-organization check
python3 tests/test_mock_followups.py       # simulated follow-up calls and rejected logs
bash tests/check-ignore.sh                 # private files stay out of Git
```

Each failure names the file, and the line when there is one. For example, a misspelled link in `SKILL.md` prints `skills/committee-meeting-skill/SKILL.md:27: broken link 'references/layout.md'`.

The link check covers links to files and headings inside this repository. It skips web links, since outside sites can be down for a while.

## Check a Word file

[validate_docx.py](../skills/committee-meeting-skill/scripts/validate_docx.py) compares a minutes file to the [visual specifications](../skills/committee-meeting-skill/references/format.md#visual-specifications).

```sh
python3 skills/committee-meeting-skill/scripts/validate_docx.py minutes.docx --date "May 5, 2026"
```

It checks the page, margins, fonts, spacing, title, headings and footer. It finds the draft label on its own, or you can add `--draft`. It does not limit length, since meetings with a lot of business can run past two pages.

## Look at the pages

The format check cannot see clipping, blank pages or awkward page breaks. Render the file and look at each page.

```sh
python3 tests/test_validate_docx.py --write output/samples   # optional: make sample files
cd output/samples
soffice --headless --convert-to pdf good.docx
pdftoppm -r 60 -png good.pdf page
```

Open each `page-*.png`. Look for cut-off text, empty pages, a heading alone at the bottom of a page, and a footer that is missing on any page. If you cannot render the file, say so: write "pages not visually checked" in the pull request or results.

Keep previews in `output/`. Git ignores `output/`, `.pdf` and `page-*.png`, so previews stay out of the repository.

## Check behavior

[EVALUATION.md](EVALUATION.md) explains how to run the made-up meetings and grade the drafts. Results are in [results/](results/).

Run the [optional follow-up cases](follow-ups.md) with the offline simulator to check summaries, distribution, tasks and scheduling.

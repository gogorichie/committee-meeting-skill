# Repository guidance

- Keep the minutes concise: updates, decisions, and next actions.
- Write documentation at an eighth-grade reading level.
- Follow Conventional Commits for every commit, such as `feat: add a minutes example` or `fix: preserve confirmed name spellings`.
- When Codex, ChatGPT, or another OpenAI tool helps create a change, add `AI-Tool: Codex` once as a trailer at the end of each affected commit message. Leave a blank line before the trailers.
- Keep the skill in `skills/committee-meeting-skill` and keep its UI metadata consistent with its instructions.
- Preserve explicit user corrections and distinguish discussion from approval.
- Keep real names in `skills/committee-meeting-skill/references/local/` and other real meeting files in `private/`. Git ignores both. Use made-up people in examples.
- Run `tests/check-ignore.sh` after changing `.gitignore`.
- Do not commit actual meeting records, transcripts, email addresses, credentials, or generated document previews.
- Validate YAML frontmatter, names, and relative reference paths after edits with the checks in `tests/README.md`. For document output changes, run `scripts/validate_docx.py`, then render and inspect representative pages.
- After changing the skill's instructions, rerun the behavior tests in `tests/EVALUATION.md` and record the results.
- Label every pull request with the AI tool that worked on it: `Claude` for Claude, `Codex` for Codex, ChatGPT, or other OpenAI tools, and `Copilot` for GitHub Copilot. Add more than one label if more than one tool worked on it.

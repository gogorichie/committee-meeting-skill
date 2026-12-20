# Committee Meeting Skill

Create short, clear meeting minutes from transcripts or notes. With just an agenda, start with a draft outline. Each topic explains the update, decision, and next action.

Use the same clean structure for any committee, board, task force, project team, or organization. The skill takes the meeting name, people, roles, and traditions from your current sources.

## What it does

- Follows the meeting agenda and adapts section names to the meeting.
- Includes prayers, traditions and reports only when the sources show they took place.
- Records who led the meeting, attendance, quorum, guests, motions, votes, decisions, and closing time.
- Notes a closed session without recording what was said, and makes a separate confidential record when you ask.
- Keeps important costs and dates.
- Names action owners when they are known.
- Leaves out jokes, repeated discussion, and personal remarks.
- Uses confirmed names and preserves corrections across revisions.
- Checks the draft against the meeting record before delivery, including votes, spending limits and who can act.
- Checks your own name list so misheard names are spelled right.
- Creates an editable Word document and checks its page layout.

The two-page length is a goal. Longer meetings may need more space.

## Privacy

Meeting records often hold private details. Before you upload any:

- Use a workspace your organization approves. The app you use, such as Claude or ChatGPT, decides who can see your files and how long they are kept.
- Remove details the minutes do not need, such as phone numbers or health details.
- Keep closed-session records apart. The skill can make a separate confidential record when you ask.
- Read the minutes before you share them. The skill sends email, creates tasks, or changes calendars only when you ask.
- Never post real meeting data in public issues, pull requests, or test files.

Read the full [privacy guide](skills/committee-meeting-skill/PRIVACY.md) before using real records.

## Use it

The skill works with both Claude and OpenAI.

- **Claude:** Add the `skills/committee-meeting-skill` folder as a skill in Claude or Claude Code.
- **OpenAI:** Add the same folder as a skill in Codex or ChatGPT. The `agents/openai.yaml` file sets the display name and default prompt.

Then ask:

> Use committee-meeting-skill to create minutes from this agenda and transcript. Keep the updates brief and include decisions and next actions.

## Keep a name list

Transcripts often mishear names. Add a file for your group to `skills/committee-meeting-skill/references/local/`. Put real agendas and transcripts in a `private/` folder. The [folder guide](skills/committee-meeting-skill/references/local/README.md) shows the format. Git ignores your files there, so real names stay off GitHub.

## Try the samples

The [sample meeting](examples/sample-meeting/README.md) is made up. Give the skill its agenda and transcript, then use the checklist to review the result. The [bad vote count test](examples/vote-count-mismatch/README.md) checks that the skill asks about a vote total that doesn't fit attendance.

The [record accuracy cases](examples/record-accuracy/README.md) cover absent chairs, skipped agenda items, conflicting sources, corrections and amended motions.

## Prove it works

- [Behavior tests](tests/EVALUATION.md) run five made-up meetings, from a church committee to a school board, and grade each draft against expected facts. [Results](tests/results/) record what passed on each tested version.
- [validate_docx.py](skills/committee-meeting-skill/scripts/validate_docx.py) checks a Word file's page setup, fonts, spacing and footer.
- Every pull request runs the [repository checks](tests/README.md): skill metadata, Markdown, links, Word formatting and private files.

The skill uses a Word document skill when one is available. Otherwise, it uses python-docx to make the Word file. It only sends email or creates tasks when you ask it to.

## Files

- [Skill instructions](skills/committee-meeting-skill/SKILL.md)
- [Accuracy check](skills/committee-meeting-skill/references/validation.md)
- [Motions and voting](skills/committee-meeting-skill/references/motions.md)
- [Minutes layout](skills/committee-meeting-skill/references/format.md)
- [Privacy guide](skills/committee-meeting-skill/PRIVACY.md)
- [Closed sessions](skills/committee-meeting-skill/references/confidentiality.md)
- [Name list guide](skills/committee-meeting-skill/references/local/README.md)
- [Sample meeting](examples/sample-meeting/README.md)
- [Tests and checks](tests/README.md)
- [OpenAI settings](skills/committee-meeting-skill/agents/openai.yaml)

Actual meeting records, email addresses, and transcripts are not stored in this repository. Run `tests/check-ignore.sh` to check that private files stay out of Git.

## License

This project uses the [MIT License](LICENSE). The skill folder includes a [copy of the license](skills/committee-meeting-skill/LICENSE) so the license stays with the skill when you share it separately.

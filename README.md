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

## Install the skill

Download the versioned `committee-meeting-skill-vX.Y.Z.zip` asset from [Releases](https://github.com/gogorichie/committee-meeting-skill/releases). GitHub's **Source code** archives contain the whole project. Before the first release, contributors can [build a local test ZIP](RELEASING.md#test-without-publishing) from a reviewed commit.

The ZIP contains one `committee-meeting-skill/` folder with `SKILL.md` directly inside. Review it before installing. Keep the support files and the hidden `references/local/.gitignore` together.

| Platform | Install | Verify |
| --- | --- | --- |
| [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Enable code execution and file creation. Under **Plugins → Add → Upload plugin**, select the ZIP. On the earlier layout, use **Customize → Skills → + → Create skill → Upload a skill**. Your organization may limit uploads. | Check that the skill appears and is enabled. Ask for it by name. |
| [Claude Code](https://code.claude.com/docs/en/skills) | Extract the folder into `~/.claude/skills/` for personal use or `.claude/skills/` in a project. | In the intended project, type `/committee-meeting-skill` followed by your request. |
| [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | In an eligible workspace with uploads enabled, open **Skills → Add → Upload from your computer**. Select the skill ZIP and complete any review. | Look under **Installed** and use `@` to select the skill. If Skills or uploads are missing, check availability with your workspace admin. |
| [Codex](https://developers.openai.com/codex/skills/) | Extract the folder into `~/.agents/skills/` for personal use or `.agents/skills/` in a repository. | Use `/skills` or type `$committee-meeting-skill`. Restart Codex if the change does not appear. |

Choose one scope per installation. For a project install, open the tool in that project. Avoid an extra folder level such as `committee-meeting-skill/committee-meeting-skill/`.

## Verify with a fictional meeting

> Use committee-meeting-skill to draft minutes for the Lake Path Club meeting on May 6, 2026. Robin led the meeting. The club received an estimate of $450 for benches. No purchase was approved. Jo will get another quote by May 12. The meeting ended at 7:45 p.m.

Expect a draft with Robin presiding, a $450 estimate, no spending approval, Jo's May 12 task and the 7:45 p.m. closing. The skill only sends email, creates tasks or changes calendars when you ask it to.

Word output needs file creation. The skill uses the host's document tools when available. Otherwise it needs Python with `python-docx`. A renderer such as LibreOffice lets it inspect the pages. If rendering is unavailable, expect a settings check and a notice that the pages were not visually checked. Ask for minutes in chat if the host cannot create files.

## Update or roll back

Keep the previous clean ZIP. Back up private name lists separately before replacing the installed folder. In a chat app, use the available update option or remove your old personal copy and upload the new ZIP. In a coding tool, replace the folder at the same scope. Restore local lists only in your approved private workspace. Repeat the fictional check. To roll back, repeat these steps with the earlier version.

## Remember between meetings

Supply the approved minutes and the latest notes for the same group. Identify each meeting by date and tell the skill which version was approved. It works from the records you provide. Keep the originals in your own approved workspace.

- “Compare the April minutes with the May notes. Show what changed and what still needs confirmation.”
- “List open work with the owner, due date and last update. Show any reassignments.”
- “Draft the next editable agenda. Add the garden proposal and mark the proposed date tentative.”

Ask for just the output you need. A missing update stays unconfirmed. Finished work stays off the agenda. These requests leave approved minutes untouched and send nothing.

For optional defaults, copy the [fictional YAML profile](skills/committee-meeting-skill/assets/profile.example.yaml) outside the repository and the installed skill. Set the group, layout, agenda order, file naming and preferred providers. Supply the private copy for that group only. See [profile settings](skills/committee-meeting-skill/references/profiles.md) and [try two fictional meetings](examples/between-meetings/README.md).

## Optional follow-ups

Ask for the one you need. Drafting minutes or an agenda leaves your mailbox, tasks and calendar alone.

| Request | What happens |
| --- | --- |
| “Summarize these draft minutes for the board.” | Get a short draft in chat with decisions, costs, pending approvals and next steps. The full minutes stay unchanged. |
| “Save an Outlook draft for the committee with the corrected minutes. Do not send.” | Check recipients, attach the current general copy and save the draft for review. Sending takes a separate request. |
| “Create Todoist tasks for everything assigned to me in these minutes.” | Check the owner, project, due dates and existing tasks. Report what was created, skipped or needs clarification. |
| “Move the next meeting on the committee calendar to the confirmed new time.” | Find the original event and update it once. Ask before inviting anyone or changing a series. |

External actions need a connected service and a direct request. For a preview, ask to see the proposed changes in chat. See the [follow-up guide](skills/committee-meeting-skill/references/follow-ups.md) and [fictional practice cases](tests/follow-ups.md).

## Keep a name list

Transcripts often mishear names. Add a file for your group to `skills/committee-meeting-skill/references/local/`. Put real agendas and transcripts in a `private/` folder. The [folder guide](skills/committee-meeting-skill/references/local/README.md) shows the format. Git ignores your files there, so real names stay off GitHub.

## Try the samples

The [sample meeting](examples/sample-meeting/README.md) is made up. Give the skill its agenda and transcript, then use the checklist to review the result. The [bad vote count test](examples/vote-count-mismatch/README.md) checks that the skill asks about a vote total that doesn't fit attendance.

The [record accuracy cases](examples/record-accuracy/README.md) cover absent chairs, skipped agenda items, conflicting sources, corrections and amended motions.

## Prove it works

- [Behavior tests](tests/EVALUATION.md) run five made-up meetings, from a church committee to a school board, and grade each draft against expected facts. [Results](tests/results/) record what passed on each tested version.
- [validate_docx.py](skills/committee-meeting-skill/scripts/validate_docx.py) checks a Word file's page setup, fonts, spacing and footer.
- Every pull request with changes outside `docs/` runs the [repository checks](tests/README.md): skill metadata, Markdown, links, Word formatting and private files.

## Contribute and release

Read the [contributor guide](CONTRIBUTING.md), [changelog](CHANGELOG.md) and [release guide](RELEASING.md).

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

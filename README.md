# Committee Meeting Skill

Create short, clear meeting minutes from an agenda, transcript, or notes. Each topic explains the update, decision, and next action.

Use the same clean structure for any committee, board, task force, project team, or organization. The skill takes the meeting name, people, roles, and traditions from your current sources.

## What it does

- Follows the meeting agenda and adapts section names to the meeting.
- Includes prayer or other traditions only when relevant to that meeting.
- Records who led the meeting, attendance, quorum, guests, motions, votes, decisions, and closing time.
- Notes a closed session without recording what was said.
- Keeps important costs and dates.
- Names action owners when they are known.
- Leaves out jokes, repeated discussion, and personal remarks.
- Uses confirmed names and preserves later corrections.
- Checks your own name list so misheard names are spelled right.
- Creates an editable Word document and checks its page layout.

The two-page length is a goal. Longer meetings may need more space.

## Use it

The skill works with both Claude and OpenAI.

- **Claude:** Add the `skills/committee-meeting-skill` folder as a skill in Claude or Claude Code.
- **OpenAI:** Add the same folder as a skill in Codex or ChatGPT. The `agents/openai.yaml` file sets the display name and default prompt.

Then ask:

> Use committee-meeting-skill to create minutes from this agenda and transcript. Keep the updates brief and include decisions and next actions.

## Keep a name list

Transcripts often mishear names. Add a file for your group to `skills/committee-meeting-skill/references/local/`. The [folder guide](skills/committee-meeting-skill/references/local/README.md) shows the format. Git ignores your files there, so real names stay off GitHub.

## Try the sample

The [sample meeting](examples/sample-meeting) is made up. Give the skill its agenda and transcript, then compare the result with the expected minutes.

The skill uses a Word document skill when one is available. Otherwise, it uses python-docx to make the Word file. It only sends email or creates tasks when you ask it to.

## Files

- [Skill instructions](skills/committee-meeting-skill/SKILL.md)
- [Minutes layout](skills/committee-meeting-skill/references/format.md)
- [Name list guide](skills/committee-meeting-skill/references/local/README.md)
- [Sample meeting](examples/sample-meeting)
- [OpenAI settings](skills/committee-meeting-skill/agents/openai.yaml)

Actual meeting records, email addresses, and transcripts are not stored in this repository.

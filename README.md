# Committee Meeting Skill

Create short, clear meeting minutes from an agenda, transcript, or notes. Each topic explains the update, decision, and next action.

Use the same clean structure for any committee, board, task force, project team, or organization. The skill takes the meeting name, people, roles, and traditions from your current sources.

## What it does

- Follows the meeting agenda and adapts section names to the meeting.
- Includes prayer or other traditions only when relevant to that meeting.
- Records who led the meeting, attendance, motions, decisions, and closing time.
- Keeps important costs and dates.
- Names action owners when they are known.
- Leaves out jokes, repeated discussion, and personal remarks.
- Uses confirmed names and preserves later corrections.
- Creates an editable Word document and checks its page layout.

The two-page length is a goal. Longer meetings may need more space.

## Use it

Install the `skills/committee-meeting-skill` folder in your assistant's supported skill location. Then ask:

> Use committee-meeting-skill to create minutes from this agenda and transcript. Keep the updates brief and include decisions and next actions.

The skill uses a Word document skill when one is available. Otherwise, it uses python-docx to make the Word file. It only sends email or creates tasks when you ask it to.

## Files

- [Skill instructions](skills/committee-meeting-skill/SKILL.md)
- [Minutes layout](skills/committee-meeting-skill/references/format.md)

Actual meeting records, email addresses, and transcripts are not stored in this repository.

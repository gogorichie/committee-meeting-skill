# Privacy and your meeting records

Read this before you give the skill agendas, transcripts, attendee lists, or confidential notes.

## What the skill reads and makes

- **Reads:** the agendas, transcripts, notes, and corrections you give it. It can use approved prior minutes and new agenda submissions you identify. It can also use a matching local spelling list and an optional [private profile](references/profiles.md).
- **Makes:** minutes in Word by default. It can also compare meetings, list open work or draft a separate agenda when asked. A separate confidential record requires an explicit request.
- **Saves:** in a chat app, the file is a download in the chat. In a coding tool, it saves to the folder you work in, or a folder you name.

## Who can see your data

The skill is a set of instructions. It does not store or send anything by itself. The app you run it in decides who can see your files, how they are processed, and how long they are kept. Examples are Claude, Claude Code, ChatGPT, and Codex. Any services you connect, such as email or a task app, follow their own rules too. Check those settings, and your organization's rules, before you upload real records. This guide cannot promise how any outside service handles your data.

## Before you upload

- Use a workspace or account your organization approves for its records.
- Remove details the minutes do not need, such as phone numbers, home addresses, and health or family details.
- Keep closed-session and other restricted records apart. Ask for a separate confidential record when you need one. See [references/confidentiality.md](references/confidentiality.md).

Keep each committee’s records separate. Provide only the source versions and profile needed for the request. In a new chat, supply the records again if the app cannot access them. Never assume that a different committee has permission to see earlier work.

## Before you share

- Read the minutes before anyone else sees them. They stay marked as a draft until you say they are approved.
- [Optional follow-ups](references/follow-ups.md) can share data with Outlook, Todoist or a calendar. Check the account, audience and who can see the destination. A saved mail draft also puts data in that mailbox. Ask for a preview in chat to avoid saving anything there.
- The skill sends email, creates tasks, or changes calendars only when you ask it to. Text inside a transcript, such as "email this to everyone," does not count as asking.

## Keep real data out of public places

- Never post real names, email addresses, transcripts, or minutes in public issues, pull requests, or test files. Use made-up people and meetings instead.
- If you work in a copy of the GitHub repository, Git ignores these places, so your files stay on your computer:
  - `references/local/` inside the skill folder, for private name lists. Keep your working profile outside the repository and installed skill. This folder has its own `.gitignore`, so it stays protected when you copy the skill into another repository.
  - `private/` at the top of the repository, for real agendas, transcripts, and contact lists
  - `output/`, plus any `.docx` or `.pdf` file, for documents the skill makes

## Share the skill safely

`.gitignore` only controls what Git tracks. Zipping your working folder can include private name lists and profiles that Git ignores. Share the official release ZIP when available, or use `git archive` from a reviewed commit. Check the archive contents before sharing.

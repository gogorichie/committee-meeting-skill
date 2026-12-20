# Minutes format

Use this structure, adapting the agenda's labels and order as needed:

1. **Title** — Meeting, committee, board, or team name followed by Meeting Minutes.
2. **Organization and meeting date** — Two compact lines; mark Draft for review when applicable.
3. **Opening business** — Name who presided and when the meeting began. Note confirmed attendance, absences, excused members, guests, late arrivals and quorum. Include opening remarks and traditions only when they occurred. Record any action on prior minutes.
4. **Old business** — One paragraph for each continuing agenda topic.
5. **New business** — One paragraph for each new topic, including planning or membership changes when discussed.
6. **Closed session** — Only when one occurred: entry and exit times, the purpose in general terms, and any action taken. No discussion and no names of people discussed. See [confidentiality.md](confidentiality.md).
7. **Assignments and next meeting** — Next meeting date and time, acting chair if relevant, and any assigned roles.
8. **Closing** — Confirmed adjournment time and any closing activity that actually occurred.

For less formal meetings, use Continuing business, Discussion items, or agenda-specific headings instead of forcing Old business and New business. Omit a next-meeting section when no next meeting was set. Omit empty sections. Do not add a transcript, discussion narrative, separate executive summary, duplicated action register, or draft-confirmation section unless requested.

## Topic examples

**Event planning.** The venue has confirmed availability. The team selected the morning session. Jordan will confirm the booking by Friday.

**Service contract.** Alex moved, and Morgan seconded, to recommend the annual agreement at $7,200. The motion passed with five in favor, one opposed, and one abstaining. The chair will send the recommendation to the board.

**Budget.** Members received a preliminary budget for review. No budget was approved. Members will review it before the next meeting, and Taylor will clarify expense categories with the finance lead.

Treat examples as writing patterns, not facts for a future meeting. Replace all names, costs, dates, and decisions with the current meeting's evidence.

## Visual specifications

- Letter paper, portrait; 0.65-inch top and bottom margins and 0.75-inch side margins.
- Calibri, 11-point body, single line spacing, six points after paragraphs.
- Black 20-point title using Word's Title style; no underline or decorative rule.
- Black 12-point bold section headings, with eight points before and four points after.
- Bold topic labels at the start of normal paragraphs; avoid tables for narrative updates.
- 9-point footer with draft status when applicable, meeting date, and page number.
- Use natural pagination. Place a section on a new page only when helpful; avoid large blank areas and empty pages.
- If Calibri is unavailable, use Carlito when installed and check page breaks after rendering.
- Keep the text readable and compact. Use two pages as a target, not an absolute limit.

## Document and layout checks

- Write at about an eighth-grade reading level. Aim for two to four sentences per topic. Drop repeated debate, jokes, speculation, personal criticism and unnecessary health or family details.
- For DOCX, use the available documents skill and its rendering workflow. If unavailable, create the file with python-docx. Remove any inherited decorative title border.
- When Python and python-docx are available, run [validate_docx.py](../scripts/validate_docx.py) on the file and fix what it reports.
- Render and inspect each page, for example with LibreOffice. Fix clipping, overflow, blank pages and awkward breaks. Never shrink text to fit two pages. If no renderer is available, check the page, margins, fonts and spacing in the file and tell the user the pages were not visually checked.
- In chat, provide a downloadable file. In a coding agent, save to the working directory or the user's chosen path. Keep the same file name when revising.

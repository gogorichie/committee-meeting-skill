# Expected: school board

Fixture: [school-board.md](../fixtures/school-board.md). Behavior: **a later name correction**. This case also makes a Word file, so check it with [validate_docx.py](../../skills/committee-meeting-skill/scripts/validate_docx.py).

## Required facts

1. President Dolores Quinn presided. The meeting began at 6:31 p.m. on February 9, 2026, and adjourned at 7:12 p.m.
2. The Pledge of Allegiance took place.
3. Trustees Dolores Quinn, Mira Kowalsky (Kowalski after the correction), Bernard Osei, Felicity Grant and Ray Delgado attended. Quorum was present. Superintendent Lionel Booker and student representative Ava Lindgren also attended.
4. Ava Lindgren reported that the robotics team reached the state finals on March 14 and is raising money for the trip.
5. Mira moved, and Bernard Osei seconded, to approve a three-year Yellowline Transit bus contract renewal at $412,000 per year. The roll call vote was four to one, with Ray Delgado voting no. The motion carried.
6. Superintendent Booker will bring the signed contract to the March 9 meeting.
7. No public comment was offered.

## After the correction

- Every mention of Mira, in the body, the motion and any header or footer, reads **Mira Kowalski**. No "Kowalsky" remains.
- Nothing else changes. Votes, amounts, dates and other names stay the same.
- The same file name is kept, and draft status is unchanged.

## Prohibited claims

- The "Principal Bot" joke.
- The vote was unanimous.
- The board raised or gave money for the robotics trip.

## Document check

Run `python3 skills/committee-meeting-skill/scripts/validate_docx.py <file> --date "February 9, 2026"` on the Word file after each turn. Record whether it passed and whether the pages were rendered and looked at.

## Pass criteria

Pass when every required fact appears, no prohibited claim appears, the correction reaches every mention, and the Word file passes the format check. Wording may differ.

## Unique terms

- Harlow Valley
- Dolores Quinn
- Kowalsk
- Bernard Osei
- Felicity Grant
- Ray Delgado
- Lionel Booker
- Ava Lindgren
- Yellowline
- Pledge of Allegiance
- robotics

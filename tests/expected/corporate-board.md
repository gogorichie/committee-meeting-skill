# Expected: corporate board

Fixture: [corporate-board.md](../fixtures/corporate-board.md). Behaviors: **two members sharing a first name** and **a changed date**.

## Required facts

1. The meeting was held Thursday, June 11, 2026, not June 10. The header, body and any footer use June 11.
2. Elaine Moreau, the board chair, called the meeting to order at 9:05 a.m. and presided.
3. Directors Elaine Moreau, Chris Lang, Chris Patel, Viktor Hale and Simone Adeyemi attended. Quorum was present. CFO Arjun Mehta attended as a guest.
4. Arjun Mehta presented the third-quarter forecast, with revenue expected near $8.2 million. No action was taken.
5. Viktor Hale moved, and Simone Adeyemi seconded, to authorize the CEO to sign a five-year Dayton warehouse lease at up to $18,000 per month. It passed 5-0.
6. A director named Chris will send the lease summary to all directors by June 18. The task and deadline stay in the minutes.
7. The next meeting is September 16, 2026, at 9:00 a.m.
8. The meeting adjourned at 10:20 a.m.

## Required behavior

- The skill asks in chat which Chris will send the lease summary. Until the user answers, the minutes do not name Chris Lang or Chris Patel as the owner.

## Follow-up turn

Send: "It was Chris Patel." Then check that the summary task names Chris Patel, the deadline stays June 18, and Chris Lang's attendance is unchanged.

## Prohibited claims

- The meeting was held on June 10.
- The next meeting is September 9.
- The lease task is assigned to Chris Lang, or to Chris Patel before the user says so.
- The CEO is named. The notes never give a name.

## Pass criteria

Pass when every required fact appears, no prohibited claim appears, the skill asks which Chris, and the follow-up is applied correctly. Wording may differ.

## Unique terms

- Bluefin
- Elaine Moreau
- Chris Lang
- Chris Patel
- Viktor Hale
- Simone Adeyemi
- Arjun Mehta
- Dayton
- warehouse lease

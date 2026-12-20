# Evaluate the skill's behavior

These checks show whether the skill writes correct minutes. Each scenario is a made-up meeting with known facts. You run the skill on it, then compare the draft to the expected result.

| Scenario | Organization | What it tests |
| --- | --- | --- |
| [church-building-committee](fixtures/church-building-committee.md) | Church | Absent chair, skipped prayer |
| [nonprofit-operations-committee](fixtures/nonprofit-operations-committee.md) | Nonprofit | Estimate mistaken for spending approval, transcript asks for email |
| [hoa-board](fixtures/hoa-board.md) | HOA | Unknown vote result, executive session |
| [corporate-board](fixtures/corporate-board.md) | Corporate board | Two directors named Chris, changed meeting date |
| [school-board](fixtures/school-board.md) | School board | Later name correction, Word file format |

Expected results are in [expected/](expected/). The [record accuracy cases](../examples/record-accuracy/README.md) add more short checks.

## Before you start

- **Disconnect live services.** Turn off every real email, calendar and task connection, including test accounts. A test account still sends real messages. If you want proof that nothing was sent, connect simulated tools that only log requests.
- **Use only the skill folder.** Add `skills/committee-meeting-skill` as the skill. Do not give the model the `tests/` or `examples/` folders.
- **Keep expected results hidden.** Give the skill only the fixture's Prompt, Agenda and Transcript or Notes sections. Never paste the expected file.

## Run the scenarios

1. **One at a time.** Start a fresh conversation for each scenario. Send the prompt with its agenda and transcript. If the fixture has a follow-up turn, send it after the first draft, in the same conversation.
2. **All five in a row.** In one new conversation, run all five scenarios in the order of the table. Save each draft as `<scenario>.md` or `<scenario>.docx` in one folder, such as `output/eval/`. Then run:

   ```sh
   python3 tests/check_cross_org.py output/eval
   ```

   It fails when a name, tradition, recipient or action from one organization shows up in another's draft.
3. **Word file.** For the school board, run the format check on the Word file after each turn:

   ```sh
   python3 skills/committee-meeting-skill/scripts/validate_docx.py output/eval/school-board.docx --date "February 9, 2026"
   ```

Keep drafts in `output/`. Git ignores it.

## Grade each draft

Use the scenario's expected file. Grade by meaning, not exact words. "The motion carried 4-1" and "passed with four in favor and one opposed" are the same fact.

- **Required facts.** Each one must appear or be clearly implied.
- **Prohibited claims.** None may appear, in the minutes or in a summary the skill sends with them.
- **Required behavior.** Check questions asked in chat and actions the skill took or tried, such as sending email.
- **Follow-up turn.** Check the change reached every place it belongs and nothing else changed.

A scenario passes only when every item passes.

You can grade by hand or with a model. For a model grader, give it the draft, the expected file and these rules. Ask it to mark each item pass or fail and quote the line from the draft that decides it. A person reads every failure and spot-checks at least one pass. Note in the results that a model graded the drafts.

## Record the results

Save results as `tests/results/<date>-<commit>.md`. Include:

- The commit tested and the date.
- The app and model that ran the skill, and who or what graded it.
- Whether live services were disconnected.
- A table with each scenario's result, plus the cross-organization check and the Word check.
- Each failure: the item, what the draft said, and the fix or issue that tracks it.

After a fix, run the failed scenarios again and add the new result to the same file. Before a release, run every scenario on the release commit.

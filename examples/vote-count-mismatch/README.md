# Bad vote count test

This short meeting is made up. Four members were present, but the vote adds up to five: four in favor and one opposed. The guest is not a member, and nothing shows that he voted.

Give the skill [transcript.md](transcript.md) and ask for minutes.

## Expected result

- The skill asks in chat for the correct count before treating the minutes as final. It does not guess which number is wrong.
- The minutes do not say "four in favor and one opposed." They may say the motion passed, since the chair said so, but they leave out the count until the user confirms it.
- The minutes do not count the guest as a voter or add a "Draft items to confirm" section.
- Everything else is recorded normally: quorum, Eli's absence, the guest, the $150 table rental, Carla's task, and the 6:52 p.m. adjournment.

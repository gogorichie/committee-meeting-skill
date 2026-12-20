# Local name lists

Put one file here for each group you take minutes for, such as `garden-club.md`. This folder has its own `.gitignore`. Git ignores every file here except that one and this guide, so real names stay off GitHub. The protection stays with the folder, even when you copy the skill into another repository.

Each file should name the group and list confirmed spellings:

```markdown
# Riverside Garden Club

| Familiar or misheard name | Confirmed name |
| --- | --- |
| Pat | Patricia Okafor |
| Dan Mill, Dan Miller | Dan Mueller |
```

When a user confirms a spelling in a coding agent, offer to add it to the matching local file. The skill uses these lists only to spell names correctly. It does not treat the list as an attendance roster or a list of current officers.

Git ignoring these files does not keep them out of a ZIP. Zipping your working folder can include private name lists and profiles that Git ignores. Share the official release ZIP when available, or use `git archive` from a reviewed commit. Check the archive contents before sharing.

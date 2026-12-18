# git-borg

A Claude skill that absorbs the best of GitHub on any topic.

Give it a keyword. It expands the keyword into a tight set of related search terms, finds the 5 most-starred relevant repos, reads and grades them, checks their licences, and builds one master repo that combines their best capabilities, with credit to every source. It publishes only after you say yes.

## Pipeline

1. **Expand** the keyword into 8 to 15 related terms, keeping only those that match your intent. You approve the list.
2. **Discover** repos by stars, dropping forks, archived and stale repos, and anything off-intent.
3. **Analyse** each repo: file inventory, a check that its content is real rather than outlines, weaknesses, and a verdict.
4. **Licence gate:** MIT and Apache can be copied with credit. GPL and unlicensed repos are ideas only, rewritten.
5. **Synthesise** a capability map: copy, rewrite or drop each capability, and add what's missing.
6. **Build** with a README, LICENSE, NOTICE, licence matrix and source review.
7. **Verify:** secret scan, links, worked examples, and one real test.
8. **Publish** only after your explicit yes naming the repo.

Downloaded repos are treated as untrusted. Their code is read and never run.

## Install

**Claude Code**
```
git clone https://github.com/sollybear/git-borg.git ~/.claude/skills/git-borg
```
**Claude apps (where skill upload is available):** zip the folder with `SKILL.md` at the top level and upload it.

Then run: `/git-borg sales analytics`

## Helpers
- `scripts/gh_search.py`: GitHub search by stars across several terms (uses `GITHUB_TOKEN` or `gh auth token`)
- `scripts/inventory.py`: lists the component files in a cloned repo as CSV. It reads files only.

## Example output
[sollybear/sales-analytics](https://github.com/sollybear/sales-analytics) was built by `/git-borg` from 5 sales analytics repos.

## Licence
MIT

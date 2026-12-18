# Repo analysis (Phase 3)

Use this for each repo that made the top 5. Clone with `git clone --depth 1 URL work/repos/<owner>_<repo>`.

## 1. Inventory
Run `python3 -I scripts/inventory.py work/repos/<owner>_<repo> <label> >> work/inventory.csv`. This lists every component file (skills, agents, commands, prompts, modules) with its path and size. Report the counts by type.

## 2. Substance check
- Read the 3 largest and the 3 smallest components in full.
- Look at the size distribution. A median under about 1.5 KB for skills or prompts usually means they are outlines rather than methods. Confirm this by reading them.
- Does the repo contain real logic? Look for formulas, decision rules, examples, tests and evals. Or does it only list headings and promise things ("provides calculators")? Check that every promised file actually exists.
- Check that the README's counts and claims match what is in the files.

## 3. Capabilities
List what the repo actually does, one line per capability, with the file path that proves each one.

## 4. Weaknesses
Check for each of these and cite the evidence:
- Thin or generic content
- Broken references (files mentioned that don't exist)
- Benchmarks or statistics without a source
- Dependence on a paid vendor, or required credits or accounts
- Unsafe actions: sending, posting or spending without approval; telemetry on by default
- A scope mismatch with INTENT (for example, consumer-focused when the intent is B2B)
- Staleness: last commit date and open issues against commit count

## 5. Strengths to keep
Name the specific rules, methods or structures worth carrying over, with their file paths.

## 6. Verdict
Choose one, with a single-sentence reason:
- **absorb**: copy, if the licence allows and the quality is high
- **rewrite**: the method is worth having but the text is weak or its licence restricts copying
- **ideas only**: take the concepts, keep none of the text
- **skip**: irrelevant, empty or unsafe

## Output per repo (5 to 10 lines)
`repo | stars | last commit | licence | components (by type) | substance | top 3 weaknesses | keep | verdict`

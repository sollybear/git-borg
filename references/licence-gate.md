# Licence gate (Phase 4)

Read each repo's LICENSE file itself, not only GitHub's licence label. Record its SPDX id. This is a practical rule set, not legal advice.

| Licence | May copy text or code? | Conditions |
|---|---|---|
| MIT, BSD-2/3, ISC, 0BSD, Unlicense, CC0 | Yes | Keep the copyright notice. List the repo in NOTICE |
| Apache-2.0 | Yes | Keep the notice, carry over any NOTICE file, and mark changed files as modified |
| CC-BY-4.0 (docs) | Yes | Give attribution and link to the licence |
| CC-BY-SA, GPL, AGPL, LGPL, MPL, EPL | No by default | Copying makes the master repo copyleft too, or needs file-level separation. Default: ideas only, written fresh |
| CC-BY-NC, or any non-commercial licence | No | Ideas only |
| No licence file | No | All rights reserved. Ideas only, with no copied text or code |
| Custom or unclear | No | Ideas only, and flag it to the user |

## Rules
- "Ideas only" means describing the method in your own words and structure. Rearranging the original's sentences doesn't count.
- If even one copied component is copyleft, the whole master repo must adopt a compatible licence. Ask the user before doing that.
- Never remove an existing copyright header from a file you copy.

## LICENSE-MATRIX.md format
```
| Source repo | Licence (SPDX) | Copied (files) | Rewritten (capabilities) | Ideas only |
```
Every copied file in the master repo must appear in this table. Phase 7 checks this.

## NOTICE format
One block per source: project name, copyright holder as shown in its LICENSE, licence, and URL.

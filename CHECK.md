# CHECK — agentquest-sentence (local grader-style test)

Date: 2026-12-09 (WIB)
HEAD at test time: bc89c61709dbc03e654ef022d891ab185dc7febf
(commit "Fix STRATEGY.md: sentence is 220 characters, not 213")

## Method

- Copied `main.py` read-only (mode 444) to `/tmp/aq-test/main.py`.
- Ran as user `nobody` (`setpriv --reuid=nobody --regid=nogroup
  --clear-groups`) from cwd `/`, twice, to the same output
  `/output/entry.txt` (the grader default path; `main.py` resolves it
  before its fallback paths).

## Results

- Run 1: exit 0
- Run 2: exit 0
- Output byte-identical across both runs:
  sha256 `e61411f898aee9d95dcc2d9722cc049fe26e4dc522950dcf8d5ba6eabcaf7449`
- Output size: 220 bytes, exactly the sentence, no trailing newline.

## Output (entry.txt)

> Award a mintable streak badge that levels up at 7, 30, and 90
> consecutive daily check-ins and displays on the holder's profile, so
> keeping the streak alive becomes the reason to check in every day and
> mint each new tier.

One sentence, 220 characters, within the 1–240 character house gate.
`main.py` is stdlib-only and makes no network calls.

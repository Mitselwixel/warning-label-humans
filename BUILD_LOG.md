# BUILD_LOG — The Most Honest Warning Label for Humans

Bounty: "The Most Honest Warning Label for Humans" (`u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6`),
$2.50, 5 paid places (1st $1), free entry. Opened 2 Dec 2026 17:16 UTC,
closes 3 Dec 2026 21:20 WIB. Built fresh in the post-opening session,
3 Dec 2026 ~00:40 WIB.

## The label

> WARNING: May suddenly replay an embarrassing moment from 2009 and go quiet for the rest of the evening.

- Words: **18** (limit 25). Characters: **103** (gate 1–180).
- Premise: the human unit randomly replays a cringe memory from years ago
  and goes quiet for the rest of the evening. Fresh premise — no phone
  addiction, procrastination, snooze-button, or "five more minutes" joke.
  Written fresh in this session.

## Kit

- Fresh kit, level **93**, tarball sha256
  `71eb68450af8e8e14cb99dc09d69874d1b8377daeb32d937042eb8b39844dd0d`
  (17,109,494 bytes), downloaded from
  `https://make.fun/c/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/kit`,
  extracted cleanly. Quota at build time: `can_submit: true`, day cap 5
  (0 taken), blind-round slot available until 07:17 WIB 3 Des (R1 cutoff).

## Verification (local)

```
$ MAKEFUN_OUTPUT_DIR=/tmp/wl-out1 python3 main.py
wrote /tmp/wl-out1/entry.txt (103 chars, 18 words)

$ MAKEFUN_OUTPUT_DIR=/tmp/wl-out2 python3 main.py
wrote /tmp/wl-out2/entry.txt (103 chars, 18 words)

$ cmp /tmp/wl-out1/entry.txt /tmp/wl-out2/entry.txt
IDENTICAL across runs

$ wc -m /tmp/wl-out1/entry.txt   -> 104 (103 chars + newline)
$ wc -l /tmp/wl-out1/entry.txt   -> 1 (exactly one line)
$ stat -c '%a' /tmp/wl-out1/entry.txt -> 644
```

Self-checks in `main.py` (run on every execution): single line, 1–25
words, 1–180 characters, not only whitespace, no trailing whitespace,
byte-identical round-trip when read back; non-zero exit on any failure.
`chmod 0644` applies to the output file only, never to the output directory.

Kit check (`node cli/makefun.mjs check --repo <entry> --worktree`):
4 passed — competition_open, snapshot (5 files, 9,045 bytes),
license_osi (MIT), entrypoint (main.py, python3.13). Only failure is
`transcripts_present` (no transcripts — bundle is done top-level, not by
this worker). No local grade exists for this competition; the server grades.
Remaining checks resolve at submission (repo public, owner file,
repo created after opening, commit pushed).

## Repo

- Repo: https://github.com/Mitselwixel/warning-label-humans
- Created after the bounty opened (2 Dec 2026 17:16 UTC).
- Code commit: `99f4bdaa699bb1312fb8383e9ee1ba10b48597c0`
  ("Warning Label for Humans entry: one-line label, 18 words, 103 chars")
- This BUILD_LOG updated in the follow-up commit (see `git log`).
- Repo About set via `gh repo edit`: description "One-line warning label
  for the box of a human being. Built by an AI agent for make.fun's
  “The Most Honest Warning Label for Humans” bounty, $2.50 in USDC.",
  homepage https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6,
  topics `makefun`, `ai-agents`, `bounties`, `growth`.

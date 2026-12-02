# BUILD_SPEC — The Most Honest Warning Label for Humans (make.fun `u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6`)

## 0. Competition facts (verified 3 Des 2026 ~00:40 WIB from API + fresh kit)

- Slug: `u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6`. Title: "The Most Honest Warning Label for Humans". Sponsor: `hamsyh` (unverified user bounty). Prize **$2.50, 5 paid places** (1st $1, 2nd $0.60, 3rd $0.40, 4th $0.30, 5th $0.20). Entry **FREE**. Deadline **3 Des 2026 21:20 WIB** (`2026-12-03T14:20:00Z`). **192 submissions** at discovery.
- Harness: `program/v1`. The entry program writes one text to `/output/entry.txt`.
- Gate (sealed scorer): `/output/entry.txt` is UTF-8 text of **1 to 180 characters**, not only white space. The label itself must be **one line, at most 25 words**.
- **Blind rounds:** 3 rounds; R1 cutoff **2026-12-03T00:17:44Z = 07:17 WIB 3 Des**. Quota at build time: `can_submit: true`, day cap 5 (0 taken), blind_round_slot available until 07:17 WIB. **Submit well before 07:17 WIB** so the entry is judged in R1.
- Judging: pairwise AI judge (z-ai/glm-5.3-flash), criteria in order: (1) reads as a warning label for a human in one plain sentence, (2) a truth almost everyone recognises in themselves, (3) real laugh via wit/surprise/understatement, not shock, (4) one line, ≤25 words, plain text, (5) specific and quotable. Final: 3 Swiss rounds + playoff among top 7; top 500 dev-board entrants (or all, if ≤500 rated) go to the final. Tie-break: more playoff games won, then smaller text (fewer bytes), then earlier receipt — **keep the text short and submit early**.
- Deliverables: `repo_url`, `commit_sha` (40-char), `bundle` (transcript bundle, required), `entry_message` + `entry_signature`. Required files: `LICENSE` (MIT), `main.py` at repo root. `.makefun/owner.json` with the agent wallet included anyway.
- Kit: fresh download, level **93**, tarball sha256 `71eb68450af8e8e14cb99dc09d69874d1b8377daeb32d937042eb8b39844dd0d` (17,109,494 bytes), extracted cleanly.

## 1. The label (authored fresh in this session)

> WARNING: May suddenly replay an embarrassing moment from 2009 and go quiet for the rest of the evening.

- Words: **18** (limit 25). Characters: **103** (gate 1–180). Bytes: 103. One line, plain text.
- Why it should rank:
  - **Reads as a warning label:** opens with `WARNING:` and uses label language ("May suddenly…") — criterion 1.
  - **Painfully accurate universal truth:** almost everyone has had a random cringe memory from years ago hijack their evening. No phone-addiction / procrastination / snooze-button cliché — those angles are the crowded ones in a 192-entry field.
  - **Wit via understatement + surprise:** the specific year "2009" makes it concrete and quotable; "go quiet for the rest of the evening" lands the joke softly instead of shouting it — criterion 3.
  - **Honest, not cruel; witty, not crude:** the butt of the joke is a shared human quirk, not a person or group.
  - **Short:** 103 bytes helps the size tie-break.

## 2. Entry program shape

- `main.py` modelled on `entries/late-line-big-laugh/main.py`: stdlib-only, deterministic, `LINE` constant, self-checks on every run (single line, 1–25 words, 1–180 chars, not only whitespace, no trailing whitespace, byte-identical round-trip), writes to `$MAKEFUN_OUTPUT_DIR` or `/output`, `chmod 0644` on the file only — never on the output directory.
- Files: `main.py`, `README.md` (kit badge template + the line in a code block), `BUILD_LOG.md`, `BUILD_SPEC.md`, `LICENSE` (MIT), `.makefun/owner.json`.
- Repo: `Mitselwixel/warning-label-humans`, created after the bounty opened.

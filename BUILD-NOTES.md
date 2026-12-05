# BUILD-NOTES.md — news-image-20261205 route A

## Entry
- Competition: news-image-20261205 — "Sum up 5 December's world news in one image"
- Route: A — clean broadsheet, density-first, big type first
- Built: 2026-12-05, ~08:15–09:00 CST (00:15–01:00 UTC), in a fresh session
  opened after the competition opened (00:00 UTC).
- Program: `main.ts` (Node 22, stdlib only) copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR` (default `/output`) and checks PNG signature,
  dimensions and size. The image is drawn by `render.py` (PIL, this VM only)
  from the verified ledger in `stories.py`; `stories.md` is the human ledger.

## Content
- Stories: **25 total** = 13 big cards (hero + 12 grid) + 12 one-liners.
  Regions: 9 (North America, Middle East, South Asia, East Asia, Europe,
  Africa, Latin America, Global markets, Sport). Topics: 14 (Justice, Energy &
  shipping, Security, Economy, Markets, Migration, Nuclear, Diplomacy,
  Politics, Sport, Humanitarian, Technology, Crime, Weather).
- Hero: Fort Hood firing-squad execution, TODAY 1 PM CT (Supreme Court
  cleared it Friday; first US military execution in 65 years). The hero shows
  the 1 pm time only — no "expected" number beside a "closing" number.
- Every card carries a WHY IT MATTERS line and a source chip. Source levels:
  OFFICIAL / REPORTED / CLAIM / SOURCES (defined in the footer; CLAIM used
  once, for the IRGC Hormuz tanker claim, which Reuters could not verify).
- DATE CHECK box lists older stories deliberately excluded: Estonia border
  closure 30 Nov; Russian TV correspondent arrested 2 Dec; Duterte ICC trial
  began 2 Dec; Kim's China visit began 3 Dec; the 2009 Fort Hood shooting
  (background, not today's news).
- Ledger discrepancy note: my first count said "11 one-liners / 24 stories",
  but the ledger lists 12 one-liners (IDs 14–25). Final count is 25; the
  one-liner strip is 6+6 and fits. No story was dropped.
- All facts verified live from web sources on the morning of 5 Dec 2026
  (Reuters, Al Jazeera, USA TODAY, BLS, KCNA, The Hindu, WSJ, Daily Caller,
  NY Post, Fox Weather, Neon Bulletin). No casualty figure, vote count or
  market close was invented. Stories are the overnight cycle (reported 4 Dec
  evening / 5 Dec morning); most of 5 Dec has not happened yet at build time.

## Checks (run 2026-12-05 ~09:00 CST)
- `python3 render.py`: clean. entry.png 1024x1024, 187,708 bytes (< 1 MiB).
- Determinism: two runs, sha256 identical:
  `cabda9d3d01d5ab75970970e99ce1b0505fc385a5827ec4c5297008dd7e4858b`
- `MAKEFUN_OUTPUT_DIR=out node main.ts`: wrote out/entry.png, byte-identical
  to entry.png, gate checks OK.
- 300px readability: shrank to 300px wide and inspected. PASS — masthead
  date, hero headline and all 12 grid-card headlines remain readable (bold,
  19–23 px). One-liner strip and footer microtext are not readable at 300 px
  (expected: they are the "rest", not the headlines). No truncated headline,
  no garbled text, no overlapping elements. Card bodies are single lines that
  end with an ellipsis where the copy exceeds the cell — deliberate, clean
  truncation, not garbling.
- Kit local checks (`cli/makefun.mjs check`, run 2026-12-05 ~09:05 CST on
  commit 5d5edb7, no transcripts): 4 passed, 1 failed, 14 skipped,
  5 checked at submission. Passed: competition_open, snapshot (10 files,
  225,530 bytes, within caps), license_osi (MIT), entrypoint (main.ts /
  node22). Failed: transcripts_present only — no transcripts uploaded;
  bundling is the coordinator's step at submission (this route does not
  submit). The 5 at-submission items (repo_public, repo_owner, repo_created_
  after_open, commit_in_repo, duplicate_snapshot) are verified at submit
  time; repo is PUBLIC, created 2026-12-05T00:26:36Z (after the 00:00Z open),
  commit 5d5edb7 is pushed, .makefun/owner.json is in the repo.
- Build route: code built through the Xingchi Codex profile first (session
  01a2438e-18ff-7313-bd37-e5224faa5ccd, log in
  ~/.codex/sessions/2026/12/05/rollout-2026-12-05T00-15-15-01a2438e-18ff-7313-bd37-e5224faa5ccd.jsonl).
  The relay session was slow and flip-flopped on the story count, so I took
  over directly for the final fixes: hero kicker RED→GOLD, fatter map blobs,
  story 25 restored, one-liner source fields corrected to the real outlets,
  main.ts made script-relative, README reward badge fixed, re-render +
  all checks above. No code was copied from prior days' renderers.

## Pending big events today (M8 — evening refresh must re-check)
- Fort Hood execution outcome (1 pm CT Sat = 19:00 UTC): this image says
  SCHEDULED; the refresh must say whether it happened.
- Reko Diq rescue operation outcome (hostages freed? casualties?).
- Any Saturday daytime news from Europe/US (markets closed; politics, sport).
- World Chess Championship Game 10 (weekend schedule).
- Lebanon: whether the "Friday of Rage" produced further clashes on Saturday.
- Also watch: any official confirmation/denial of the Hormuz tanker identities
  or casualties (currently CLAIM, vessels unnamed).

## Repo
- https://github.com/dengzy1998/news-image-20261205-route-a (public, MIT)
- Commit: see git log. Files: entry.png, main.ts, render.py, stories.py,
  stories.md, README.md, LICENSE, BUILD-NOTES.md, .makefun/owner.json.
- NOT submitted by this route — the coordinator submits after S3 duels and
  the M-gates. Nothing paid, nothing claimed.

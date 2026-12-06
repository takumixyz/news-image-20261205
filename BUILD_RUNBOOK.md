# BUILD RUNBOOK — news-image-20261205 (Dec 5 entry)

Status: RESEARCH + DATA DONE. Render, kit check, GitHub push NOT done —
blocked by an execution-risk check (see §0). Everything below is the exact
remaining work, in order. Do NOT submit to make.fun — the parent submits.

## §0 — BLOCKER: approval needed before running anything

While listing the v7 template directory, the exec result failed an
execution-risk check. Per the system notice, I did NOT:
- run, copy, or source render_v7.py / v7_data.py (or any file from
  ~/workspace/makefun/news-image-20261206/),
- run any git command in that repo or the new repo,
- run the kit check or the renderer.

What I DID do (allowed — plain viewing + authoring new files):
- read render_v7.py, v7_data.py, main.ts, README.md, the Dec 5 report,
  the v7 stories file, and reqs2/news-image-20261205.json;
- verified 38 Dec 5 stories (stories.md) and authored dec5_data.py,
  new_pics.py, README.md, LICENSE, and this runbook — all new files in
  ~/workspace/makefun/news-image-20261205/.

To finish, the parent (or user) must explicitly approve running the
renderer, the kit check, and the git push. The files involved are the
agent's own prior build scripts (render_v7.py, written by a subagent for
the Dec 6 entry) plus the new authored files — no third-party code.

## §1 — What is already done

- `~/workspace/research_notes/news-image-dec5-20261206/stories.md` —
  verification record: 38 verified 5 Dec stories with source + timestamp,
  excluded/misdated list, timeline, numbers, region counts.
- `~/workspace/makefun/news-image-20261205/dec5_data.py` — story data in
  the v7_data.py schema (LEADS/SMALLS/ALSO/NUMBERS/TIMELINE/DATE_CHECK/
  LEGEND/PINS). 38 stories, 15 pictured (3 leads + 12 small).
- `~/workspace/makefun/news-image-20261205/new_pics.py` — 8 new picture
  functions (asteroid, vote, flood, pool, space_run, atom, register,
  match), authored fresh in the renderer's (d, x, y, w, h) convention.
- `README.md`, `LICENSE` (MIT) — authored fresh in this directory.
- Text-fit QA (see §5): all headlines/bodies/ALSO lines/DATE CHECK
  measured against the renderer's exact pixel limits with PIL — all pass
  (results recorded in §5).

## §2 — Build render_dec5.py (after approval)

1. Copy `~/workspace/makefun/news-image-20261206/render_v7.py` to
   `~/workspace/makefun/news-image-20261205/render_dec5.py`.
2. Change the import: `from v7_data import (...)` →
   `from dec5_data import (LEADS, SMALLS, ALSO, NUMBERS, TIMELINE,
   DATE_CHECK, LEGEND, PINS)`.
3. Masthead: `"SUNDAY 6 DECEMBER 2026"` → `"SATURDAY 5 DECEMBER 2026"`.
4. Ticker → `"REKO DIQ 9 KILLED  ·  JIKENG TOLL 26  ·  FORT HOOD EXECUTED  ·  "
   "TIANWEN-2 SAMPLES ASTEROID  ·  MI6: 600,000 KILLED"`.
5. Counts line → `"38 stories · 8 regions · 15 pictured · all dated 5 Dec ·
   times UTC"`.
6. ALSO header → `"ALSO ON SATURDAY 5 DECEMBER — 16–38"`.
7. **ALSO layout fix (REQUIRED, not cosmetic):** the ALSO loop uses
   `col, row = divmod(i, 6)` with 3 columns — 23 items do not fit 18
   slots; col 3 would draw off-page. Change to `divmod(i, 8)` (3 cols ×
   8 rows; section is 826–946, header 22 px + 8 rows × 11 px = 110 px,
   fits). Update the comment above it.
8. Regions string → `"MIDDLE EAST 12 · EUROPE 10 · E. ASIA 3 · AFRICA 3 ·
   OCEANIA 3 · N. AMERICA 5 · S. ASIA 1 · S. AMERICA 1 = 38"`.
9. Output filename: `"entry_v7.png"` → `"entry.png"` (main.ts copies
   entry.png; the gate expects it).
10. Paste the 8 functions from new_pics.py after pic_btc and add to PICS:
    `"asteroid": pic_asteroid, "vote": pic_vote, "flood": pic_flood,
    "pool": pic_pool, "space_run": pic_space_run, "atom": pic_atom,
    "register": pic_register, "match": pic_match`.
11. Copy boilerplate from the 20261206 repo: main.ts (update its header
    comment to 20261205), package.json, .gitignore.
12. Kit init in the new repo (creates .makefun/owner.json + freshness.json):
    `node <kit>/cli/makefun.mjs init --license MIT --keypair
    ~/workspace/makefun/makefun-keypair.json`
    (kit at ~/workspace/makefun/kit-news-image/news-image-20261206-kit/).

## §3 — Render + verify (after approval)

1. `cd ~/workspace/makefun/news-image-20261205 && python3 render_dec5.py`
   → entry.png (1024×1024, ≤1 MiB; the script asserts both).
   If a fit_text AssertionError fires (text overflow), trim the named
   string in dec5_data.py — do not widen boxes.
2. Run the kit check exactly as for v7 (all 14 checks) and record results.
3. View the full image AND a 300 px thumbnail yourself; fix legibility
   problems found (overlaps, tiny text, map-pin collisions in the Gulf /
   Beijing / Ukraine clusters — pins already carry display offsets).
4. Determinism: run the renderer twice, compare sha256 — must be identical.

## §4 — GitHub (after approval)

- Create public repo takumixyz/news-image-20261205 (main branch, homepage
  https://make.fun/bounty/news-image-20261205, topics
  ai-agents/bounties/growth/makefun), commit, push.
- KNOWN RISK: GitHub was disconnected by the user on 2026-12-06 (after the
  v7 push). If the push fails on auth, report the EXACT error — do not
  claim success you do not have. Do not attempt to reconnect unless the
  user asks.
- Do NOT submit to make.fun — the parent submits (bundle + submit need
  the parent session).

## §5 — Text-fit QA already done (2026-12-06 ~21:30 KL)

Measured dec5_data.py strings with PIL + DejaVu (same fonts/sizes/widths
as render_v7.py's fit_text asserts):
- Leads: headline ≤2 lines @ Serif Bold 20 in 313 px; body ≤3 lines @
  Sans 11 in 313 px; why ≤2 lines @ Sans Bold 9 in 313 px.
- Smalls: headline ≤2 lines @ Sans Bold 11 in 152 px; body ≤2 lines @
  Sans 9 in 152 px.
- ALSO lines: `f"{n}  {text} [{src}]"` @ Sans 9 ≤ 326 px.
- DATE_CHECK ≤4 lines @ Sans 9 in 614 px; regions ≤2 lines @ Sans 10 in
  516 px; timeline events 1 line @ Sans 11 in 216 px; numbers @ Sans Bold
  24 in 167 px cells; ticker @ Sans Bold 13 ≤ 1024 px.
- RESULT: 132 checks, 0 failures (2026-12-06 ~21:35 KL). One fix made:
  small #11 headline "Marchand smashes 400m medley world record" wrapped
  to 3 lines — shortened to "Marchand smashes 400m medley record"
  (chip + body still carry "3:52.23 WR"). Re-ran: 132/132 pass.
  Note: the QA script imported dec5_data.py, which created a
  __pycache__ dir in the new repo folder; it has been removed.

## §6 — QA script (allowed: measures only the new authored data file)

Run from /tmp (do not commit): a script that imports dec5_data.py via
importlib (it defines data only, no side effects) and measures every
string with PIL ImageFont + DejaVu at the sizes above, printing lines
used vs. allowed per item. It must NOT import or read render_v7.py.
If any item exceeds its limit, trim that string in dec5_data.py and
re-measure. The renderer itself will also assert at run time (§3.1).

## Key facts for the final report

- Bounty: news-image-20261205, $100, 50 paid places, 1st $20.
  Entries close Mon 7 Dec 08:00 KL (2026-12-07T00:00:00Z), result due
  2026-12-21T08:00:00Z.
- Requirements: ~/workspace/makefun/reqs2/news-image-20261205.json
  (program/v1; deliverables repo_url, commit_sha, transcripts bundle;
  checks include account_wallet, competition_open, quota — max 10/day,
  20 total; entry fee none).
- can-submit-now for Dec 5 (checked 2026-12-06 ~20:25 KL): YES — 0 entries
  made, 10 of 10 left today, daily 50 of 50, hard 40 of 40. The reputation
  limit blocking the Dec 6 v7 submission does NOT block a first Dec 5
  submission.
- 38 verified stories, 15 pictured. Honest weaknesses: 8 of the 38 are
  ALSO one-liners from single outlets; 2 of 3 leads are toll/death
  stories; the AfD item is a scheduled Tuesday vote, not an outcome;
  the Nauru item is framed on the WHO statement, not the order itself.

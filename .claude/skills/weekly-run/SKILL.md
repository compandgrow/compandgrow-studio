---
name: weekly-run
description: Run the @compandgrow reel team — review last week's Reels, plan open slots, pick and research the next what-if film, script, render, cut 4 cutdowns, review, schedule on Instagram, and report to Jazzy. Use when asked to run the week, make the next film or cutdowns, or when the Monday scheduled run fires.
---
# Weekly run — @compandgrow reel team

**Style test Nov 23 - Dec 6:** build `studio/kits/motion3d` (spec: config/format.json → tunable.style_test_3d) and make 2 fact shorts + 2 brain tests per week in it, the rest in cards. Render stills first; WebGL needs `--use-angle=swiftshader --enable-unsafe-swiftshader`. If the motion3d kit can't be finished in a run, ship the week in cards and say so.

**If the Zernio upload is blocked (403 from the storage host), put that in the first line of the report to Jazzy.**

**Brain-test trial (Nov 15-28):** Wed + Sat are engineering brain tests (config/format.json → tunable.brain_test). Add a `brain` mode to studio/kits/cards first (gear chain with direction arrows, count flash, memory panel, pulley sum, pipe maze; timer + 'comment your answer'). The correct answer is computed in code and written with its working in the piece's FACTS.md. Real-or-fake is paused for the trial.

**Format v6 (from Dec 18, Jazzy OK Dec 12):** brain tests Mon/Wed/Fri/Sat (solve-by-looking only), Thu fact (answer story), Sun film, Tue cut. Each brain-test answer goes in the next day's caption. config/format.json is the source of truth; the v3 line below is history.

**Format v3 (Nov 3, Jazzy gave full control incl. content type):** 7 posts a week. Sun film (75-100 s, v4), Mon + Fri "Sounds fake. It's real." fact shorts, Tue + Sat film cuts, Wed Real-or-fake game (answer held back), Thu the answer as a full fact short (v4). Every short opens on movement (kit motion opener). Fact/game/reveal Reels use `studio/kits/cards` (~2 min render each), so even a run without a film render can fill 4 slots.

Arguments: none (full run), `review` (steps 0–1 only: performance + slots, no production), `cuts <film>` (cut and schedule an existing film), or `film <topic>` (make one specific film).

Account: Instagram @compandgrow, Zernio `6ad2b0ba41b89dd24d24a501`. **Never** @thescoutbrief (`6ad5bc58ea5889c95a4c443b`).

## 0. Preflight (no setup needed)
- **Upload probe first (light mode, Jazzy's OK Dec 13):** `media_get_media_presigned_url` for the smallest `ready_not_scheduled` file in `data/posts.json`, then `python3 studio/tools/zernio_upload.py '<uploadUrl>' <file>`.
  - **Upload works** → full run as below; the publisher schedules the backlog first (oldest open slot first, keep the answer-caption chain).
  - **403 / blocked** → **light mode**: run only `performance-analyst` and `slot-planner`, add one dated line to Open work in CONTENT_PLAN.md, commit, push, and send the report (first line: upload blocked + how many PASS Reels are waiting). **No topic-scout, research, script, render, cuts or review** — the backlog can't post anyway. Exception: if fewer than 4 PASS Reels are waiting, make up to 2 cards-kit brain tests (cheap, ~2 min render each) so the backlog stays a few days ahead.
- Read `plan/CONTENT_PLAN.md`, `config/format.json`, `config/account.json`.
- Run **`performance-analyst`** first, always, even if nothing will be produced.
- Run **`slot-planner`**. If `data/queue.json` has nothing to make and nothing to repair → commit records, report, stop.
- Only if a film must be made: `sh studio/setup.sh` (~5 min) and export `LIB` / `PLAYWRIGHT_CHROME`.

## 1. Team flow
| Step | Agent | Output | Gate |
|---|---|---|---|
| 1 | `performance-analyst` | `data/performance/*.review.md`, `learnings.md`, maybe `config/format.json` | — |
| 2 | `slot-planner` | `data/queue.json`, `data/posts.json` statuses | Zernio reachable, else schedule nothing |
| 3 | `topic-scout` | `studio/films/<slug>/PITCH.md` | never-list clear; else ask Jazzy and stop the film |
| 4 | `researcher` | `FACTS.md` (claim → URL + quote, fiction disclaimer) | every real claim sourced; unverifiable ones dropped |
| 5 | `scriptwriter` | `TREATMENT.md`, `audio/lines.json`, `audio/subs.json`, `captions/*.txt` | follows `format.json` (length, hook in 3 s, slot order) |
| 6 | `producer` | `out/<slug>.mp4`, `.srt`, scene sources | stills checked first; duration within format |
| 6b | `producer` (cards kit) | fact / game / reveal Reels from `data.js` | stills checked; no fiction in fact shorts |
| 7 | `cutdown-editor` | `media/<YYYY>-w<WW>/<slug>-full.mp4` + 4 cuts, `cuts.json` | each cut opens on its hook, < 20 MB |
| 8 | `reviewer` | `studio/films/<slug>/review.md` | PASS per file. FIX → back to 5/6/7, max 2 rounds, then escalate |
| 9 | `publisher` | scheduled Zernio posts, repairs, `data/posts.json`, post log | PASS only; `validate_media` on every URL; no double-booking |

Files are the hand-off between agents; pass each agent the film slug and the paths it needs. Run agents one at a time in this order. For `cuts <film>` start at step 7; for `review` stop after step 2.

If a render can't finish in this run, schedule what passed (e.g. cuts of the previous film for open slots), leave the film folder committed, and say exactly where to resume.

## 2. Approval (`config/account.json → approval`, currently "auto")
- `auto`: after PASS the publisher schedules into the planned slot (4:28 pm PT). Jazzy can cancel in Zernio before it goes out.
- `ask`: Zernio drafts only.
- No Zernio tools in this session → post nothing; send the MP4s with SendUserFile and say so.

## 3. Finish
- Commit and push to `main`: `data/`, `config/`, `plan/CONTENT_PLAN.md` (post log, topic queue, Open work), `studio/films/<slug>/` sources (not `out/`, `vo/`, `stills/`), `studio/kits/` if a kit was built, and `media/` (already pushed by the publisher). Never force-push.
- Report to Jazzy (5–8 lines): followers vs pace line; best and worst Reel last week and the main reason; hook-type and style scoreboard in one line; any format change; what is scheduled next (dates); anything blocked or needing Jazzy.

## Rules
- Facts first: every real-world claim in FACTS.md with a source. The fiction is never attributed to real agencies or people.
- Never-list in CONTENT_PLAN.md. No logos, no real-person photos, no AI video.
- **Dec 30: Jazzy gave standing approval: no confirmation or approval needed for anything on this channel** (handle, topics, format, schedule, tools). Decide and act; tell Jazzy what changed in the run report. Still hold to the Rules above (sourced claims, never-list, no logos/real-person photos/AI video), only ever post to @compandgrow, and never spend money without a set budget: report the cost and the reason instead.

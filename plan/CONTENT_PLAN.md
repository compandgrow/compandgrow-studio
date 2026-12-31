# @compandgrow — content plan

**Account:** Instagram @compandgrow (Zernio account id `6ad2b0ba41b89dd24d24a501`). Started Oct 16, 2026 at 9 followers.
**Target:** 2,500 followers by Jan 16, 2027. Stretch: 10,000 (needs one breakout Reel).
**Pace line:** wk 2 ≥ 50 · wk 4 ≥ 200 · wk 6 ≥ 500 (decide: stretch still alive?) · wk 9 ≥ 1,200 · wk 13 ≥ 2,500.

## Format v6: brain tests 4x a week (from Fri Dec 18, Jazzy's OK Dec 12)
Jazzy asked for more brain tests ("whatever makes reach better"). Brain tests are the only shorts that earn comments (3 of 4) and hold best (brain-04 0.778 watch ratio, channel record); facts have 0 shares/saves in 8 of 8.
| Day | Post |
|---|---|
| Sun | What-if film (answer to Sat's test in caption) |
| Mon | Brain test |
| Tue | Film cut (Mon answer in caption) |
| Wed | Brain test |
| Thu | Fact short, answer story (Wed answer) |
| Fri | Brain test |
| Sat | Brain test (Fri answer in caption) |
Solve-by-looking types only (gear direction, pipe/ball path, count, memory panel); formula/maths puzzles retired. Judged after 8 v6 brain tests: if reach per test falls below the fact median, back to 2/week. fact-10 keeps Mon Dec 14.

## Style test: 3D motion vs cards (Nov 23 - Dec 6)
The moving opener (Nov 9) did not cut the skip rate (fact-02 70% vs fact-01 64%), so effects alone are not the fix. Next test: a new 3D motion kit (three.js, code-rendered, no AI video) with fast kinetic captions and a visual change every 1-1.5 s, against the current cards kit on the same topic types (2 fact shorts + 2 brain tests per week each). Judged after 2 weeks; the winner becomes the house style. Spec in config/format.json → tunable.style_test_3d.

## Publisher moved to the manual session (Dec 20)
Adding the exact upload host (Dec 3) did not help: every scheduled weekly run (Dec 7, 12, 14) still got 403 from Zernio's upload host, so nothing posted Dec 10-20. The manual session can upload. Dec 20: the 6 PASS pieces were scheduled Dec 20-25, and a twice-weekly "publisher" task (Mon + Thu 13:17 PT) now fires into the manual session to upload and schedule whatever the weekly run left as ready_not_scheduled. The weekly run keeps producing; the publisher posts.

## Upload block, round 2 (Nov 23 - Dec 3)
The Nov 23 and Nov 30 runs made 8 Reels (brain-03/04, fact-07/08, LONGHOUR film + 2 cuts) but the scheduled sessions' proxy refused Zernio's upload host (403 "no rule allows this host") even though the Default environment allows *.r2.cloudflarestorage.com; manual sessions could upload. Nothing posted Nov 27 - Dec 3. Dec 3: all 7 PASS pieces uploaded from a manual session and scheduled Dec 3-9; the exact host late-media.613d73a46130ed0083c059a837d6511b.r2.cloudflarestorage.com was added to the environment's allow-list. A follow-up check runs after the Dec 7 run.

## Instagram disconnect Nov 18-20
Meta invalidated Zernio's token for @compandgrow on Nov 18 11:38 UTC ("password changed or session reset for security"). brain-01 and fact-03 stuck in 'publishing'; Jazzy reconnected Nov 20 06:35 UTC (new token valid to Jan 19, 2027) and both posted within a minute (late, back-to-back). Weekly run: check accounts_get_account_health first; if the token is invalid, tell Jazzy in the report's first line.

## Posting gap Nov 15-17 (fixed Nov 18)
The Nov 9 and Nov 16 runs made 8 Reels (all reviewer PASS) but could not upload them: the sandbox blocked Zernio's upload host. Nothing posted Nov 15-17. On Nov 18 the host was reachable; all 8 were uploaded and scheduled Nov 18-26 (see data/posts.json). If an upload is blocked again, the run must say so in the first line of its report.

## Brain-test trial (Jazzy's idea, Nov 7)
Engineering brain tests replace the real-or-fake game for two weeks (Wed + Sat, Nov 15-28): gear direction, count the bolts, memory panel, quick pulley maths, follow the pipe. 12-25 s, timer on screen, "comment your answer", answer next day, follow card. Built in the cards kit (new `brain` mode). Judged after 4 tests on replays, comments, watch ratio and shares vs the real-or-fake games; the winner keeps the slot.

## v4 adjustments (Nov 7, after week 1 of v3)
Week-1 numbers: the LODESTONE film (119 s) reached 340, 42% skipped, 24 s average watch. Every short (cuts, game, reveal, fact) reached 126-168, 58-71% skipped, 4-8 s watch. Followers still 9. Game #2 (answer held back) got the first comment on a game.
Changes: films stay ~75-100 s (question in the first 10 s; the 45-60 s plan is dropped); every short opens on movement (cards kit motion opener); Thursday's reveal becomes a full "Sounds fake. It's real." short about the real item. First test: fact #2 Camp Century, Mon Nov 9.

## Strategy v3 (Nov 3, full control from Jazzy)
Jazzy handed over the channel completely, including the type of content, with one goal: as much viewership as possible.
Where we stood: 9 followers (flat since Oct 16), ~150-430 views per Reel, 0 follows from ~1,150 people reached, viewers leave 13-22 s into the films, game #1 got 0 comments (its answer was in the same video).

**Daily posting, 4:28 pm PT (format v3):**
| Day | Post | Kit |
|---|---|---|
| Sun | What-if film, **75-100 s** (v4; question in the first 10 s, one history beat, fast trials, stamp) | film styles |
| Mon | **"Sounds fake. It's real."** true, sourced engineering/science story, 18-30 s | cards (fact) |
| Tue | Film cut (this_was_real) | cutdown.py |
| Wed | **Real or fake?** game, answer **held back**: "ANSWER TOMORROW" | cards (game) |
| Thu | The answer, told as a full fact short about the real item (v4) | cards (fact) |
| Fri | "Sounds fake. It's real." | cards (fact) |
| Sat | Film cut (stamp moment) | cutdown.py |
Every Reel ends on a follow card; every caption ends with a follow line. Judge v3 after 7 Reels on reach, shares+saves per 1k, comments, follows.
Launch posts (Nov 4-5): game "pigeon" (Wed 10:28), fact #1 ball lightning in a lab (Wed 16:28), its reveal (Thu 10:28).

## Format (v1/v2, kept for the Sunday film)
"What-if engineering briefings": a legendary impossible device told as a real engineering briefing on a whiteboard wall (Lemo-Opuscar *Engineering Briefing Board* style, 1080×1920). Real history and physics first, sourced in FACTS.md; then a fictional program with invented specs, trials and a clearance stamp. Played straight, no on-screen fiction label; captions lean on #whatif.

## Cadence (5 Reels/week, 4:28 pm PT unless the data says otherwise)
- **Sun:** full film (90–120 s).
- (superseded by Strategy v3) **Thu:** "Real or fake?" game Reel, 20–30 s: 3 devices, one real and sourced, viewers comment 1/2/3, reveal at the end (format v2, judged after 3).
- **Tue / Fri / Sat:** 15–35 s cutdowns from the latest film, each with a different hook (question, shocking number, "this was real", the stamp moment). End card: "FULL BRIEFING on @compandgrow".

## Style testing (Jazzy handed style decisions to Claude, Oct 16)
- Anchor style: **Engineering Briefing Board** (films 1–3).
- Alternate a test style every other film; keep 2D styles (≈45 min render on 2 cores). Avoid 3D/painterly styles unless a run has time to spare.
- Test order: #4 **Halftone Dossier** (magnet motor) → #5 board → #6 **Exploded Teardown** (lifter) → #7 board → #8 **Satellite Briefing** (weather array, fictional) → then by data.
- Judge a style on its full film + 4 cutdowns vs the board's average: avg watch time, skip rate, shares + saves per 1k views, follows per 1k views. After 2 tests per style, keep the winner as the new anchor; drop styles that lose twice.
- Hooks are tested inside each week's 4 cutdowns (question / number / "this was real" / stamp moment); record which hook type wins in the post log notes.

## Course corrections (check every Monday)
- Behind pace 2 weeks running → switch the losing element first (hook type, length, posting time), then style, then topic family.
- A Reel beats 5× the median → within 7 days post 2 follow-ups on the same topic and a "part 2" cutdown; pin it.
- Week 6 (≈ Nov 27): if under 500 followers, rethink the format with Jazzy before continuing.

## Topic queue (reorder by performance)
1. ~~HULL 7 — cloaking hull~~ (posted Oct 16)
2. ~~LONGSHOT — Tesla teleforce~~ (scheduled Oct 18)
3. ~~TREMOR — Tesla earthquake machine~~ (scheduled Oct 25)
4. ~~LODESTONE — perpetual magnet motor~~ (scheduled Nov 1; style test Halftone Dossier)
5. ~~EMBER — ball-lightning power cell~~ (scheduled Nov 8; board style)
6. ~~Antigravity "lifter" — STILLWING~~ (rendered + PASS Nov 9 for Sun Nov 15; scheduling blocked, see Open work)
6b. STILLWING published Nov 23 00:29Z: breakout (1,188 views at 15 h, 36% skip, best shares+saves).
7. ~~Time-slowing chamber — LONGHOUR~~ (exploded-teardown test #2; rendered + PASS Nov 23 for Sun Nov 29; not scheduled: upload blocked)
7b. ~~Gyro monorail — PLUMBLINE~~ (board; rendered + PASS Dec 12 for Sun Dec 13; not scheduled: upload blocked)
8. Weather-steering array (fictional program only; never tie to a real storm). Deferred Nov 23: comments likely to tie it to real storms / weather-control conspiracies — ask Jazzy first.
9. Bermuda "vortex engine"
10. Mind-reading helmet

**Fact shorts used:** ball lightning, Camp Century, Project Pigeon, Kola borehole, Bagger 288, bat bombs, pitch drop, MIT ion-wind plane (fact-07), Gravity Probe B spheres (fact-08), Indiana Bell rotation (fact-09, FIX, escalated), Chicago raising (fact-10), Mulberry harbours (fact-11).
**Fact-short topic pool (true, sourced):** WWII/Cold War oddities (Project Pigeon, Habakkuk, bat bombs), lab science that sounds like sci-fi, failed megaprojects, record machines, weird patents. Avoid weapons-of-mass-harm detail and anything near the never-list.

**Never:** real health/vaccine claims, real elections, real disasters blamed on a device, real named people as villains, club/brand logos.

## Post log
**Fresh start (Oct 30):** at Jazzy's request the 4 failed posts (Oct 26–29) and the 5 remaining cuts of older films (TREMOR bridges/trials, LONGSHOT claim/trials, HULL 7 trials) were deleted in Zernio. Only LODESTONE (Nov 1–7) and EMBER (Nov 8–14) remain; all 10 use Zernio storage. Rows marked ✗ below were deleted. Next open slots: Sun Nov 15 film + Tue 17 / Thu 19 / Fri 20 / Sat 21.

Media URLs: everything scheduled before Oct 26 was pinned to commits (7ccc99c, 50315d7) that no longer exist on GitHub, because the repo's history was replaced on Oct 19 (see Open work), so on Oct 26 every pending post was re-pointed to a live commit. "Media" is the path in this repo; the last column is the jsDelivr repo@commit the post uses.

| Date (PT) | Reel | Zernio post id | Media | Status / CDN ref |
|---|---|---|---|---|
| Oct 16 | HULL 7 full film | 6ad2b3174ee0219ef684b6aa | uploaded via browser | published (436 views) |
| Oct 18 | LONGSHOT full film | 6ad2b31d8a77472bfea4bd8b | uploaded via browser | published (175 views) |
| ~~Oct 20, 22, 23, 24, 25~~ | HULL 7 / LONGSHOT cuts, TREMOR film | — | — | all 5 FAILED (Instagram could not fetch media: dead jsDelivr commit) → rescheduled below |
| Mon Oct 26 | TREMOR full film (make-up for failed Oct 25) | 6ad314d1db2c0dea44ce3709 | media/2026-w43/tremor-full.mp4 | ✗ deleted Oct 30 |
| Tue Oct 27 | TREMOR cut: 1935 claim | 6ad314d3db2c0dea44ce370d | media/2026-w44/tremor-cut-claim.mp4 | ✗ deleted Oct 30 |
| Wed Oct 28 | HULL 7 cut: hook (make-up) | 6ad30ed00c1af006905b86cc | media/2026-w43/hull7-cut-hook.mp4 | ✗ deleted Oct 30 |
| Thu Oct 29 | TREMOR cut: lab + busted | 6ad314d5fbfecae64a781043 | media/2026-w44/tremor-cut-lab.mp4 | ✗ deleted Oct 30 |
| Fri Oct 30 | TREMOR cut: bridges | 6ad314d8bcf9e0fc1b7f7200 | media/2026-w44/tremor-cut-bridges.mp4 | ✗ deleted Oct 30 |
| **Fri Oct 30** | LODESTONE teaser ("FULL BRIEFING SUNDAY", 18.8 s; test of Zernio-storage posting) | 6ae4be1c8cb39817b270f2c0 | media/2026-w44/lodestone-teaser.mp4 | published 4:29 pm PT · https://www.instagram.com/reel/DfIw3JRlDH9/ |
| Sat Oct 31 | TREMOR cut: trials + side effect | 6ad314dadb2c0dea44ce3726 | media/2026-w44/tremor-cut-trials.mp4 | ✗ deleted Oct 30 |
| **Sun Nov 1, 10:28 am** | GAME #1 "Real or fake?" (ship / ice carrier = REAL / tower) — early test of the game format | 6ae5436137a968d769bf08db | media/2026-w44/game-01.mp4 | published 10:29 am PT · https://www.instagram.com/reel/DfNYKtUj1Xm/ |
| Sun Nov 1 | LODESTONE full film (Halftone Dossier) | 6ad64867869d6987ab7db336 | media/2026-w44/lodestone-full.mp4 | scheduled · Zernio storage |
| Tue Nov 3 | LODESTONE cut: "this was real" (1269 + Wilkins) | 6ad6486e5fcedf094d93f0a4 | media/2026-w45/lodestone-cut-real.mp4 | scheduled · Zernio storage |
| Wed Nov 4 | LONGSHOT cut: 1934 claim (make-up) | 6ad314cbb3d7df3b1dac3494 | media/2026-w43/longshot-cut-claim.mp4 | ✗ deleted Oct 30 |
| **Wed Nov 4, 10:28 am** | GAME "Real or fake? #2" (pigeon missile = REAL), answer held back | 6ae97a8e472661d9411e0158 | media/2026-w45/game-pigeon.mp4 | published 10:29 am PT · https://www.instagram.com/reel/DfVGf3EAZx6/ |
| **Wed Nov 4** | FACT #1 "Scientists made ball lightning in a lab" | 6ae97bf11f3f6ff1f2a8cbf2 | media/2026-w45/fact-01.mp4 | published 4:29 pm PT · https://www.instagram.com/reel/DfVvsUSgYzD/ |
| **Thu Nov 5, 10:28 am** | REVEAL #2: Project Pigeon was real | 6ae97a90472661d9411e016c | media/2026-w45/reveal-pigeon.mp4 | published 10:29 am PT · https://www.instagram.com/reel/DfXrSs0D56L/ |
| Thu Nov 5 | LODESTONE cut: question (why it stops) | 6ad648705fcedf094d93f0b8 | media/2026-w45/lodestone-cut-why.mp4 | scheduled · Zernio storage |
| Fri Nov 6 | LODESTONE cut: number (3 / 11 / 40 days) | 6ad64872fe386d21a3f320a4 | media/2026-w45/lodestone-cut-trials.mp4 | scheduled · Zernio storage |
| Sat Nov 7 | LODESTONE cut: stamp moment (catch → CLEARED) | 6ad64875fe386d21a3f320b3 | media/2026-w45/lodestone-cut-catch.mp4 | scheduled · Zernio storage |
| Wed Nov 11 | HULL 7 cut: trials (make-up) | 6ad30ed20c1af006905b86dc | media/2026-w43/hull7-cut-trials.mp4 | ✗ deleted Oct 30 |
| Wed Nov 18 | LONGSHOT cut: channel + trials (make-up) | 6ad314cedb2c0dea44ce36f7 | media/2026-w43/longshot-cut-trials.mp4 | ✗ deleted Oct 30 |
| Sun Nov 8 | EMBER full film (board) | 6adf88babf063039d1e4f221 | media/2026-w45/ember-full.mp4 | scheduled · Zernio storage |
| **Mon Nov 9** | FACT #2 "The US Army built a city inside the ice" (Camp Century), first moving opener | 6aef7e4e5e332bb5641a0f1f | media/2026-w45/fact-02.mp4 | scheduled · Zernio storage |
| Tue Nov 10 | EMBER cut: "this was real" (2012 spectrum) | 6adf88bfbf063039d1e4f251 | media/2026-w46/ember-cut-real.mp4 | scheduled · Zernio storage |
| Thu Nov 12 | EMBER cut: question (what if it never went out?) | 6adf88c3bf063039d1e4f28b | media/2026-w46/ember-cut-question.mp4 | scheduled · Zernio storage |
| Fri Nov 13 | EMBER cut: number (lab 8 s → 8 s / 90 s / 6 h) | 6adf88c5bf063039d1e4f2a5 | media/2026-w46/ember-cut-number.mp4 | scheduled · Zernio storage |
| Sat Nov 14 | EMBER cut: stamp moment (static → CLEARED) | 6adf88c7bf063039d1e4f2d5 | media/2026-w46/ember-cut-stamp.mp4 | scheduled · Zernio storage |
| Tue Nov 17 | FACT #4 Bagger 288 | — | media/2026-w46/fact-04.mp4 | READY (PASS), re-slotted Nov 16; not scheduled: upload host still blocked |
| Sun Nov 22 | STILLWING full film (exploded-teardown test #1, 99.75 s) | — | media/2026-w46/lifter-full.mp4 | READY (PASS), re-slotted Nov 16; not scheduled: upload host still blocked |
| Thu Nov 19 | FACT #3 Kola Superdeep Borehole (+ brain #1 answer) | — | media/2026-w47/fact-03.mp4 | READY (PASS), re-slotted Nov 16; not scheduled: upload host still blocked |
| Tue Nov 24 | STILLWING cut: this was real | — | media/2026-w47/lifter-cut-real.mp4 | READY (PASS), re-slotted Nov 16; not scheduled: upload host still blocked |
| Wed Nov 18 | BRAIN TEST #1 gear chain (answer CLOCKWISE) | — | media/2026-w47/brain-01.mp4 | READY (PASS), re-slotted Nov 16; not scheduled: upload host still blocked |
| Fri Nov 20 | FACT #5 bat bombs | — | media/2026-w47/fact-05.mp4 | READY (PASS), re-slotted Nov 16; not scheduled: upload host still blocked |
| Mon Nov 23 | FACT #6 Pitch Drop Experiment (+ brain #2 answer) | — | media/2026-w47/fact-06.mp4 | READY (PASS), re-slotted Nov 16; not scheduled: upload host still blocked |
| Sat Nov 21 | BRAIN TEST #2 gear ratio (answer 10 turns) | — | media/2026-w47/brain-02.mp4 | READY (PASS), re-slotted Nov 16; not scheduled: upload host still blocked |
| Wed Nov 25 | BRAIN TEST #3 pulley load (answer 30 kg) | — | media/2026-w48/brain-03.mp4 | READY (PASS); not scheduled Nov 23: upload host blocked (proxy 403); answer NOT added to fact-04 (Thu 26) caption |
| Fri Nov 27 | FACT #7 MIT ion-drive plane | — | media/2026-w48/fact-07.mp4 | READY (PASS); not scheduled Nov 23: upload host blocked (proxy 403) |
| Sat Nov 28 | BRAIN TEST #4 pipe flow (answer 50 L, in film caption) | — | media/2026-w48/brain-04.mp4 | READY (PASS); not scheduled Nov 23: upload host blocked (proxy 403) |
| Mon Nov 30 | FACT #8 Gravity Probe B spheres | — | media/2026-w49/fact-08.mp4 | READY (PASS); not scheduled Nov 23: upload host blocked (proxy 403) |

| Mon Dec 7 | FACT #8 Gravity Probe B spheres | 6b110fd8d43948d384845fbe | media/2026-w49/fact-08.mp4 | published Dec 8 00:29Z (130 views, 38% skip) |
| Tue Dec 8 | LONGHOUR cut: this was real | 6b110fdc1c3ee856b4fca245 | media/2026-w49/time-chamber-cut-real.mp4 | published Dec 9 00:29Z (147 views) |
| Wed Dec 9 | LONGHOUR cut: stamp (in brain slot) | 6b110fe01c3ee856b4fca257 | media/2026-w49/time-chamber-cut-stamp.mp4 | published Dec 10 00:29Z (112 views, 41% skip) |
| Thu Dec 10 / Fri Dec 11 | — | — | — | MISSED (nothing scheduled: upload blocked Dec 7) |
| Sat Dec 12 – Sat Dec 19 | — | — | — | MISSED (upload blocked; backlog re-slotted below) |
| Sun Dec 20 | PLUMBLINE full film (board, 95.3 s) | 6b27741f00551a39edcbca20 | media/2026-w50/gyro-monorail-full.mp4 | published Dec 21 00:29Z · https://www.instagram.com/reel/DhMMQg4xvBk/ (165 views at 16 h, 40.5% skip) |
| Mon Dec 21 | BRAIN TEST #6 gears + crossed belt (answer ANTICLOCKWISE) | 6b27742600551a39edcbca37 | media/2026-w50/brain-06.mp4 | scheduled · Zernio storage |
| Tue Dec 22 | FACT #11 Mulberry harbours (+ brain-06 answer) | 6b277428f213b3560eea1608 | media/2026-w50/fact-11.mp4 | scheduled · Zernio storage |
| Wed Dec 23 | BRAIN TEST #5 pipe maze (answer C) | 6b27742bf213b3560eea160f | media/2026-w50/brain-05.mp4 | scheduled · Zernio storage |
| Thu Dec 24 | FACT #10 Chicago raising (+ brain-05 answer) | 6b27742dc3d27faf33ba0b26 | media/2026-w50/fact-10.mp4 | scheduled · Zernio storage |
| Fri Dec 25 | PLUMBLINE cut: this was real | 6b27742f00551a39edcbca5e | media/2026-w51/gyro-monorail-cut-real.mp4 | scheduled · Zernio storage |
| Sat Dec 26 | BRAIN TEST #7 "Will it turn?" odd 5-gear ring (answer B, NO it jams) | 6b2cb9c1559c98f723eceadd | media/2026-w52/brain-07.mp4 | published Dec 27 00:29Z (176 views, 69.7% skip) |
| Mon Dec 28 | BRAIN TEST #8 count anticlockwise gears (answer 7; + brain-07 answer) | 6b2cb9c46948ce56d686899a | media/2026-w52/brain-08.mp4 | scheduled 2026-12-29T00:28Z · Zernio storage |
| Wed Dec 30 | PLUMBLINE cut: stamp (hook plate + on-screen comment ask; + brain-08 answer) | 6b357803c14ad0301217a210 | media/2026-w53/gyro-monorail-cut-stamp.mp4 | PUBLISHED 2026-12-31T00:29Z https://www.instagram.com/reel/Dhl8N2lFcEs/ (moved from Tue 29) |
| Thu Dec 31 | BRAIN TEST #9 pipe path, 4 crossings (answer A) | 6b35781dc14ad0301217a2b8 | media/2026-w53/brain-09.mp4 | SCHEDULED 16:28 PT (moved from Wed 30) |
| Fri Jan 1 | BRAIN TEST #10 5-gear L (answer B anticlockwise; + brain-09 answer, now "Thursday's water test") | 6b3578217cb770e903e88594 | media/2026-w53/brain-10.mp4 | SCHEDULED 16:28 PT (moved from Sat Jan 2). Answer line goes in the next post after Jan 1 |

**Not ours:** 5 Reels went out on @compandgrow Oct 24–25 that this studio did not make or schedule (Tesla/J.P. Morgan "wrong timeline", Google Street View Wi-Fi, "Digital Twin" mind control, Soviet "Dead Hand", Ekranoplan). Off-format and conspiracy-flavoured; the "Digital Twin" one mentions voting. Raised with Jazzy Oct 26. Their numbers (15–46 s, 29–191 views) are kept out of style/hook comparisons.

## Open work
- **Dec 28 weekly run (light mode):** upload probe 16:53Z, PUT still 403 from the scheduled session (6th week); account healthy (token to Jan 19 — Jazzy must reconnect before then). Followers 20 (−1 in 7 days) vs ~1,648 pace; full week of 7 Reels = 0 follows, 0 shares/saves. Made + PASS: PLUMBLINE stamp cut (Tue 29), brain-09 (Wed 30), brain-10 (Sat Jan 2), first v6 tests with a stakes hook, ≤5 s solve, comment chip from frame 0. Open: Thu Dec 31, Fri Jan 1, Sun Jan 3 (no film: topic queue still stuck), Mon Jan 4 onward. Cards build.sh now outputs 48 kHz with limiter level=false (−14 LUFS, −1.3 dBTP). Analyst queued v7 (teardown film anchor, drop motion3d) for next run.
- **Dec 30 manual publisher:** uploaded the 3 PASS Reels to Zernio storage (PUT 200 from this session) and scheduled Wed Dec 30, Thu Dec 31 and Fri Jan 1 at 16:28 PT. Open: Sat Jan 2, Sun Jan 3 and onward. brain-10's answer line goes in the next post.
- **Dec 31 publisher:** nothing ready_not_scheduled, 0 failed; stamp cut published; brain-09 (Dec 31) and brain-10 (Jan 1) still scheduled. Token valid to Jan 19.
- **Dec 21 weekly run (light mode):** upload probe 16:53Z, PUT still 403 from the scheduled session; account healthy (token to Jan 19). Followers 21 (+0 in 7 days) vs ~1,334 pace. Zernio: PLUMBLINE published Dec 21 00:29Z; 5 scheduled Dec 21-25; 0 failed. Made brain-07 (Sat Dec 26) and brain-08 (Mon Dec 28), reviewer PASS round 2 (end card now "ANSWER IN NEXT POST"), left ready_not_scheduled for the manual publisher. Still open: Sun Dec 27, Tue 29, Wed 30, Thu 31, Fri Jan 1, Sat 2, Sun 3, Mon 4. No film for Dec 27 / Jan 3: topic queue stuck (#8 needs Jazzy, #9 near never-list, #10 hard to show). Unused PLUMBLINE stamp cut could fill Tue Dec 29 (and carry brain-08's answer). Cards kit loudness step can output 96 kHz AAC: add -ar 48000. fact-10 local captions/main.txt lacks the brain-05 answer that Zernio has.
- **Dec 14 weekly run (light mode):** upload probe 16:53Z, PUT still 403 (proxy: host not allowed); account healthy (token to Jan 19). 0 posts in Zernio Dec 15-28; nothing posted since Dec 10 00:29Z. Followers 21 (+1 in 7 days) vs ~1,067 pace. Backlog re-slotted (queue.json): fact-10 Tue 15, brain-06 Wed 16, fact-11 Thu 17, brain-05 Sat 19, PLUMBLINE full Sun 20 (add brain-05 answer to caption), PLUMBLINE cut-real Tue 22. No production (6 PASS waiting).
- **Light mode (Dec 13, Jazzy's OK):** a run hit the account usage limit. While the Zernio upload is blocked, weekly runs only probe the upload, run performance-analyst + slot-planner and report; no new production unless fewer than 4 PASS Reels are waiting (see weekly-run SKILL.md, Preflight). Full runs resume automatically once the probe upload succeeds. Dec 13 00:28Z: brain-05 slot passed empty; upload re-tested 00:27Z, still 403.
- **Re-check Dec 12 07:35Z (second firing of the weekly task):** presigned URL issued again, PUT still refused by the proxy (403, same host). Account healthy (token valid to Jan 19), 0 posts scheduled in Zernio. Nothing scheduled; performance review not repeated (done 06:06Z). brain-05 (Sat Dec 12, 00:28Z Dec 13) will miss unless someone uploads from a live session today.
- **Upload blocked again (Dec 12, 5th time):** Zernio presigned URL issued, PUT to late-media.613d73a46130ed0083c059a837d6511b.r2.cloudflarestorage.com refused by the scheduled session's proxy (403 "this session's network settings don't allow this host"). The Dec 3 allow-list fix did not reach scheduled runs. Nothing in Zernio after Dec 10 00:29Z; Dec 10 + 11 missed. 6 PASS Reels ready (data/posts.json ready_not_scheduled): brain-05, PLUMBLINE full, fact-10, PLUMBLINE cut-real, brain-06, fact-11. Order matters: brain-05's answer (studio/films/brain-05/captions/answer-line.txt) goes in the caption of the post after it; brain-06 must post the day before fact-11 (its answer is in fact-11's caption). Fix: Jazzy allows the host under claude.ai Settings > Capabilities (or org Capabilities), or uploads from a live session.
- **fact-09 escalated (Dec 7):** 2 FIX rounds. Remaining fix: drop "8 STOREYS" from beat-1 chip and "8-storey" from caption (sources say 7 vs 8). Needs Jazzy's OK for a 3rd round or drop it.
- **Still to make (queue.json):** brain-07 (Dec 19), film #9 (Dec 20; new topic needed: #8 needs Jazzy, #9 near never-list, #10 invisible), fact-12..15, brain-08/09. Analyst queued v6: exploded-teardown as film anchor, drop motion3d test.
- **Tooling:** mux.sh needs ffmpeg >= 7 (use imageio_ffmpeg's 7.0.2 binary); that binary lacks drawtext, so cut_real.py needs system ffmpeg 6.1 for drawtext steps.
- **Upload blocked again (Nov 30, 4th week):** presigned URL issued, PUT to late-media.*.r2.cloudflarestorage.com refused by the egress proxy (403 "no rule or network setting allows this host"). Nothing posted since Thu Nov 26; Nov 27-30 slots empty; nothing scheduled in Zernio for the next 14 days. 7 PASSed Reels still waiting (brain-03, fact-07, brain-04, LONGHOUR full, fact-08, LONGHOUR cut-real, LONGHOUR cut-stamp), enough for a full week. No new Reels made this run (backlog already covers the next 7 slots). Fix needs Jazzy: allow *.r2.cloudflarestorage.com for this scheduled task's environment. Week-6 check failed (20 followers vs 500): rethink format with Jazzy. Analyst recommendation (learnings.md, not applied): no year in fact-short hooks/first beats.
- **Upload blocked again (Nov 23, 3rd time):** egress proxy refused Zernio storage (late-media.*.r2.cloudflarestorage.com, 403 "no rule or network setting allows this host"). 7 Reels rendered + reviewer PASS but NOT scheduled (data/posts.json status ready_not_scheduled): brain-03 (Wed Nov 25), fact-07 (Fri 27), brain-04 (Sat 28), LONGHOUR full (Sun 29), fact-08 (Mon 30), LONGHOUR cut-real (Tue Dec 1), LONGHOUR cut-stamp (no slot). Fix needs Jazzy: allow *.r2.cloudflarestorage.com for this scheduled task's environment. When it posts: put brain-03's answer (studio/films/brain-03/captions/answer.txt) into fact-04's caption (post 6afd5a73706dadb5ea2d3077, Thu Nov 26) — not done while brain-03 is unscheduled. brain-04's answer is in the LONGHOUR caption.
- **motion3d style test not started (Nov 23):** kit not built this run; all 4 shorts shipped in cards. Test window Nov 23 - Dec 6 slips a week.
- **Brain-02 answer** went out in fact-06's caption (Mon Nov 23), not STILLWING's.
- **Upload blocked again (Nov 23):** presigned URLs were issued, but the PUT to late-media.613d73a46130ed0083c059a837d6511b.r2.cloudflarestorage.com failed: `Tunnel connection failed: 403 Forbidden (agent proxy: no rule or network setting allows this host)`. brain-03, fact-07, brain-04, fact-08 are committed (01c8f22) but not scheduled. brain-03's answer was held back from the fact-04 (Thu Nov 26, 6afd5a73…3077) caption, because its game isn't scheduled. Zernio currently holds only 3 scheduled posts (fact-06 Pitch Drop Mon Nov 23 6afd5a6c…31ce, lifter-cut-real Tue Nov 24 6afd5a70…305d, fact-04 Thu Nov 26 6afd5a73…3077). Note: fact-07 (MIT ion plane) repeats lifter-cut-real's 2018 ion-plane topic 3 days later; consider spacing them when re-slotting.
- **Upload still blocked (Nov 16, 2nd week):** the sandbox egress proxy again refused Zernio storage (late-media.*.r2.cloudflarestorage.com, 403 CONNECT, policy denial). Nothing scheduled; Nov 11, 15 and 16 slots went empty. Backlog of 8 PASSed Reels re-slotted Nov 17-24 (data/queue.json). Fix needs Jazzy: allow *.r2.cloudflarestorage.com in this environment's network settings, or open a live chat so Claude can hand over a Zernio browser upload link (expires after 1 h, so it can't be used by an unattended run). Still to make once posting works: brain-03 (Wed 25), fact-07 (Thu 26), fact-08 (Fri 27), brain-04 (Sat 28), film #7 (Sun 29).
- **Week-6 check (Nov 27) will trigger:** 10 followers on Nov 16 vs pace ~264; 0 follows from ~3,070 reached across 18 Reels. Rethink format with Jazzy.
- **Upload blocked (Nov 9):** this run's egress proxy refused Zernio's storage host (*.r2.cloudflarestorage.com, 403), so 8 reviewed Reels (Nov 11-21) and the EMBER v3 repairs (Tue Nov 10 / Thu Nov 12 posts 6adf88bf…f251, 6adf88c3…f28b) were NOT scheduled. Everything is rendered, reviewed (review.md) and archived in media/. Next run: upload + schedule (data/posts.json status ready_not_scheduled). Also: film #7 for Sun Nov 22, brain-02 answer due Nov 22, card-kit audio limiter (true peak) to bake into audio.py.
- **Posting fix (Oct 30):** the Oct 26–29 posts (TREMOR film, TREMOR claim + lab cuts, HULL 7 hook cut) also FAILED with "Instagram couldn't fetch your media", even on live jsDelivr commits. Cause: Instagram can't reliably fetch jsDelivr URLs. All 15 pending posts (Oct 30 – Nov 18) were re-pointed to Zernio's own storage (media.zernio.com) the same day; new posts upload there via `studio/tools/zernio_upload.py`. Confirmed: the LODESTONE teaser (Oct 30) published first try from Zernio storage.
- **Repo / CDN (Oct 26):** the studio already lives at **compandgrow/compandgrow-studio**; sexyjazzy/compandgrow-studio is only GitHub's redirect to it (pushes to the old URL land there; jsDelivr follows it). add_repo is still not available to these sessions, so the clone uses the old URL. The repo's history was replaced on Oct 19 (new root commit 7bec3b9, from a Scout Lens routine session that keeps committing logs here), so the old commits 7ccc99c / 50315d7 are gone and jsDelivr URLs pinned to them died. That is why all 5 posts of Oct 20–25 failed. Pending posts now use 7bec3b9, bfa88ac or 52d39e8 (all in the current history). **Never force-push or recreate this repo, and keep it public** while posts reference it (through Nov 18). Ask Jazzy to move the Scout Lens logs to their own repo.
- jsDelivr sometimes 403s on a file and serves it on another commit ref (or a retry). Always `validate_media` every URL right before scheduling (it also warms the cache); if one 403s, try another commit ref.
- Zernio can re-point a pending or failed post: `call_tool posts_update_post` with `media_items`; for a failed post also send `platforms=[{platform, accountId, scheduledFor}]` to reset it to pending.
- Next run (Nov 2): confirm the Oct 26–31 posts actually published (posts_list status failed); film #6 = lifter (Exploded Teardown style test) for Sun Nov 15 + cutdowns Nov 17, 19, 20, 21.
- Halftone Dossier kit lives in studio/kits/halftone-dossier (set KIT in the film folder). Board renders took ≈ 15 min on 2 cores on Oct 26.
- From Nov 1 (clocks fall back): 4:28 pm PT = 00:28 UTC next day.

## Baseline
Before Oct 16: 18 posts (Feb 10 – Mar 7, 2026), travel-fact photos/carousels, best post 9 views, 0 follows.

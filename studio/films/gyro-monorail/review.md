# Review: gyro-monorail (PLUMBLINE, board, film #8)
Reviewer agent, round 1, Sat 2026-12-12. Format v5.

## 1. Sun Dec 13 full film: PASS, with 2 things to do before scheduling and 1 check still open
File: the film is at `media/2026-w51/gyro-monorail-full.mp4`. It is not at `media/2026-w50/` as the brief and cuts.json say (see gate A).

- **Specs:** 95.29 s (allowed 75-100). 1080x1920, H.264 High, yuv420p, 24 fps, AAC 48 kHz. 12.6 MB. Loudness -14.0 LUFS, true peak -2.9 dBTP. blackdetect found no black frames.
- **Hook:** frame 0 is the cover. It shows the full car on one rail with THIS 22-TON TRAIN / STANDS ON ONE RAIL in big text. The VO line is 8 words and is spoken from 0.3 to 3.6 s. The payoff text is on screen from frame 0. The question "So why doesn't it fall?" comes at 6.9 s, inside 10 s. The proof "It carried 40 passengers" comes at 10.95 s. No year is spoken.
- **Numbers:** each spoken number matches its subtitle digits: 22-ton, 40, 2, 9,000, 40, 2°, 300 m, 12, 70 km/h, 1.2 km, 60, 90 km/h, 41. 179 spoken words (max 240). Sampled subtitles are in sync at 11, 49, 52, 56, 60, 64, 70 and 84-95 s.
- **Facts:** every real-world claim maps to a FACTS.md row and is worded no stronger than it:
  - 22-ton (row 8); one rail (rows 1, 7); 40 passengers (row 10); "rock it / wouldn't roll" and the chip "could not be induced… to roll · 1909 press report" (row 14; the cut words are only "to show any tendency", and the meaning is kept); 2 gyroscopes spinning opposite ways (rows 2, 12); "push it back up" (physics line).
  - The 1910 public rides in London (row 15) have no number. "It worked. Nobody bought it." (row 17). "The fear: if the gyros stop, it falls." (row 18; no one is blamed).
  - The scale model on a steel wire rope, with chips 1907 · 1:8 MODEL · 6 FT (rows 3, 5). The chips PATENTED 1903 · LOUIS BRENNAN and 1909 · 40 FT · 22 TONS (rows 1, 7, 8, 11).
  - The film has none of the dropped items: no 50 passengers, no speed, no Churchill, no War Office, no scrapped car. No line, chip or caption says the real car never fell or never tipped.
- **Fiction:** the title card reads PLUMBLINE · FILE 08 · A WHAT-IF PROGRAM. Each trial is labelled "TRIAL 0x · PLUMBLINE" and runs on a "test cable" with a carriage shaped differently from the real car. The Brennan chip flies off at about 24.5 s, and the PLUMBLINE title lands at about 37 s. The end pull-back shows the real car's chips but not the Brennan chip. No agency, army, museum, company or person is named for the program, the trials, the 41 minutes or the specs.
- **THE FEAR beat (29.5-33.1 s):** the gyro glow fades. Then a dashed tilted outline of the car appears with a curved arrow and the chip THE FEAR, while the solid car stays upright on the rail. It reads as a labelled hypothetical, not an accident.
- **Never-list / visuals:** clean. Everything is code-drawn with generic stick figures. There are no photos, logos or museum marks, and the gorge and river are unnamed.
- **End card:** NEXT CASE SUNDAY / FOLLOW @compandgrow is readable. The comment ask (POWER CUT AT MID-SPAN… COMMENT A NUMBER) sits in the last 3 s, clear of the subtitle strip.
- **Caption (`captions/gyro-monorail-full.txt`):** first line has 7 words; body claims are sourced (rows 7-10, 15, 17, 18); #whatif is included; 9 hashtags; ends with a follow line.
- **brain-05 answer in the caption:** "C" is correct. I re-ran `puzzle.py` in a scratch copy. It gives answer C with 8 crossings, 7 of them on the wet path, and the capped pipes end at A and B. The output is byte-identical to `answer.json`. The caption text matches `captions/answer.txt`.

**Gates (publisher, before scheduling):**
- A. Archive path: move `media/2026-w51/gyro-monorail-full.mp4` to `media/2026-w50/gyro-monorail-full.mp4`. Dec 13 falls in ISO week 50, and cuts.json and the brief already point there. Alternatively, fix cuts.json `file`. The file itself does not change.
- B. The caption says "Yesterday's pipe test: C." That is only true if brain-05 actually goes out on Sat Dec 12 at 16:28 PT. Right now `data/queue.json` shows brain-05 as not scheduled (`zernio_post: null`, upload blocked). If brain-05 misses Dec 12, remove the whole "Yesterday's pipe test…" paragraph from this caption. Put the answer in the caption of the day after brain-05 actually posts.

**Open check:** I could not re-open the sources. WebFetch permission for SMG (co27065), Grace's Guide (Louis_Brennan) and Engineers Ireland was not granted, and I did not work around it. The facts check above uses the exact quotes recorded in FACTS.md. Before scheduling, someone needs to open the hook source (SMG: "40ft long, weighed 22 tons") plus two others (Nature 1909 or Grace's for "40 persons"; the Spectator 1907 wire rope). If they match, this PASS is final.

**Optional fixes (not blocking; only worth doing if a re-render happens anyway):**
1. 49-56 s: during the pan into TRIAL 01, a scrap of the gorge and the clipped label "n"/"no" stay at the top-right edge.
2. 70-84 s: the TRIAL 01 label is clipped at the left edge ("LUMBLINE"/"LINE"), and its HELD stamp is cut off at the top. The SPIN-DOWN clock covers the "WIND 70 KM/H" chip.
3. 88 s: the "NEVER SWITCH IT OFF" line under CLEARED is small and pale on a phone. The subtitle and VO carry it.
4. 31.8-33.1 s: THE FEAR outline is only on screen for about 1.3 s, and the REAL chip sits inside it. Next time, fade REAL out during THE FEAR, or show the outline 1 s earlier.

## 2. Tue Dec 15 cut-real: PASS (the same source check is still open)
File: `media/2026-w51/gyro-monorail-cut-real.mp4`.
- **Specs:** 33.13 s (allowed 15-35). 1080x1920, H.264 High + AAC. 9.5 MB. Loudness -13.7 LUFS, true peak -1.7 dBTP. No black frames. The end card is 2.24 s with no audio, which is intended.
- **Hook:** frame 0 shows the car on its rail. The plate A REAL 22-TON TRAIN / BALANCED ON ONE RAIL fully covers the film's burned-in hook text. x1 is 9 words, has no year and is spoken from 0.25 to 4.0 s. Text is on screen from frame 0.
- **Content:** segments are c2-c5 and c7-d1. Every claim is in FACTS.md: rows 1, 2, 3, 5, 7, 8, 10-12, 14, 15 (as a chip), 17, 18. THE FEAR outline is dashed and labelled. The Brennan chip is gone by about 18 s, and PLUMBLINE · A WHAT-IF PROGRAM comes in at about 27.5 s. The cut never says the real car never fell.
- **Ask:** the ask HOW LONG A CABLE WOULD YOU CROSS? COMMENT A NUMBER (M) runs over the last 3 s and is gone before the end card. The end card FULL BRIEFING / on @compandgrow · FOLLOW is readable.
- **Caption (`captions/gyro-monorail-cut-real.txt`):** first line has 8 words. Claims are sourced (rows 2, 3, 5, 10, 12, physics line). #whatif is included; 8 hashtags; ends with a follow line. It points to the full briefing, which posts 2 days earlier.

## Orchestrator follow-up, Sat 2026-12-12
- Gate A done: full film moved to media/2026-w50/gyro-monorail-full.mp4 (cuts.json updated).
- Gate B: brain-05 could not be scheduled (upload blocked), so the "Yesterday's pipe test: C" paragraph was removed from captions/gyro-monorail-full.txt and saved to studio/films/brain-05/captions/answer-line.txt for the post that follows brain-05.
- Source spot-check (re-opened today): SMG co27065 ("40ft long, weighed 22 tons", patented 1903, White City 1910, "not adopted"); Wikipedia Gyro monorail ("carried 40 people", counter-rotating gyro pairs, 1910 White City); Spectator 18 May 1907 (model "upon a steel-wire rope"); Wikipedia Louis Brennan ("fears that the gyroscopes might fail"). Commercial Motor 1909 ("could not be induced ... to roll") could not be re-opened today (fetch refused); it stands on the Dec 7 researcher's FACTS.md quote. PASS stands for both files.

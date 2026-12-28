# Review: gyro-monorail-cut-stamp (PLUMBLINE stamp cut, Tue Dec 29 16:28 PT), round 1, 2026-12-28

**media/2026-w53/gyro-monorail-cut-stamp.mp4: FIX**
**captions/cut-stamp.txt: FIX**

## Passes
- 1080x1920, H.264 High + AAC LC, 48 kHz stereo. 25.9 s (cut range 15–35). 5.3 MB.
- Loudness -13.8 LUFS, true peak -2.9 dBTP. No black frames. 2.2 s of silence under the end card only.
- Lines e5–f5 are pure fiction. The spoken numbers match the subtitle digits (1.2 km / 60 tons / 90 km/h / 41 minutes).
- Fiction: on screen it is labelled only "TRIAL 0x · PLUMBLINE" and "FILE 08 · PLUMBLINE". Nothing names Brennan or any real agency, army, museum, company or person. The FACTS.md fiction disclaimer is present. The caption calls it "our what-if program".
- The brain-08 answer line is correct. answer.json lists 7 anticlockwise gears (G2, G4, G5 next to yellow, plus G6, G7, G10, G11 three meshes out). Odd mesh distance means anticlockwise, and there are 11 gears.
- The countdown and the CLEARED / NEVER SWITCH IT OFF stamp are readable.

## Video: FIX
1. **Frame 0 (cover) is weak and carries a stale subtitle.** At 0.00 s the subtitle strip still shows the faded "A 70 km/h crosswind. Held." (trial 2's line). The frame is mostly trials 01–02 (already HELD), TRIAL 03 is half-drawn ("TR") and the bottom half is empty. The 1.2 km label only arrives at about 2.5 s, 60 T at about 3 s and 90 km/h at about 5 s. Learnings rules 3–4 call for frame 0 to show a big, readable claim with a number.
   Fix: add a cut-only hook plate from 0.0 to 3.0 s in the top-middle safe area, the same way gyro-monorail-cut-real covered its opener, for example `TRIAL 03 · 60 TONS` / `ON ONE CABLE, 1.2 KM`. Keep the label small: `PLUMBLINE · what-if`. Also blank the subtitle strip for the first 2–3 frames, or start the segment at about 64.78 if the "T" of e5 survives.
2. **End card collides with the board (23.7–25.9 s).** The "PLATFORM" label shows through and beside "FULL BRIEFING" ("FULL BRIEFINGTFORM"), and the carriage's platform box sits on the card's top edge. Make the card fully opaque, or move it to y ≈ 1700 below the subtitle. It must not overlap any board text.
3. **On-screen comment ask (learnings rule 6, needed before about 8 s).** The cut has none, and caption-only asks have earned 0 comments in 16 of 16 Reels. Add a chip from about 3 s to 8 s: `POWER CUT AT MID-SPAN: HOW MANY OF 41 MIN WOULD YOU RIDE? COMMENT A NUMBER`. Put it above the subtitle strip, clear of the countdown. It will need two lines at a readable size.

Note, not a fix: from 18 to 20 s the black SPIN-DOWN countdown plate covers the trial-02 "WIND 70 KM/H" and "12 T" chips. That framing comes from the film. Since those chips are old information it is acceptable, but if you re-render, keep the plate clear of chips.

## Caption: FIX
4. Line 1 is currently brain-08's answer line (27 words). `caption.first_line` requires the hook or the comment question, at most 10 words. Put the hook first and move the answer line into the body, above the follow line, as the brain-08 caption does.
5. The hook line "1.2 km of cable. 60 tons. A 90 km/h crosswind at mid-span. Held. Then the catch." has 16 words. Cut it to at most 10, for example: `60 tons. One cable. 1.2 km. Then the catch.` (9 words).
The rest passes: 8 hashtags including #whatif, a follow line, no real-world claims, and the fiction is labelled.

---
# Round 2, 2026-12-28 (re-cut via cut_stamp.py): **PASS** (video and caption)
- **Specs:** 1080x1920, H.264 High + AAC LC, 48 kHz. 25.9 s. 5.1 MB. Loudness -13.8 LUFS, true peak -2.9 dBTP. No black frames.
- **Fix 1 (cover), done:** frame 0 now carries an opaque plate at y 250–590: `PLUMBLINE · what-if` / `TRIAL 03 · 60 TONS` / `ON ONE CABLE, 1.2 KM`. It is big, readable and labels the fiction. The stale subtitle is patched out (the strip is empty at 0.00 s), and the e5 subtitle shows from about 0.1 s. The plate only covers the trial-01 carriage. Trial 03 and the subtitle strip stay clear (checked at 0 and 1.5 s).
- **Fix 3 (comment ask), done:** from 3 to 8 s there is a cream box at the same position: "POWER CUT AT MID-SPAN. HOW MANY OF THE 41 MINUTES WOULD YOU STAY ON? COMMENT A NUMBER". It reads well at phone size and doesn't hide the trial-03 carriage, the 60 T or 1.2 km labels, or the subtitle (checked at 5 s). It is gone before the countdown appears at about 16 s.
- **Fix 2 (end card), done:** the card is opaque at y 1240–1470. No board text shows through it, and it sits clear of the platform box above (about 12 px gap) and the subtitle below (checked at 24.5 s).
- **Fix 4 (caption order), done:** the caption now opens with the hook, and the brain-08 answer line (7 anticlockwise, matches answer.json) sits in the body above the follow line.
- **Fix 5 (hook length), done:** the hook is `60 tons. One cable. 1.2 km. Then the catch.`, 9 words.
- The fiction check still holds: only PLUMBLINE labels, no real agency or person, 8 hashtags including #whatif, ends with a follow line.

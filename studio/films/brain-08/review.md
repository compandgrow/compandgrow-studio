# Review: brain-08 (HOW MANY TURN ANTICLOCKWISE?)
Reviewer agent, round 1, Mon 2026-12-21. File: media/2026-w52/brain-08.mp4 (loudness-normalised copy of out/brain-08.mp4).

**FIX** (2 items; the puzzle itself is correct and fair)

## Checked OK
- **Answer computed, correct.** Re-ran puzzle.py in a scratch copy: `7 [G2, G4, G5, G6, G7, G10, G11]`, clockwise G3, G8, G9. Outputs are byte-identical to the committed ones. I also checked it separately from the FACTS.md coordinates: 10 meshes for 11 gears, a tree, bipartite, and 7 gears an odd number of meshes from yellow (3 at distance 1 + 4 at distance 3). The answer is 7.
- **Drawing is fair.** The closest pair that does not mesh is yellow G1 and G9 (left), with a tip gap of 2.7 modules: about 43 px at full size, and still visibly open at phone size (360 px wide). It matters because a mesh there would change the count, so I checked it zoomed. It is clearly a gap, with no interleaved teeth. The next closest pairs (G10-G11, G6-G7, G1-G3) have gaps of 3.1 to 3.3 modules. Every real mesh shows interleaved teeth. The yellow arrow reads clockwise. Gear rotation is never animated (card zoom 1.00 to 1.03 and a yellow pulse only).
- **captions/main.txt** does not give its own answer. First line is 5 words. 8 hashtags including #whatif. "Eleven gears" and "12 seconds" match the video. The included line "Saturday's answer: B, NO, it jams. Five gears mesh in a closed ring..." matches brain-07's answer.json (NO, option B, odd 5-gear loop) and answer-line.txt.
- **Never-list:** nothing near it. No real-world claims, no logos, no people.
- **Frames:** strong frame-0 cover (title + moving cluster). The 12 to 1 countdown is readable. The FOLLOW end card runs about 5 s. No clipping or black frames. Text sits inside the safe area, same layout as brain-06.
- **Specs:** 21.8 s, 1080x1920, H.264 High 30 fps + AAC stereo, 8.0 MB, -14.4 LUFS, true peak -1.0 dBTP.

## FIX
1. **Audio sample rate is 96 kHz** (Instagram accepts at most 48 kHz). Re-encode the audio only:
   `ffmpeg -i media/2026-w52/brain-08.mp4 -c:v copy -af aresample=48000:resampler=soxr -c:a aac -b:a 192k -ar 48000 -movflags +faststart <out>`
   Reviewer test of that command: 48 kHz, -14.4 LUFS, -1.6 dBTP, 8.0 MB.
2. **"ANSWER TOMORROW" is not true on the current schedule.** It appears on the end card and in the caption ("Answer tomorrow."). brain-08 posts Mon Dec 28, but the Tue Dec 29 slot is empty (no cut made). Do one of:
   (a) fill Tue Dec 29 with a post (for example the remaining PLUMBLINE stamp cut) whose caption carries captions/answer-line.txt; or
   (b) re-render the end card as "ANSWER IN THE NEXT POST" and change the caption to match; or
   (c) schedule the publisher to pin captions/answer.txt as a comment on Tue Dec 29.

## Conditions for the publisher
- Keep the "Saturday's answer" line only if brain-07 actually posts Sat Dec 26 and no Sunday Dec 27 post already carries it. If brain-07 moves, reword or remove the line.

---
# Round 2 (Mon 2026-12-21): **PASS**
- FIX 1 is done. The audio is now 48 kHz AAC stereo, -14.9 LUFS (within ±1.5 of -14), true peak -1.7 dBTP.
- FIX 2 is done (option b). The end card reads "ANSWER IN / NEXT POST" with FOLLOW @compandgrow and SEND THIS TO AN ENGINEER. It is the last thing on screen, readable, and inside the safe area. captions/main.txt now says "Answer in the next post." and nothing else in it changed.
- Nothing else changed. puzzle.js, answer.json and FACTS.md are byte-identical to the round-1 puzzle.py re-run. index.html, audio.py and render.mjs are identical to studio/kits/cards/. data.js only has the new end title. The new contact sheet (fps=1) matches round 1 frame for frame apart from the end card: same hook cover, card, countdown and lock. No black frames.
- Specs: 21.9 s, 1080x1920, H.264 High 30 fps, 8.0 MB.
- Publisher conditions: (1) keep the "Saturday's answer" line only if brain-07 really posts Sat Dec 26 and nothing posts Sun Dec 27; (2) brain-08's answer (captions/answer-line.txt) must go in the caption of whatever post goes out next after Mon Dec 28, because Tue Dec 29 is still empty.

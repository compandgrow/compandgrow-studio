# Review: brain-07 (WILL IT TURN?)
Reviewer agent, round 1, Mon 2026-12-21. File: media/2026-w52/brain-07.mp4 (loudness-normalised copy of out/brain-07.mp4).

**FIX** (2 items; the puzzle itself is correct and fair)

## Checked OK
- **Answer computed, correct.** Re-ran puzzle.py in a scratch copy: `NO B | loop G5 -> G4 -> G3 -> G7 -> G6 -> G5`. puzzle.js, answer.json and FACTS.md are byte-identical to the committed ones. I also checked it separately from the FACTS.md coordinates: 8 meshes (centre distance = sum of pitch radii), the graph cannot be 2-coloured (the 5-gear ring is an odd loop), and gears.solve raises "odd loop". The answer is B: the train jams and the red gear does not turn.
- **Drawing is fair.** At t=6 s full size: the yellow arrow reads clockwise. The ring of 5 gears around an open centre is visible, and the red gear hangs off the plain ring gear. The closest pair that does not mesh is G3-G6, with a tip gap of 3.5 modules (about 58 px on screen), which reads clearly as not touching. Teeth interleave on every mesh. Gear rotation is never animated: the card only zooms slowly (1.00 to 1.03), the yellow arrow pulses and the "?" bobs. The hook wobbles ±2° as a whole, which gives away nothing.
- **captions/main.txt** does not give the answer. First line "Will the red gear turn?" is 5 words. 8 hashtags including #whatif. "Eight gears" and "10 seconds" match the video.
- **Never-list:** nothing near it. No real-world claims, no logos, no people, code-rendered.
- **Frames** (fps=1 contact sheet): frame 0 is a strong cover (title + moving puzzle). The 10 to 1 countdown is readable. Lock card is TIME'S UP + 3-2-1. The FOLLOW @compandgrow end card runs about 4.5 s. No clipped or overlapping text and no black frames. Layout matches brain-06 (PASS).
- **Specs:** 19.8 s, 1080x1920, H.264 High yuv420p 30 fps + AAC stereo, 6.9 MB, -14.3 LUFS, true peak -0.9 dBTP.

## FIX
1. **Audio sample rate is 96 kHz** (loudnorm upsampling; brain-05/06 were 48 kHz). Instagram accepts at most 48 kHz AAC, so re-encode the audio only:
   `ffmpeg -i media/2026-w52/brain-07.mp4 -c:v copy -af aresample=48000:resampler=soxr -c:a aac -b:a 192k -ar 48000 -movflags +faststart <out>`
   Reviewer test of that command: 48 kHz, -14.3 LUFS, -1.1 dBTP, 6.9 MB. Apply it to both media/ and out/.
2. **"ANSWER TOMORROW" is not true on the current schedule.** It appears on the end card (about 15.3-19.8 s) and in the caption ("Answer tomorrow."). brain-07 posts Sat Dec 26, but Sun Dec 27 has no post, so the answer only comes Mon Dec 28 in brain-08's caption. Do one of:
   (a) schedule a Sun Dec 27 post whose caption carries captions/answer-line.txt, then remove the brain-07 answer from brain-08's caption; or
   (b) re-render the end card as "ANSWER IN THE NEXT POST" and change the caption to "Answer in our next post."; or
   (c) keep the wording, and have the publisher post captions/answer.txt as a comment on brain-07 and pin it on Sun Dec 27 at 16:28 PT. Only take (c) if that step is actually scheduled.

---
# Round 2 (Mon 2026-12-21): **PASS**
- FIX 1 is done. The audio is now 48 kHz AAC stereo, -14.9 LUFS (within ±1.5 of -14), true peak -1.7 dBTP.
- FIX 2 is done (option b). The end card reads "ANSWER IN / NEXT POST" with FOLLOW @compandgrow and SEND THIS TO AN ENGINEER. It is the last thing on screen, readable, and inside the safe area. captions/main.txt now says "Answer in the next post." and nothing else in it changed.
- Nothing else changed. puzzle.js, answer.json and FACTS.md are byte-identical to the round-1 puzzle.py re-run. index.html, audio.py and render.mjs are identical to studio/kits/cards/. data.js only has the new end title. The new contact sheet (fps=1) matches round 1 frame for frame apart from the end card: same hook cover, card, countdown and lock. No black frames.
- Specs: 19.9 s, 1080x1920, H.264 High 30 fps, 6.9 MB.

# Review: brain-09 (pipe maze, Wed Dec 30 16:28 PT), round 1, 2026-12-28

**media/2026-w53/brain-09.mp4: PASS**

## Answer, checked independently
- I traced the routes in `puzzle.py` by hand, then re-ran the solver in a scratch copy. Its outputs match the committed `puzzle.js`, `FACTS.md` and `answer.json` byte for byte.
- Wet pipe (tap at 750,30): down to (750,170), left to (300,170), down to (300,460), right to (600,460), down to (600,640), left to (150,640), down to (150,800). That is **exit A**.
- Dry pipes: cap1 (150,30) goes to B and cap2 (450,30) goes to C. So only one exit is reachable from the tap, and the answer is unambiguous.
- There are 4 crossings: (450,170), (300,340), (450,460) and (450,640). All 4 are on the wet pipe and every one is a perpendicular pass with no T-joints. The closest elbow to any crossing is 80 px away, at (450,250).
- Collinear runs never touch. On x=450 the cap2 elbow (y 250) and the cap1 elbow (y 340) leave a visible gap of about 55 px on screen. On x=150 and x=750 the gaps are 300 px and 550 px.
- Over/under: the wet pipe is drawn last, so at all 4 crossings its dark outline cuts through the pipe underneath. It reads as passing over, on frame 0 and on the puzzle card. "Crossing pipes don't join." is on screen for the whole timer.

## Video
- 1080x1920, H.264 High + AAC LC, 48 kHz stereo. 17.8 s (brief 12–25). 4.5 MB.
- Loudness -14.0 LUFS, true peak -1.3 dBTP. No black frames, no silence.
- Frame 0 works as a cover: "4 CROSSINGS" tag, "ONE TAP. 3 EXITS. CAN YOU GET IT IN 5 SECONDS?" and the full maze, big and moving (rays, water dashes).
- The puzzle card has an 8-to-1 timer, a readable question, A/B/C chips and a "COMMENT A, B OR C" chip. Then the lock card with 3-2-1, then "ANSWER IN NEXT POST · FOLLOW @compandgrow". Nothing is clipped or overlapping, and the answer is never shown.

## Caption (captions/main.txt)
- First line has 8 words. The caption does not give the answer. 8 hashtags including #whatif. Ends with a follow line. "4 crossings" and "8 seconds" match the video.
- The answer line goes in the next post. That is brain-10 on Sat Jan 2, because Thu Dec 31 and Fri Jan 1 have no asset. If either of those slots gets filled, move `captions/answer-line.txt` into that post instead.

# Review: brain-10 (5-gear forked train, Sat Jan 2 16:28 PT), round 1, 2026-12-28

**media/2026-w53/brain-10.mp4: PASS** (video)
**captions/main.txt: FIX**

## Answer, checked independently
- I checked every gear pair from the FACTS.md coordinates, with module 13 and tip radius = pitch radius + 1 module.
  - G1-G2, G1-G3, G3-G4 and G4-G5 mesh: each centre distance equals the sum of the pitch radii (169.0, 182.0, 169.0, 162.5).
  - Every other pair is clear tip to tip. The closest is G1-G4 at 63 px (about 4.9 modules), then G2-G3 at 90 px and G3-G5 at 133 px. These gaps are plainly visible on the puzzle card, so there is no near-touch a viewer could misread.
- The mesh graph is a tree (5 gears, 4 meshes, no loop), so nothing jams.
- Directions: G1 clockwise, then G3 anticlockwise, G4 clockwise, G5 anticlockwise. G2 is a dead-end branch and turns anticlockwise. **Red is anticlockwise, option B.** This agrees with answer.json and FACTS.md.
- The yellow arrow on screen runs from the left, over the top, with its head at the bottom pointing left. That is clockwise, which matches the question. The A and B icons match their labels.

## Video
- 1080x1920, H.264 High + AAC LC, 48 kHz stereo. 17.8 s. 6.0 MB.
- Loudness -14.0 LUFS, true peak -1.3 dBTP. No black frames.
- Frame 0 has the hook text and the train, big and moving. The 8 s timer, both chips and "COMMENT A OR B" are readable. Then the lock card with 3-2-1, then ANSWER IN NEXT POST · FOLLOW. Nothing is clipped, and the answer is never shown.

## Caption: FIX
1. Line 1 is currently brain-09's answer line (26 words). `format.json → caption.first_line` says the first line must be the hook or the comment question, at most 10 words. The house pattern (brain-08, PLUMBLINE cut-real) is hook first and the previous answer in the body. Move the answer line down to just above "Follow @compandgrow…".
2. The hook line "5 gears, one push. Which way does the red gear turn?" has 11 words. Make it at most 10, for example: `5 gears. Which way does the red one turn? ⚙️` (9 words).
3. The answer line itself is correct. brain-09's true answer is A: the tap pipe runs down, then left, and zigzags to A through all 4 crossings. Optional wording fix: "the tap's pipe heads left first" becomes "the tap's pipe turns left first", because it drops a short way before turning. Keep this line only if no post goes out on Thu Dec 31 or Fri Jan 1. If one does, that post carries brain-09's answer instead.
Everything else passes: no answer of its own, 8 hashtags including #whatif, a follow line, and "8 seconds" matches the video.

---
# Round 2, 2026-12-28: caption PASS, so **brain-10 PASS overall**
- Line 1 is now `5 gears. Which way does the red one turn? ⚙️`, which is 9 words and doesn't give the answer.
- brain-09's answer line ("turns left first", answer A) has moved to the body, just above the follow line. It is correct. The caller confirms nothing posts on Thu Dec 31 or Fri Jan 1, so brain-10 is the post after brain-09.
- Still 8 hashtags including #whatif, and still ends with a follow line. The video is unchanged from round 1 (PASS).

# BRAIN TEST #7 — WILL IT TURN? (odd gear ring; type: direction / lock, solve by looking)
New twist on the gear tests (01, 06 asked "which way"): here the question is whether it moves at all. Frame 0 = the
train with the yellow arrow pulsing and the red "?" bobbing (gear rotation never animated) + "WILL IT TURN?".

- Puzzle card (10 s timer): "Someone pushes the yellow gear clockwise. Will the red gear turn?" A YES / B NO, IT JAMS.
- Train: yellow -> 1 gear -> a closed ring of 5 gears (open hole in the middle, clearly visible) -> red off the far side.
- Answer: **B, NO** (odd ring of 5: directions can't alternate round it, train locks). Bait: A, tracing one path and
  getting a direction. Computed in `puzzle.py` (BFS 2-colouring, odd loop recovered; gears.solve raises "odd loop").
- Lock: TIME'S UP / COMMENT YOUR ANSWER 3-2-1. End: ANSWER TOMORROW · FOLLOW · SEND THIS TO AN ENGINEER.
- 19.8 s. Slot Sat Dec 26. Answer line (captions/answer-line.txt) goes in brain-08's caption (Mon Dec 28; no Sunday film).

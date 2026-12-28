# brain-10 · Which way does the red gear turn? (5 gears, forked train)

Engineering brain test (format `tunable.brain_test`, type "focus / direction", solve by looking). No real-world claims;
the train is generated and solved by `puzzle.py` (gear geometry in `studio/kits/cards/brain/gears.py`).

## Answer
**ANTICLOCKWISE** (option B).

## Working (computed, `python3 puzzle.py`)
- Rule: two external spur gears in mesh turn opposite ways.
- Meshes measured from the coordinates (every other gear pair clears by at least 2.5 modules between tooth tips):
- G1-G2: centre distance 169.00 px = 104.0 + 65.0 (pitch circles touch)
- G1-G3: centre distance 182.00 px = 104.0 + 78.0 (pitch circles touch)
- G3-G4: centre distance 169.00 px = 78.0 + 91.0 (pitch circles touch)
- G4-G5: centre distance 162.50 px = 91.0 + 71.5 (pitch circles touch)
- The mesh graph is a tree (5 gears, 4 meshes, no loop), so every gear can turn and its direction is set by the parity
  of its mesh distance from the yellow gear: even = clockwise, odd = anticlockwise. `gears.solve()` agrees.
- Red (G5) is reached by G1 (yellow) -> G3 -> G4 -> G5 (red): distance 3 (odd) = **anticlockwise**.
- G2 (top) meshes only with yellow, a dead-end branch: it turns anticlockwise and drives nothing.
- Likely wrong answer: A, clockwise ("five gears, so the fifth turns like the first", which only holds for a straight
  chain; here one of the five is a side branch).
- The teeth interleave on all 4 meshes (worst error 5.6e-16 of a tooth pitch). Gear rotation is never animated.

| gear | teeth | centre (px) | pitch r | meshes from yellow | direction |
|---|---|---|---|---|---|
| G1 | 16 | (0.0, 0.0) | 104.0 | 0 | clockwise |
| G2 | 10 | (-43.7, -163.2) | 65.0 | 1 | anticlockwise |
| G3 | 12 | (179.2, -31.6) | 78.0 | 1 | anticlockwise |
| G4 | 14 | (258.6, 117.6) | 91.0 | 2 | clockwise |
| G5 | 11 | (216.5, 274.6) | 71.5 | 3 | anticlockwise |

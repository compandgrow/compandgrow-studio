# brain-07 · WILL IT TURN? (odd ring of gears)

Engineering brain test (format `tunable.brain_test`, type "focus / direction", solve by looking). No real-world claims;
the train is generated and solved by `puzzle.py` (gear geometry in `studio/kits/cards/brain/gears.py`).

## Answer
**NO, it jams** (option B).

## Working (computed, `python3 puzzle.py`)
- Rule: two external spur gears in mesh turn opposite ways. In a closed loop of meshing gears the directions must
  alternate all the way round, which only works if the loop has an even number of gears. An odd loop cannot turn.
- Meshes measured from the coordinates (every other gear pair clears by at least 2.5 modules between tooth tips):
- G1-G2: centre distance 150.00 px = 90 + 60 (pitch circles touch)
- G2-G3: centre distance 138.00 px = 60 + 78 (pitch circles touch)
- G3-G4: centre distance 150.00 px = 78 + 72 (pitch circles touch)
- G3-G7: centre distance 150.00 px = 78 + 72 (pitch circles touch)
- G4-G5: centre distance 138.00 px = 72 + 66 (pitch circles touch)
- G5-G6: centre distance 150.00 px = 66 + 84 (pitch circles touch)
- G5-G8: centre distance 144.00 px = 66 + 78 (pitch circles touch)
- G6-G7: centre distance 156.00 px = 84 + 72 (pitch circles touch)
- BFS from the yellow gear (G1 = clockwise) colours every gear opposite to the gear it was reached from. The mesh
  G5-G6 joins two gears that must both turn clockwise, which is impossible.
- The loop behind it (recovered from the BFS tree): G5 -> G4 -> G3 -> G7 -> G6 -> G5, 5 gears, odd. `gears.solve()` agrees: "odd loop: the train would lock".
- So no gear can turn, the yellow one included: pushing it just locks the train. The red gear (G8) does not turn.
- The teeth interleave on all 8 meshes (worst error 2.0e-10 of a tooth pitch after fine-tuning G6's heading to
  70.056 deg past G5's), so this is not a drawing of colliding teeth: the train could be assembled, it just cannot move.
- Likely wrong answer: A, yes (tracing one path from yellow to red and getting a direction, without noticing the ring).

| gear | teeth | centre (px) | pitch r | colour from BFS (before the clash) |
|---|---|---|---|---|
| G1 | 15 | (0.0, 0.0) | 90 | clockwise |
| G2 | 10 | (122.9, 86.0) | 60 | anticlockwise |
| G3 | 13 | (146.8, 221.9) | 78 | clockwise |
| G4 | 12 | (296.3, 235.0) | 72 | anticlockwise |
| G5 | 11 | (320.2, 370.9) | 66 | clockwise |
| G6 | 14 | (190.3, 445.8) | 84 | clockwise |
| G7 | 12 | (67.6, 349.3) | 72 | anticlockwise |
| G8 | 13 | (450.7, 431.8) | 78 | anticlockwise |

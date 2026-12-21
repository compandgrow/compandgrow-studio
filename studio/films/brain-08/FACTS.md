# brain-08 · How many turn anticlockwise? (gear cluster count)

Engineering brain test (format `tunable.brain_test`, type "count", solve by looking). No real-world claims; the cluster
is generated and solved by `puzzle.py` (gear geometry in `studio/kits/cards/brain/gears.py`).

## Answer
**7** gears turn anticlockwise (G2, G4, G5, G6, G7, G10, G11). The other 3 turn clockwise with the yellow gear.

## Working (computed, `python3 puzzle.py`)
- Rule: two external spur gears in mesh turn opposite ways, so a gear's direction depends only on whether it is an odd
  or even number of meshes away from the yellow gear (the cluster is a tree, 10 meshes for 11 gears: no loops,
  so nothing jams).
- Meshes measured from the coordinates (every other gear pair clears by at least 2.5 modules between tooth tips):
- G1-G2: centre distance 162.00 px = 90 + 72 (pitch circles touch)
- G1-G4: centre distance 156.00 px = 90 + 66 (pitch circles touch)
- G1-G5: centre distance 162.00 px = 90 + 72 (pitch circles touch)
- G2-G3: centre distance 144.00 px = 72 + 72 (pitch circles touch)
- G2-G9: centre distance 138.00 px = 72 + 66 (pitch circles touch)
- G3-G6: centre distance 132.00 px = 72 + 60 (pitch circles touch)
- G3-G7: centre distance 144.00 px = 72 + 72 (pitch circles touch)
- G4-G8: centre distance 138.00 px = 66 + 72 (pitch circles touch)
- G9-G10: centre distance 138.00 px = 66 + 72 (pitch circles touch)
- G9-G11: centre distance 132.00 px = 66 + 66 (pitch circles touch)
- BFS from G1 (clockwise): 3 gears touch it (1 mesh away, anticlockwise); 4 more are 3 meshes away
  (anticlockwise); the rest are 2 meshes away (clockwise). Count of anticlockwise gears = **7**.
- Tooth interleave check: worst error 8.9e-16 of a tooth pitch.
- Likely wrong answers: following a single chain and missing branches, or counting the yellow gear's neighbours only (3).

| gear | teeth | centre (px) | meshes from yellow | turns |
|---|---|---|---|---|
| G1 | 15 | (0.0, 0.0) | 0 | clockwise |
| G2 | 12 | (-124.1, 104.1) | 1 | anticlockwise |
| G3 | 12 | (-41.5, 222.1) | 2 | clockwise |
| G4 | 11 | (53.4, -146.6) | 1 | anticlockwise |
| G5 | 12 | (140.3, 81.0) | 1 | anticlockwise |
| G6 | 10 | (-126.4, 323.2) | 3 | anticlockwise |
| G7 | 12 | (68.8, 314.7) | 3 | anticlockwise |
| G8 | 12 | (178.4, -204.9) | 2 | clockwise |
| G9 | 11 | (-212.8, -1.6) | 2 | clockwise |
| G10 | 12 | (-200.8, -139.1) | 3 | anticlockwise |
| G11 | 11 | (-344.8, -1.6) | 3 | anticlockwise |

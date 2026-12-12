# brain-06 · Which way does the red gear turn? (gears + crossed belt)

Engineering brain test (format `tunable.brain_test`, type "focus / direction", solve by looking). No real-world claims;
the train is generated and solved by `puzzle.py` (gear geometry in `studio/kits/cards/brain/gears.py`).

## Answer
**ANTICLOCKWISE** (option B).

## Working (computed, `python3 puzzle.py`)
- Rules: two external spur gears in mesh turn opposite ways. A belt on two pulleys turns them the same way when it is
  open and opposite ways when it is crossed (the runs make an X between the pulleys). A pulley turns with the gear on
  its shaft.
- Meshes measured from the coordinates (every other gear pair clears by at least 2.5 modules between tooth tips):
- G1-G2: centre distance 150.00 px = 90 + 60 (pitch circles touch)
- G2-G3: centre distance 138.00 px = 60 + 78 (pitch circles touch)
- G3-G4: centre distance 150.00 px = 78 + 72 (pitch circles touch)
- G5-G6: centre distance 138.00 px = 72 + 66 (pitch circles touch)
- G6-G7: centre distance 150.00 px = 66 + 84 (pitch circles touch)
- G7-G8: centre distance 162.00 px = 84 + 78 (pitch circles touch)
- Belt: G4 pulley (r 40) to G5 pulley (r 40), centres 340 px apart, crossed. Its two
  runs are the internal tangents of the pulleys (checked tangent to 1e-6 px) and cross each other at
  (411, 202), 50% of the way down; both runs clear every other gear by more than 1 module.
- Path from the yellow gear: G1 -> G2 (mesh) -> G3 (mesh) -> G4 (mesh) -> G5 (crossed belt) -> G6 (mesh) -> G7 (mesh) -> G8 (mesh). That is 7 direction changes (6 meshes + 1 crossed belt), odd, so
  G8 turns opposite to G1. G1 clockwise -> G8 anticlockwise.
- Tooth interleave check: worst error 4.4e-16 of a tooth pitch.
- Likely wrong answer: A, clockwise (counting the 6 meshes and treating the belt as if it were open).

| gear | teeth | centre (px) | pitch r | turns |
|---|---|---|---|---|
| G1 | 15 | (0.0, 0.0) | 90 | clockwise |
| G2 | 10 | (141.0, 51.3) | 60 | anticlockwise |
| G3 | 13 | (266.0, -7.0) | 78 | clockwise |
| G4 | 12 | (410.9, 31.8) | 72 | anticlockwise |
| G5 | 12 | (410.9, 371.8) | 72 | clockwise |
| G6 | 11 | (281.2, 419.0) | 66 | anticlockwise |
| G7 | 14 | (145.3, 355.6) | 84 | clockwise |
| G8 | 13 | (-11.2, 397.5) | 78 | anticlockwise |

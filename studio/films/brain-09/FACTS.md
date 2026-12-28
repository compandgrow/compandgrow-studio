# brain-09 · Follow the water. Which exit: A, B or C?

Engineering brain test (format `tunable.brain_test`, type "track", solve by looking). No real-world claims; the pipe
layout is drawn, checked and solved by `puzzle.py`. On screen: water runs in at the red tap (top right); "Crossing pipes don't
join." The two other pipes start at bolted caps (dry).

## Answer
**Exit A.**

## Working (traced in code, `python3 puzzle.py`)
- All runs go into one bag of straight segments with no pipe identity. Joints exist only where two runs share an end
  point at a right-angle elbow (checked: 12 elbows, each joins exactly 2 runs; no T-joints, no straight hidden joins).
- 4 crossings, each a perpendicular pass strictly inside both runs, at least 55 px from any elbow or end
  and 60 px from each other; parallel runs that overlap are at least 60 px apart.
- Trace from the tap through shared end points only: (750, 30) -> (750, 170) -> (300, 170) -> (300, 460) -> (600, 460) -> (600, 640) -> (150, 640) -> (150, 800).
- Steps: down to (750, 170); left to (300, 170); down to (300, 460); right to (600, 460); down to (600, 640); left to (150, 640); down to (150, 800). Path length 1970 px, 4 crossings passed straight through.
- The capped pipes end at exits B, C, so only exit A is wet.
- Water animation runs only on the first straight run from the tap ((750, 30) -> (750, 170)), above every crossing.
- Likely wrong answer: C (straight under the tap; the wet pipe heads left first and C is fed by the middle capped pipe).

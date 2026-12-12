# brain-05 · Follow the water. Which exit: A, B or C?

Engineering brain test (format `tunable.brain_test`, type "track", solve by looking). No real-world claims; the pipe
layout is drawn, checked and solved by `puzzle.py`. On screen: water runs in at the top tap; "Crossing pipes don't
join." The two other pipes start at bolted caps (dry).

## Answer
**Exit C.**

## Working (traced in code, `python3 puzzle.py`)
- All runs go into one bag of straight segments with no pipe identity. Joints exist only where two runs share an end
  point at a right-angle elbow (checked: 18 elbows, each joins exactly 2 runs; no T-joints, no straight hidden joins).
- 8 crossings, each a perpendicular pass strictly inside both runs, at least 55 px from any elbow or end
  and 60 px from each other; parallel runs that overlap are at least 60 px apart.
- Trace from the tap through shared end points only: (450, 30) -> (450, 150) -> (230, 150) -> (230, 420) -> (700, 420) -> (700, 600) -> (300, 600) -> (300, 690) -> (750, 690) -> (750, 800).
- Steps: down to (450, 150); left to (230, 150); down to (230, 420); right to (700, 420); down to (700, 600); left to (300, 600); down to (300, 690); right to (750, 690); down to (750, 800). Path length 2310 px, 7 crossings passed straight through.
- The capped pipes end at exits A, B, so only exit C is wet.
- Water animation runs only on the first straight run from the tap ((450, 30) -> (450, 150)), above every crossing.
- Likely wrong answer: B (straight under the tap; the pipe heads left first). A is reachable only by the right-hand
  capped pipe.

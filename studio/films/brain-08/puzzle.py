"""brain-08: HOW MANY TURN ANTICLOCKWISE? A branching cluster of 11 spur gears. The yellow gear turns clockwise; how
many of the other gears turn anticlockwise? (prompt: COMMENT A NUMBER)

The answer is NOT typed in: gears are placed tangent to a parent gear at a given heading (the layout spec below was
picked by a random search for a compact, branching tree), the mesh graph is then measured from the coordinates
(brain/gears.py: touch = centre distance equals the sum of pitch radii, every other pair must clear by 2.5 modules),
directions are solved by BFS (gears.solve, which raises on an odd loop) and the anticlockwise gears are counted.
Writes puzzle.js, FACTS.md, answer.json.   python3 puzzle.py"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'kits', 'cards', 'brain'))
from gears import contacts, phase_chain, mesh_check, svg_gear, arrow_arc, bbox, Gear, solve

M = 12
# (name, teeth, parent index, heading from parent in screen degrees). Placement only: the meshes are measured below.
SPEC = [('G1', 15, None, 0), ('G2', 12, 0, 140), ('G3', 12, 1, 55), ('G4', 11, 0, 290), ('G5', 12, 0, 30),
        ('G6', 10, 2, 130), ('G7', 12, 2, 40), ('G8', 12, 3, 335), ('G9', 11, 1, 230), ('G10', 12, 8, 275),
        ('G11', 11, 8, 180)]
gs = []
for name, n, par, hd in SPEC:
    if par is None:
        gs.append(Gear(name, n, 0, 0, M)); continue
    p = gs[par]; d = p.r + M * n / 2; a = math.radians(hd)
    gs.append(Gear(name, n, p.x + d * math.cos(a), p.y + d * math.sin(a), M))

sol, E = solve(gs, 0, +1)                    # BFS over the measured mesh graph; raises on an odd loop
assert len(sol) == len(gs), 'a gear is not connected'
phase_chain(gs, E, 0)
err = mesh_check(gs, E)
assert err < 1e-9, err
acw = [g.name for i, g in enumerate(gs) if sol[i][0] == -1]
cw = [g.name for i, g in enumerate(gs) if sol[i][0] == +1 and i != 0]
ANSWER = len(acw)
adj = {i: [] for i in range(len(gs))}
for i, j in E:
    adj[i].append(j); adj[j].append(i)
dist = {0: 0}; q = [0]
while q:
    i = q.pop(0)
    for j in adj[i]:
        if j not in dist: dist[j] = dist[i] + 1; q.append(j)
assert all((dist[i] % 2 == 1) == (sol[i][0] == -1) for i in range(len(gs)))

# ---------- drawing ----------
YEL, STEEL, INK = '#f2c230', '#5d6fa3', '#111318'
parts = []
for i, g in enumerate(gs):
    if i == 0:
        g.style['plain'] = True
        mark = '<g class="pulse">' + arrow_arc(g.x, g.y, g.r * 0.6, -170, 75, w=16, head=34) + '</g>'
        parts.append(svg_gear(g, YEL, mark))
    else:
        parts.append(svg_gear(g, STEEL))
x, y, w, h = bbox(gs, 16)
s = max(w, h); x -= (s - w) / 2; y -= (s - h) / 2
P = {'view': f'{x:.1f} {y:.1f} {s:.1f} {s:.1f}', 'svg': ''.join(parts)}
open(os.path.join(HERE, 'puzzle.js'), 'w').write('window.PUZZLE = ' + json.dumps(P) + ';\n')

word = {1: 'clockwise', -1: 'anticlockwise'}
rows = '\n'.join(f'| {g.name} | {g.n} | ({g.x:.1f}, {g.y:.1f}) | {dist[i]} | {word[sol[i][0]]} |' for i, g in enumerate(gs))
meshes = '\n'.join(f'- {gs[i].name}-{gs[j].name}: centre distance {math.hypot(gs[i].x - gs[j].x, gs[i].y - gs[j].y):.2f} px = '
                   f'{gs[i].r:.0f} + {gs[j].r:.0f} (pitch circles touch)' for i, j in E)
n1 = sum(1 for i in dist if dist[i] == 1); n3 = sum(1 for i in dist if dist[i] == 3)
work = (f'Gears touching the yellow one turn anticlockwise, the gears touching those turn clockwise, and so on: every gear '
        f'an odd number of meshes from yellow turns anticlockwise. That is {n1} next to yellow + {ANSWER - n1} further out = {ANSWER}.')
facts = f"""# brain-08 · How many turn anticlockwise? (gear cluster count)

Engineering brain test (format `tunable.brain_test`, type "count", solve by looking). No real-world claims; the cluster
is generated and solved by `puzzle.py` (gear geometry in `studio/kits/cards/brain/gears.py`).

## Answer
**{ANSWER}** gears turn anticlockwise ({', '.join(acw)}). The other {len(cw)} turn clockwise with the yellow gear.

## Working (computed, `python3 puzzle.py`)
- Rule: two external spur gears in mesh turn opposite ways, so a gear's direction depends only on whether it is an odd
  or even number of meshes away from the yellow gear (the cluster is a tree, {len(E)} meshes for {len(gs)} gears: no loops,
  so nothing jams).
- Meshes measured from the coordinates (every other gear pair clears by at least 2.5 modules between tooth tips):
{meshes}
- BFS from G1 (clockwise): {n1} gears touch it (1 mesh away, anticlockwise); {ANSWER - n1} more are 3 meshes away
  (anticlockwise); the rest are 2 meshes away (clockwise). Count of anticlockwise gears = **{ANSWER}**.
- Tooth interleave check: worst error {err:.1e} of a tooth pitch.
- Likely wrong answers: following a single chain and missing branches, or counting the yellow gear's neighbours only ({n1}).

| gear | teeth | centre (px) | meshes from yellow | turns |
|---|---|---|---|---|
{rows}
"""
open(os.path.join(HERE, 'FACTS.md'), 'w').write(facts)
json.dump({'answer': ANSWER, 'anticlockwise': acw, 'clockwise': ['G1'] + cw, 'working': work,
           'meshes': [[gs[i].name, gs[j].name] for i, j in E]},
          open(os.path.join(HERE, 'answer.json'), 'w'), indent=1)
print('answer:', ANSWER, acw, '| cw', cw, '| depth', dist, '| view', P['view'])

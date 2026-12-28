"""brain-10: WHICH WAY DOES RED TURN? Five spur gears in a forked train (a T, not a chain or ring): the yellow driver
sits on the left; one dead-end gear branches up off it, and the drive goes right, down and right again to the red gear.
The yellow gear turns clockwise. Which way does the red gear turn?  A clockwise / B anticlockwise.
Bait: "5 gears, odd count, so the last one turns the same way as the first" (true for a straight chain of 5, not here:
the red gear is only 3 meshes from yellow because one of the five is a side branch).

The answer is NOT typed in: the mesh graph is measured from the coordinates (brain/gears.py: touch = centre distance
equals the sum of pitch radii, every other pair must clear by 2.5 modules or it raises), directions come from
gears.solve() (BFS, meshing gears turn opposite ways) and are cross-checked by mesh-distance parity. Teeth are phased so
they interleave on every mesh. Writes puzzle.js, FACTS.md, answer.json.   python3 puzzle.py"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'kits', 'cards', 'brain'))
from gears import contacts, phase_chain, mesh_check, svg_gear, arrow_arc, bbox, Gear, solve

M = 13
TEETH = {'G1': 16, 'G2': 10, 'G3': 12, 'G4': 14, 'G5': 11}
# (gear, placed tangent to, heading in screen degrees: 0 right, 90 down) -> the drive runs right then drops down: an L with a branch on top
PLACE = [('G2', 'G1', -105), ('G3', 'G1', -10), ('G4', 'G3', 62), ('G5', 'G4', 105)]

gs = [Gear('G1', TEETH['G1'], 0, 0, M)]
by = {'G1': gs[0]}
for name, parent, hd in PLACE:
    p = by[parent]; g = Gear(name, TEETH[name], 0, 0, M); d = p.r + g.r; a = math.radians(hd)
    g.x, g.y = p.x + d * math.cos(a), p.y + d * math.sin(a)
    gs.append(g); by[name] = g
E = contacts(gs)                                   # raises on any near-touch a viewer could misread
N = {g.name: i for i, g in enumerate(gs)}
want = sorted(tuple(sorted((N[a], N[b]))) for a, b in [('G1', 'G2'), ('G1', 'G3'), ('G3', 'G4'), ('G4', 'G5')])
assert sorted(E) == want, E
phase_chain(gs, E, 0)
err = mesh_check(gs, E)
assert err < 2e-3, err

# ---------- solve ----------
sol, _ = solve(gs, 0, +1)                          # yellow G1 clockwise (+1)
assert len(sol) == len(gs)
adj = {i: [] for i in range(len(gs))}
for i, j in E:
    adj[i].append(j); adj[j].append(i)
dist, q = {0: 0}, [0]
while q:
    i = q.pop(0)
    for j in adj[i]:
        if j not in dist:
            dist[j] = dist[i] + 1; q.append(j)
for i in range(len(gs)):                           # parity cross-check
    assert sol[i][0] == (+1 if dist[i] % 2 == 0 else -1)
RED_I = N['G5']
cols = {+1: 'clockwise', -1: 'anticlockwise'}
RED_DIR = cols[sol[RED_I][0]]
opt = 'A' if sol[RED_I][0] == +1 else 'B'
assert opt == 'B' and dist[RED_I] == 3, (opt, dist[RED_I])
naive = cols[+1]                                   # the bait: a straight chain of 5 would end clockwise
assert naive != RED_DIR

# ---------- drawing ----------
YEL, RED, STEEL, INK, CREAM = '#f2c230', '#e0533a', '#5d6fa3', '#111318', '#f1e6d0'
parts = []
for i, g in enumerate(gs):
    if i == 0:
        g.style['plain'] = True
        mark = '<g class="pulse">' + arrow_arc(g.x, g.y, g.r * 0.6, -170, 75, w=16, head=34) + '</g>'
        parts.append(svg_gear(g, YEL, mark))
    elif i == RED_I:
        g.style['plain'] = True
        mark = (f'<g class="bob"><circle cx="{g.x:.1f}" cy="{g.y:.1f}" r="{g.r * 0.5:.1f}" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>'
                f'<text x="{g.x:.1f}" y="{g.y + g.r * 0.3:.1f}" text-anchor="middle" font-family="Alfa" font-size="{g.r * 0.85:.0f}" fill="{INK}">?</text></g>')
        parts.append(svg_gear(g, RED, mark))
    else:
        parts.append(svg_gear(g, STEEL))
x, y, w, h = bbox(gs, 20)
s = max(w, h); x -= (s - w) / 2; y -= (s - h) / 2
P = {'view': f'{x:.1f} {y:.1f} {s:.1f} {s:.1f}', 'svg': ''.join(parts)}
open(os.path.join(HERE, 'puzzle.js'), 'w').write('window.PUZZLE = ' + json.dumps(P) + ';\n')

path = ' -> '.join(['G1 (yellow)', 'G3', 'G4', 'G5 (red)'])
rows = '\n'.join(f'| {g.name} | {g.n} | ({g.x:.1f}, {g.y:.1f}) | {g.r:.1f} | {dist[i]} | {cols[sol[i][0]]} |' for i, g in enumerate(gs))
meshes = '\n'.join(f'- {gs[i].name}-{gs[j].name}: centre distance {math.hypot(gs[i].x - gs[j].x, gs[i].y - gs[j].y):.2f} px = '
                   f'{gs[i].r:.1f} + {gs[j].r:.1f} (pitch circles touch)' for i, j in E)
work = (f'Meshing gears turn opposite ways. The drive reaches red along {path}: three meshes, so the direction flips '
        f'three times: clockwise, anticlockwise, clockwise, anticlockwise. The gear on top is a dead-end branch off the '
        f'yellow gear and does not change anything downstream.')
facts = f"""# brain-10 · Which way does the red gear turn? (5 gears, forked train)

Engineering brain test (format `tunable.brain_test`, type "focus / direction", solve by looking). No real-world claims;
the train is generated and solved by `puzzle.py` (gear geometry in `studio/kits/cards/brain/gears.py`).

## Answer
**{RED_DIR.upper()}** (option {opt}).

## Working (computed, `python3 puzzle.py`)
- Rule: two external spur gears in mesh turn opposite ways.
- Meshes measured from the coordinates (every other gear pair clears by at least 2.5 modules between tooth tips):
{meshes}
- The mesh graph is a tree (5 gears, 4 meshes, no loop), so every gear can turn and its direction is set by the parity
  of its mesh distance from the yellow gear: even = clockwise, odd = anticlockwise. `gears.solve()` agrees.
- Red (G5) is reached by {path}: distance {dist[RED_I]} (odd) = **{RED_DIR}**.
- G2 (top) meshes only with yellow, a dead-end branch: it turns anticlockwise and drives nothing.
- Likely wrong answer: A, clockwise ("five gears, so the fifth turns like the first", which only holds for a straight
  chain; here one of the five is a side branch).
- The teeth interleave on all 4 meshes (worst error {err:.1e} of a tooth pitch). Gear rotation is never animated.

| gear | teeth | centre (px) | pitch r | meshes from yellow | direction |
|---|---|---|---|---|---|
{rows}
"""
open(os.path.join(HERE, 'FACTS.md'), 'w').write(facts)
json.dump({'answer': RED_DIR, 'option': opt, 'working': work, 'path': path, 'mesh_distance': dist[RED_I],
           'meshes': [[gs[i].name, gs[j].name] for i, j in E], 'directions': {g.name: cols[sol[i][0]] for i, g in enumerate(gs)}},
          open(os.path.join(HERE, 'answer.json'), 'w'), indent=1)
print('answer:', opt, RED_DIR, '| path', path, '| tooth err', f'{err:.1e}', '| view', P['view'])

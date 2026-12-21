"""brain-07: WILL IT TURN? Eight spur gears: the yellow gear drives a short tail into a closed ring of FIVE gears that
all mesh in a loop, and the red gear hangs off the far side of the ring. Someone pushes the yellow gear clockwise.
Will the red gear turn?  A YES / B NO (it jams).

The answer is NOT typed in: the mesh graph is measured from the coordinates (brain/gears.py: touch = centre distance
equals the sum of pitch radii, every other pair must clear by 2.5 modules), then a BFS 2-colours it (meshing gears
turn opposite ways). If an edge joins two gears of the same colour the train has an odd loop and cannot move; the
loop is recovered from the BFS tree and written out. gears.solve() is also called and must raise its 'odd loop'
error (handled here as the answer, not a crash). The ring is closed by solving the 5th gear's centre as the
intersection of two circles, and one heading is fine-tuned so the teeth interleave on all 8 meshes (so the drawing
is a train that could be assembled: it jams because of the directions, not because teeth collide).
Writes puzzle.js, FACTS.md, answer.json.   python3 puzzle.py"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'kits', 'cards', 'brain'))
from gears import chain, contacts, phase_chain, mesh_check, svg_gear, arrow_arc, bbox, Gear, solve

M = 12
TEETH = {'G1': 15, 'G2': 10, 'G3': 13, 'G4': 12, 'G5': 11, 'G6': 14, 'G7': 12, 'G8': 13}
H = {'G2': 35, 'G3': 80, 'G4': 5, 'G5': 80, 'G8': 25}   # headings (deg, screen) from the previous gear
G6_TURN = 70.0                                          # G6 heading = G5 heading + G6_TURN (fine-tuned below)


def build(g6_turn):
    spec = [('G1', TEETH['G1'], 0), ('G2', TEETH['G2'], H['G2']), ('G3', TEETH['G3'], H['G3']),
            ('G4', TEETH['G4'], H['G4']), ('G5', TEETH['G5'], H['G5']), ('G6', TEETH['G6'], H['G5'] + g6_turn)]
    gs = chain(spec, M, 0, 0)
    g3, g6 = gs[2], gs[5]; r7 = M * TEETH['G7'] / 2
    # G7 closes the ring: tangent to G6 AND to G3 -> intersection of two circles (outer solution)
    a, b = g3.r + r7, g6.r + r7; dx, dy = g3.x - g6.x, g3.y - g6.y; d = math.hypot(dx, dy)
    assert abs(a - b) < d < a + b, 'ring cannot close'
    l = (b * b - a * a + d * d) / (2 * d); h = math.sqrt(b * b - l * l)
    mx, my = g6.x + dx * l / d, g6.y + dy * l / d
    x7, y7 = mx + dy * h / d, my - dx * h / d
    g7 = Gear('G7', TEETH['G7'], x7, y7, M)
    g5 = gs[4]; g8 = Gear('G8', TEETH['G8'], 0, 0, M); r = g5.r + g8.r; t = math.radians(H['G8'])
    g8.x, g8.y = g5.x + r * math.cos(t), g5.y + r * math.sin(t)
    gs = gs + [g7, g8]
    E = contacts(gs)
    phase_chain(gs, E, 0)
    return gs, E, mesh_check(gs, E)


# fine-tune G6's heading (within +-4 deg) so the teeth interleave on every mesh, including the one that closes the ring
lo, hi, best = G6_TURN - 4, G6_TURN + 4, None
for it in range(4):
    step = (hi - lo) / 400
    for k in range(401):
        v = lo + k * step
        try:
            e = build(v)[2]
        except (ValueError, AssertionError):
            continue
        if best is None or e < best[0]:
            best = (e, v)
    lo, hi = best[1] - 2 * step, best[1] + 2 * step
G6_TURN = best[1]
gs, E, err = build(G6_TURN)
assert err < 2e-3, err
N = {g.name: i for i, g in enumerate(gs)}
want = sorted(tuple(sorted((N[a], N[b]))) for a, b in
              [('G1', 'G2'), ('G2', 'G3'), ('G3', 'G4'), ('G4', 'G5'), ('G5', 'G6'), ('G6', 'G7'), ('G7', 'G3'), ('G5', 'G8')])
assert sorted(E) == want, E

# ---------- solve: BFS 2-colouring; a same-colour edge = odd loop = locked train ----------
adj = {i: [] for i in range(len(gs))}
for i, j in E:
    adj[i].append(j); adj[j].append(i)
col, par, depth, q, clash = {0: +1}, {0: None}, {0: 0}, [0], None
while q:
    i = q.pop(0)
    for j in adj[i]:
        if j not in col:
            col[j] = -col[i]; par[j] = i; depth[j] = depth[i] + 1; q.append(j)
        elif col[j] == col[i] and clash is None:
            clash = (i, j)
assert len(col) == len(gs)
LOCKED = clash is not None
try:
    solve(gs, 0, +1); kit_says = 'solves'
except ValueError as ex:
    kit_says = str(ex)
assert LOCKED == (kit_says != 'solves'), (LOCKED, kit_says)
cycle = []
if LOCKED:                                   # recover the odd loop: both tree paths up to their common ancestor
    i, j = clash; pi, pj = [i], [j]
    while pi[-1] != pj[-1]:
        if depth[pi[-1]] >= depth[pj[-1]]: pi.append(par[pi[-1]])
        else: pj.append(par[pj[-1]])
    cycle = pi + pj[-2::-1]
    assert len(cycle) % 2 == 1
    for a, b in zip(cycle, cycle[1:] + cycle[:1]):
        assert tuple(sorted((a, b))) in E
RED_I = N['G8']
ANSWER = 'NO' if LOCKED else 'YES'
assert ANSWER == 'NO' and len(cycle) == 5, (ANSWER, cycle)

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
x, y, w, h = bbox(gs, 16)
s = max(w, h); x -= (s - w) / 2; y -= (s - h) / 2
P = {'view': f'{x:.1f} {y:.1f} {s:.1f} {s:.1f}', 'svg': ''.join(parts)}
open(os.path.join(HERE, 'puzzle.js'), 'w').write('window.PUZZLE = ' + json.dumps(P) + ';\n')

opt = 'B' if LOCKED else 'A'
ring = ' -> '.join(gs[k].name for k in cycle + cycle[:1])
cols = {+1: 'clockwise', -1: 'anticlockwise'}
rows = '\n'.join(f'| {g.name} | {g.n} | ({g.x:.1f}, {g.y:.1f}) | {g.r:.0f} | {cols[col[i]]} |' for i, g in enumerate(gs))
meshes = '\n'.join(f'- {gs[i].name}-{gs[j].name}: centre distance {math.hypot(gs[i].x - gs[j].x, gs[i].y - gs[j].y):.2f} px = '
                   f'{gs[i].r:.0f} + {gs[j].r:.0f} (pitch circles touch)' for i, j in E)
work = (f'The middle {len(cycle)} gears mesh in a closed ring ({ring}). Going round the ring '
        f'each mesh flips the direction, and {len(cycle)} flips (odd) would make the first gear turn both ways at once, '
        f'so the whole train jams: nothing turns, the yellow gear included.')
facts = f"""# brain-07 · WILL IT TURN? (odd ring of gears)

Engineering brain test (format `tunable.brain_test`, type "focus / direction", solve by looking). No real-world claims;
the train is generated and solved by `puzzle.py` (gear geometry in `studio/kits/cards/brain/gears.py`).

## Answer
**{ANSWER}, it jams** (option {opt}).

## Working (computed, `python3 puzzle.py`)
- Rule: two external spur gears in mesh turn opposite ways. In a closed loop of meshing gears the directions must
  alternate all the way round, which only works if the loop has an even number of gears. An odd loop cannot turn.
- Meshes measured from the coordinates (every other gear pair clears by at least 2.5 modules between tooth tips):
{meshes}
- BFS from the yellow gear (G1 = clockwise) colours every gear opposite to the gear it was reached from. The mesh
  {gs[clash[0]].name}-{gs[clash[1]].name} joins two gears that must both turn {cols[col[clash[0]]]}, which is impossible.
- The loop behind it (recovered from the BFS tree): {ring}, {len(cycle)} gears, odd. `gears.solve()` agrees: "{kit_says}".
- So no gear can turn, the yellow one included: pushing it just locks the train. The red gear (G8) does not turn.
- The teeth interleave on all 8 meshes (worst error {err:.1e} of a tooth pitch after fine-tuning G6's heading to
  {G6_TURN:.3f} deg past G5's), so this is not a drawing of colliding teeth: the train could be assembled, it just cannot move.
- Likely wrong answer: A, yes (tracing one path from yellow to red and getting a direction, without noticing the ring).

| gear | teeth | centre (px) | pitch r | colour from BFS (before the clash) |
|---|---|---|---|---|
{rows}
"""
open(os.path.join(HERE, 'FACTS.md'), 'w').write(facts)
json.dump({'answer': ANSWER, 'option': opt, 'working': work, 'locked': LOCKED, 'odd_loop': [gs[k].name for k in cycle],
           'clash_mesh': [gs[clash[0]].name, gs[clash[1]].name], 'kit_solve': kit_says,
           'meshes': [[gs[i].name, gs[j].name] for i, j in E]},
          open(os.path.join(HERE, 'answer.json'), 'w'), indent=1)
print('answer:', ANSWER, opt, '| loop', ring, '| tooth err', f'{err:.1e}', '| G6 turn', round(G6_TURN, 3), '| view', P['view'])

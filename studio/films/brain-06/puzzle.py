"""brain-06: gears + a crossed belt (direction). Two gear trains of 4 spur gears each. The last gear of the top train and
the first gear of the bottom train each carry a pulley on the same shaft, joined by a CROSSED belt. The yellow gear turns
clockwise; which way does the red gear turn?

The answer is NOT typed in: the gear mesh graph is measured from the coordinates (brain/gears.py: touch = centre
distance equals the sum of pitch radii, every other pair must clear by 2.5 modules), the belt is an explicit edge
(crossed = reverses, open = same way), and directions are found by BFS over meshes + belt. The belt's two straight
runs are computed as the internal tangents of the pulleys and checked to cross between them and to stay clear of
every other gear. Writes puzzle.js, FACTS.md, answer.json.   python3 puzzle.py"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'kits', 'cards', 'brain'))
from gears import chain, contacts, phase_chain, mesh_check, svg_gear, arrow_arc, bbox, Gear

M = 12
# top train runs left -> right, bottom train runs right -> left (a U-turn joined by the belt)
TOP = [('G1', 15, 0), ('G2', 10, 20), ('G3', 13, -25), ('G4', 12, 15)]
BOT = [('G5', 12, 0), ('G6', 11, 160), ('G7', 14, 205), ('G8', 13, 165)]
top = chain(TOP, M, 0, 0)
g4 = top[-1]
BELT_DROP = 340                                   # G5 straight under G4
bot = chain(BOT, M, g4.x, g4.y + BELT_DROP)
gs = top + bot
CROSSED = True
BELT = (3, 4)                                     # G4 <-> G5 (indices)
PUL = {3: 0.55, 4: 0.55}                          # pulley radius as a fraction of pitch radius (on the gear's shaft)

E = contacts(gs)                                  # raises on any ambiguous near-touch
assert sorted(E) == [(0, 1), (1, 2), (2, 3), (4, 5), (5, 6), (6, 7)], E
assert BELT not in E and tuple(reversed(BELT)) not in E

# ---------- solve: meshes reverse, crossed belt reverses, open belt keeps the direction ----------
adj = {i: [] for i in range(len(gs))}
for i, j in E:
    adj[i].append((j, -1, 'mesh')); adj[j].append((i, -1, 'mesh'))
a, b = BELT; bs = -1 if CROSSED else +1
adj[a].append((b, bs, 'crossed belt')); adj[b].append((a, bs, 'crossed belt'))
sol, via, q = {0: +1}, {0: None}, [0]
while q:
    i = q.pop(0)
    for j, s, kind in adj[i]:
        d = sol[i] * s
        if j in sol:
            assert sol[j] == d, 'locked train'
            continue
        sol[j] = d; via[j] = (i, kind); q.append(j)
assert len(sol) == len(gs)
RED_I = len(gs) - 1
ANSWER = sol[RED_I]
flips = 0; k = RED_I; hops = []
while via[k]:
    i, kind = via[k]; flips += 1; hops.append((gs[i].name, gs[k].name, kind)); k = i
hops.reverse()
assert flips % 2 == 1 and ANSWER == -1, (flips, ANSWER)   # 6 meshes + crossed belt = 7 flips -> anticlockwise

# ---------- phase teeth per train ----------
phase_chain(top, [(i, j) for i, j in E if j < 4], 0)
phase_chain(bot, [(i - 4, j - 4) for i, j in E if i >= 4], 0)
err = mesh_check(gs, E)
assert err < 1e-9, err

# ---------- crossed belt geometry: internal tangents ----------
c1, c2 = gs[a], gs[b]; r1, r2 = c1.r * PUL[a], c2.r * PUL[b]
d = math.hypot(c2.x - c1.x, c2.y - c1.y); th = math.atan2(c2.y - c1.y, c2.x - c1.x)
al = math.acos((r1 + r2) / d)
runs = []
for sgn in (+1, -1):
    p = (c1.x + r1 * math.cos(th + sgn * al), c1.y + r1 * math.sin(th + sgn * al))
    q2 = (c2.x + r2 * math.cos(th + math.pi + sgn * al), c2.y + r2 * math.sin(th + math.pi + sgn * al))
    runs.append((p, q2))
def dist_pt_line(c, p, q):
    (x0, y0), (x1, y1), (x2, y2) = c, p, q
    return abs((x2 - x1) * (y1 - y0) - (x1 - x0) * (y2 - y1)) / math.hypot(x2 - x1, y2 - y1)
for p, q2 in runs:                                # tangent to both pulleys
    assert abs(dist_pt_line((c1.x, c1.y), p, q2) - r1) < 1e-6 and abs(dist_pt_line((c2.x, c2.y), p, q2) - r2) < 1e-6
# the two runs cross each other between the pulleys (it is a crossed belt, visibly)
(p1, q1), (p2, q2_) = runs
def inter(p1, p2, p3, p4):
    d_ = (p1[0] - p2[0]) * (p3[1] - p4[1]) - (p1[1] - p2[1]) * (p3[0] - p4[0])
    t = ((p1[0] - p3[0]) * (p3[1] - p4[1]) - (p1[1] - p3[1]) * (p3[0] - p4[0])) / d_
    return (p1[0] + t * (p2[0] - p1[0]), p1[1] + t * (p2[1] - p1[1])), t
X, tx = inter(p1, q1, p2, q2_)
assert 0.2 < tx < 0.8, tx
# belt runs stay clear of every gear except the two it drives (sampled; tip circle + 1 module)
for k, g in enumerate(gs):
    if k in BELT: continue
    for p, q2 in runs:
        for s in range(101):
            x = p[0] + (q2[0] - p[0]) * s / 100; y = p[1] + (q2[1] - p[1]) * s / 100
            assert math.hypot(x - g.x, y - g.y) > g.tip + M, ('belt hits', g.name)

# ---------- drawing ----------
YEL, RED, STEEL, INK, CREAM, BELTC = '#f2c230', '#e0533a', '#5d6fa3', '#111318', '#f1e6d0', '#3a2a1f'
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
        if i in BELT: g.style['plain'] = True
        parts.append(svg_gear(g, STEEL))
# pulleys (same shaft as their gear) wrapped by the belt, then the two crossing runs on top
for k in BELT:
    g = gs[k]; r = g.r * PUL[k]
    parts.append(f'<circle cx="{g.x:.1f}" cy="{g.y:.1f}" r="{r + 7:.1f}" fill="{BELTC}" stroke="{INK}" stroke-width="4"/>'
                 f'<circle cx="{g.x:.1f}" cy="{g.y:.1f}" r="{r - 7:.1f}" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>'
                 f'<circle cx="{g.x:.1f}" cy="{g.y:.1f}" r="{max(10, r * 0.28):.1f}" fill="{INK}"/>')
for p, q2 in runs:
    parts.append(f'<path d="M{p[0]:.1f} {p[1]:.1f} L{q2[0]:.1f} {q2[1]:.1f}" stroke="{INK}" stroke-width="20" stroke-linecap="round"/>'
                 f'<path d="M{p[0]:.1f} {p[1]:.1f} L{q2[0]:.1f} {q2[1]:.1f}" stroke="{BELTC}" stroke-width="12" stroke-linecap="round"/>')
x, y, w, h = bbox(gs, 16)
s = max(w, h); x -= (s - w) / 2; y -= (s - h) / 2
P = {'view': f'{x:.1f} {y:.1f} {s:.1f} {s:.1f}', 'svg': ''.join(parts)}
open(os.path.join(HERE, 'puzzle.js'), 'w').write('window.PUZZLE = ' + json.dumps(P) + ';\n')

word = {1: 'CLOCKWISE', -1: 'ANTICLOCKWISE'}
opt = 'A' if ANSWER == 1 else 'B'
rows = '\n'.join(f'| {g.name} | {g.n} | ({g.x:.1f}, {g.y:.1f}) | {g.r:.0f} | {word[sol[i]].lower()} |' for i, g in enumerate(gs))
meshes = '\n'.join(f'- {gs[i].name}-{gs[j].name}: centre distance {math.hypot(gs[i].x - gs[j].x, gs[i].y - gs[j].y):.2f} px = '
                   f'{gs[i].r:.0f} + {gs[j].r:.0f} (pitch circles touch)' for i, j in E)
path = ' -> '.join([hops[0][0]] + [f'{h[1]} ({h[2]})' for h in hops])
work = (f'6 gear meshes flip the direction 6 times (even: no change) and the crossed belt flips it once more, '
        f'so 7 flips: the red gear turns {word[ANSWER].lower()}.')
facts = f"""# brain-06 · Which way does the red gear turn? (gears + crossed belt)

Engineering brain test (format `tunable.brain_test`, type "focus / direction", solve by looking). No real-world claims;
the train is generated and solved by `puzzle.py` (gear geometry in `studio/kits/cards/brain/gears.py`).

## Answer
**{word[ANSWER]}** (option {opt}).

## Working (computed, `python3 puzzle.py`)
- Rules: two external spur gears in mesh turn opposite ways. A belt on two pulleys turns them the same way when it is
  open and opposite ways when it is crossed (the runs make an X between the pulleys). A pulley turns with the gear on
  its shaft.
- Meshes measured from the coordinates (every other gear pair clears by at least 2.5 modules between tooth tips):
{meshes}
- Belt: {gs[a].name} pulley (r {r1:.0f}) to {gs[b].name} pulley (r {r2:.0f}), centres {d:.0f} px apart, crossed. Its two
  runs are the internal tangents of the pulleys (checked tangent to 1e-6 px) and cross each other at
  ({X[0]:.0f}, {X[1]:.0f}), {tx:.0%} of the way down; both runs clear every other gear by more than 1 module.
- Path from the yellow gear: {path}. That is {flips} direction changes (6 meshes + 1 crossed belt), odd, so
  {gs[RED_I].name} turns opposite to G1. G1 clockwise -> {gs[RED_I].name} {word[ANSWER].lower()}.
- Tooth interleave check: worst error {err:.1e} of a tooth pitch.
- Likely wrong answer: A, clockwise (counting the 6 meshes and treating the belt as if it were open).

| gear | teeth | centre (px) | pitch r | turns |
|---|---|---|---|---|
{rows}
"""
open(os.path.join(HERE, 'FACTS.md'), 'w').write(facts)
json.dump({'answer': word[ANSWER], 'option': opt, 'working': work, 'flips': flips,
           'meshes': [[gs[i].name, gs[j].name] for i, j in E], 'belt': [gs[a].name, gs[b].name, 'crossed']},
          open(os.path.join(HERE, 'answer.json'), 'w'), indent=1)
print('answer:', word[ANSWER], opt, '| flips', flips, '| belt X at', [round(v) for v in X], tx, '| view', P['view'])

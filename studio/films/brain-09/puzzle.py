"""brain-09: follow the water (track, 4 crossings, solvable in under 5 s). Water runs in at the top-RIGHT tap. Three pipes run down to exits A, B, C;
the two other pipes start at capped (dry) ends. Pipes that cross do not join (no T-joints anywhere: every crossing is
a straight run passing over another). Which exit does the water come out of?

The answer is NOT typed in: the pipes are dumped into one bag of straight segments (no pipe identity), the bag is
checked (joints only at shared end points, every crossing a clean perpendicular pass away from bends, parallel runs
clearly apart), and the water is traced from the tap through shared end points only. Writes puzzle.js, FACTS.md,
answer.json.   python3 puzzle.py"""
import json, os, math
HERE = os.path.dirname(os.path.abspath(__file__))

INK, CREAM, YEL, RED = '#111318', '#f1e6d0', '#f2c230', '#e0533a'
STEEL, WATER, FOAM = '#9aa3bd', '#2f8fe0', '#c9f0ff'

TOP, BOT = 30, 800                      # inlet y, exit y
INLETS = {'tap': (750, TOP), 'cap1': (150, TOP), 'cap2': (450, TOP)}
EXITS = {'A': (150, BOT), 'B': (450, BOT), 'C': (750, BOT)}
# Orthogonal routes (drawn pipes). Order here is only the drawing order; the solver below never uses it.
ROUTES = [
    [(150, TOP), (150, 340), (450, 340), (450, BOT)],
    [(450, TOP), (450, 250), (820, 250), (820, 720), (750, 720), (750, BOT)],
    [(750, TOP), (750, 170), (300, 170), (300, 460), (600, 460), (600, 640), (150, 640), (150, BOT)],
]
FIRST_RUN = 1                           # water is animated only on the first straight run (before any bend/crossing)

# ---------- bag of segments, no pipe identity ----------
SEGS = [(r[i], r[i + 1]) for r in ROUTES for i in range(len(r) - 1)]
for a, b in SEGS:
    assert a[0] == b[0] or a[1] == b[1], ('not orthogonal', a, b)
horiz = lambda s: s[0][1] == s[1][1]
deg = {}
for a, b in SEGS:
    deg[a] = deg.get(a, 0) + 1; deg[b] = deg.get(b, 0) + 1
ENDS = set(INLETS.values()) | set(EXITS.values())
for p, k in deg.items():                # elbows join exactly 2 runs, ends exactly 1: no T-joints, no loose ends
    assert k == (1 if p in ENDS else 2), ('bad joint', p, k)
    if k == 2:
        a, b = [s for s in SEGS if p in s]
        assert horiz(a) != horiz(b), ('straight joint (hidden join)', p)
ELBOWS = [p for p, k in deg.items() if k == 2]

crossings = []
for i in range(len(SEGS)):
    for j in range(i + 1, len(SEGS)):
        s, u = SEGS[i], SEGS[j]
        if horiz(s) == horiz(u):        # parallel: if the ranges overlap they must be >= 60 px apart (no hidden joins)
            k = 1 if horiz(s) else 0; o = 1 - k
            lo = max(min(s[0][o], s[1][o]), min(u[0][o], u[1][o])); hi = min(max(s[0][o], s[1][o]), max(u[0][o], u[1][o]))
            if hi > lo - 40:
                assert abs(s[0][k] - u[0][k]) >= 60 or (set(s) & set(u)), ('parallel runs too close', s, u)
            continue
        H, V = (s, u) if horiz(s) else (u, s)
        x, y = V[0][0], H[0][1]
        inH = min(H[0][0], H[1][0]) <= x <= max(H[0][0], H[1][0]); inV = min(V[0][1], V[1][1]) <= y <= max(V[0][1], V[1][1])
        if not (inH and inV):
            continue
        if (x, y) in (set(s) & set(u)):  # their shared elbow
            continue
        # a real crossing: strictly inside both runs, and well clear of every elbow, end and other crossing
        assert min(H[0][0], H[1][0]) < x < max(H[0][0], H[1][0]) and min(V[0][1], V[1][1]) < y < max(V[0][1], V[1][1]), ('touch', x, y)
        for p in deg:
            assert abs(p[0] - x) + abs(p[1] - y) >= 55, ('crossing too near a bend/end', (x, y), p)
        crossings.append((x, y))
for i, c in enumerate(crossings):
    for d in crossings[i + 1:]:
        assert abs(c[0] - d[0]) + abs(c[1] - d[1]) >= 60, ('crossings too close', c, d)

# ---------- trace the water from the tap through shared end points only ----------
def trace(start):
    path, cur, used = [start], start, set()
    while True:
        nxt = [(k, s) for k, s in enumerate(SEGS) if k not in used and cur in s]
        if not nxt:
            return path
        assert len(nxt) == 1
        k, s = nxt[0]; used.add(k); cur = s[1] if s[0] == cur else s[0]; path.append(cur)

wet = trace(INLETS['tap'])
ANSWER = [k for k, p in EXITS.items() if p == wet[-1]]
assert len(ANSWER) == 1, wet
ANSWER = ANSWER[0]
dry = {k: trace(INLETS[k])[-1] for k in ('cap1', 'cap2')}
assert len({wet[-1], *dry.values()}) == 3      # three pipes, three different exits: exactly one exit is wet
assert ANSWER != 'C', 'answer must not be the exit straight under the tap'
assert ANSWER == 'A', ANSWER

def on_path(c, path):
    for a, b in zip(path, path[1:]):
        if (a[0] == b[0] == c[0] and min(a[1], b[1]) < c[1] < max(a[1], b[1])) or \
           (a[1] == b[1] == c[1] and min(a[0], b[0]) < c[0] < max(a[0], b[0])):
            return True
    return False
wet_cross = [c for c in crossings if on_path(c, wet)]
length = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(wet, wet[1:]))
assert 3 <= len(crossings) <= 4 and len(wet_cross) >= 3, (len(crossings), len(wet_cross))  # brief: 3-4 crossings
# the animated water run (tap -> first bend) must not touch any crossing
a, b = wet[0], wet[FIRST_RUN]
assert not any(a[0] == c[0] and a[1] < c[1] < b[1] for c in crossings)
assert not any(a[0] == c[0] and a[1] < c[1] < b[1] for c in ELBOWS if c not in (a, b))

# ---------- drawing (900 x 900 view) ----------
svg = []
def pipe(route):
    d = 'M' + ' L'.join(f'{x} {y}' for x, y in route)
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="34" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{STEEL}" stroke-width="20" stroke-linejoin="round"/>')
for r in ROUTES:
    svg.append(pipe(r))
# exits: outlet nozzles + lettered badges
for k, (x, y) in EXITS.items():
    svg.append(f'<rect x="{x - 30}" y="{y - 6}" width="60" height="26" rx="5" fill="{STEEL}" stroke="{INK}" stroke-width="6"/>'
               f'<circle cx="{x}" cy="{y + 74}" r="46" fill="{YEL}" stroke="{INK}" stroke-width="7"/>'
               f'<text x="{x}" y="{y + 98}" text-anchor="middle" font-family="Alfa" font-size="64" fill="{INK}">{k}</text>')
# dry inlets: bolted end caps
for k in ('cap1', 'cap2'):
    x, y = INLETS[k]
    svg.append(f'<rect x="{x - 32}" y="{y - 30}" width="64" height="34" rx="6" fill="#5b6280" stroke="{INK}" stroke-width="6"/>'
               f'<circle cx="{x - 16}" cy="{y - 13}" r="5" fill="{INK}"/><circle cx="{x + 16}" cy="{y - 13}" r="5" fill="{INK}"/>')
# wet inlet: tap above, water stream falling in, water running down the first straight run only (dashes move)
x, y = INLETS['tap']; y1 = wet[FIRST_RUN][1]
svg.append(f'<path d="M{x} {y - 22} L{x} {y1 - 14}" stroke="{WATER}" stroke-width="22"/>'
           f'<path d="M{x} {y - 22} L{x} {y1 - 14}" stroke="{FOAM}" stroke-width="8" stroke-dasharray="18 22" data-flow="110"/>')
svg.append(f'<g class="pulse"><path d="M{x - 70} {y - 72} H{x + 18} V{y - 40} H{x - 70}Z" fill="{RED}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
           f'<path d="M{x - 8} {y - 40} H{x + 22} V{y - 22} H{x - 8}Z" fill="{RED}" stroke="{INK}" stroke-width="6"/>'
           f'<rect x="{x - 48}" y="{y - 94}" width="16" height="24" fill="{INK}"/><rect x="{x - 70}" y="{y - 100}" width="60" height="12" rx="6" fill="{INK}"/></g>')
P = {'view': '0 -80 900 1000', 'svg': ''.join(svg)}
open(os.path.join(HERE, 'puzzle.js'), 'w').write('window.PUZZLE = ' + json.dumps(P) + ';\n')

# ---------- FACTS.md / answer.json ----------
dirn = lambda a, b: ('down' if b[1] > a[1] else 'up') if a[0] == b[0] else ('right' if b[0] > a[0] else 'left')
steps = [f'{dirn(a, b)} to ({b[0]}, {b[1]})' for a, b in zip(wet, wet[1:])]
work = (f'From the tap the water goes ' + ', '.join(steps) + f' = exit {ANSWER}. '
        f'It passes straight over/under {len(wet_cross)} crossings and never turns at one.')
facts = f"""# brain-09 · Follow the water. Which exit: A, B or C?

Engineering brain test (format `tunable.brain_test`, type "track", solve by looking). No real-world claims; the pipe
layout is drawn, checked and solved by `puzzle.py`. On screen: water runs in at the red tap (top right); "Crossing pipes don't
join." The two other pipes start at bolted caps (dry).

## Answer
**Exit {ANSWER}.**

## Working (traced in code, `python3 puzzle.py`)
- All runs go into one bag of straight segments with no pipe identity. Joints exist only where two runs share an end
  point at a right-angle elbow (checked: {len(ELBOWS)} elbows, each joins exactly 2 runs; no T-joints, no straight hidden joins).
- {len(crossings)} crossings, each a perpendicular pass strictly inside both runs, at least 55 px from any elbow or end
  and 60 px from each other; parallel runs that overlap are at least 60 px apart.
- Trace from the tap through shared end points only: {' -> '.join(f'({x}, {y})' for x, y in wet)}.
- Steps: {'; '.join(steps)}. Path length {length} px, {len(wet_cross)} crossings passed straight through.
- The capped pipes end at exits {', '.join(k for k, p in EXITS.items() if p in dry.values())}, so only exit {ANSWER} is wet.
- Water animation runs only on the first straight run from the tap ({wet[0]} -> {wet[FIRST_RUN]}), above every crossing.
- Likely wrong answer: C (straight under the tap; the wet pipe heads left first and C is fed by the middle capped pipe).
"""
open(os.path.join(HERE, 'FACTS.md'), 'w').write(facts)
json.dump({'answer': ANSWER, 'working': work, 'path': wet, 'crossings': len(crossings), 'wet_crossings': len(wet_cross)},
          open(os.path.join(HERE, 'answer.json'), 'w'), indent=1)
print('answer:', ANSWER, '| crossings', len(crossings), 'on wet path', len(wet_cross), '| dry ->', dry)

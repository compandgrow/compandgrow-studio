#!/usr/bin/env python3
"""PLUMBLINE (film #8) — the whole film as data -> scenes/film.json, scenes/film-cut.json, audio/cues.json, audio/timeline.json.
Board kit v3 + v4 additions (rigs, fill/glow/spin ink, screen-space HUD). Layout, top to bottom on a 3600 x 6400 wall:
  A  y  500-2900  the real car on its rail, its chips, the belly cutaway (gyros)        (left / centre)
  B  y 3000-4350  the 1:8 model on its wire rope -> PLUMBLINE's cable over a gorge, spec  (left -> centre)
  C  y 4450-6300  trials 01-02, then trial 03's 1.2 km cable running on into the right third
  right third (x > 2700): the far end of the span, the platform and the stamp sheet: unseen until trial 03 / the pull-back.
Generated from the TTS durations in audio/vo/dur.json; re-run after any TTS change.
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__)); FILM = os.path.dirname(HERE)
VO = json.load(open(os.path.join(FILM, 'audio', 'vo', 'dur.json')))
SUBTXT = json.load(open(os.path.join(FILM, 'audio', 'subs.json')))
CUTSUB = json.load(open(os.path.join(FILM, 'audio', 'cut-subs.json')))

BW, BH = 3600, 7700
RIGHT_ZONE = [2700, 0, BW, BH]          # never in shot before trial 03
BPM = 100; BEAT = 60 / BPM; SIX = BEAT / 4
snap = lambda t: round(round(t / SIX) * SIX, 4)
OR = 'orange'

E, EV, HUD, RIGS = [], [], [], {}
def el(**k): E.append(k); return k
def ev(t, type, **k): EV.append(dict(t=round(t, 4), type=type, **k)); return t
def hud(**k): HUD.append(k); return k
def rig(name, pivot, moves=(), wobs=()): RIGS[name] = dict(pivot=list(pivot), moves=list(moves), wobs=list(wobs)); return RIGS[name]
def mv(t, d, dx=0, dy=0, dr=0, a=2, b=2): return dict(t=round(t, 4), d=round(d, 4), dx=dx, dy=dy, dr=dr, a=a, b=b)

class Cam:
    def __init__(s, x, y, z, roll=0):
        s.base = dict(x=x, y=y, z=z, roll=roll); s.cur = dict(x=x, y=y, lz=math.log(z), roll=roll); s.moves = []; s.shakes = []
    def to(s, t, d, x=None, y=None, z=None, roll=None, a=2, b=2):
        m = dict(t=round(t, 4), d=round(d, 4), a=a, b=b)
        if x is not None: m['dx'] = round(x - s.cur['x'], 2); s.cur['x'] = x
        if y is not None: m['dy'] = round(y - s.cur['y'], 2); s.cur['y'] = y
        if z is not None: m['dl'] = math.log(z) - s.cur['lz']; s.cur['lz'] = math.log(z)
        if roll is not None: m['dr'] = roll - s.cur['roll']; s.cur['roll'] = roll
        s.moves.append(m); return t + d
    def shake(s, t, amp=6, f=9, k=7, dir=(0, 1), roll=0):
        s.shakes.append(dict(t=t, amp=amp, f=f, k=k, dir=list(dir), roll=roll))
    def json(s):
        return dict(x=s.base['x'], y=s.base['y'], z=s.base['z'], roll=s.base['roll'], moves=s.moves, shakes=s.shakes)

R = lambda p: [[round(a, 1), round(b, 1)] for a, b in p]
def circ(cx, cy, r, n=40, a0=0.0, a1=2 * math.pi, ry=None):
    ry = r if ry is None else ry
    return R([[cx + r * math.cos(a0 + (a1 - a0) * i / n), cy + ry * math.sin(a0 + (a1 - a0) * i / n)] for i in range(n + 1)])
def box(x0, y0, x1, y1): return R([[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]])
def rbox(x0, y0, x1, y1, r, n=6):
    P = []
    for cx, cy, a in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for i in range(n + 1): q = math.radians(a + 90 * i / n); P.append([cx + r * math.cos(q), cy + r * math.sin(q)])
    P.append(P[0]); return R(P)
def rot(P, c, deg):
    a = math.radians(deg); ca, sa = math.cos(a), math.sin(a)
    return R([[c[0] + (x - c[0]) * ca - (y - c[1]) * sa, c[1] + (x - c[0]) * sa + (y - c[1]) * ca] for x, y in P])
def line(id, pts, t, d=.4, lw=10, color='graphite', **k): return el(type='ink', kind='line', id=id, points=R(pts), lw=lw, color=color, t=None if t is None else round(t, 3), d=d, **k)
def write(id, text, xy, t, size=90, color='graphite', d=.4, **k): return el(type='ink', kind='write', id=id, text=text, xy=list(xy), size=size, color=color, t=None if t is None else round(t, 3), d=d, **k)
def tag(id, text, xy, t, size=70, rot_=0, mc='graphite', **k):
    e = el(type='tag', id=id, text=text, xy=list(xy), size=size, rot=rot_, magnetColor=mc, arrive=dict(t=round(t, 3), kind='swing', d=.8, amp=9), **k)
    ev(t, 'tag', v=.7); return e
def figures(id, x0, x1, ybase, h, n, t0, dt=.03, rows=1, rig_=None, color='graphite', lw=None, alpha=.85):
    """generic stick-figure silhouettes (no faces, no likeness): head ring + body/legs/arms, as one hatch element"""
    st, lw = [], lw or max(3, h * .075); k = 0
    for r_ in range(rows):
        yb = ybase - r_ * h * .22; sc = 1 - r_ * .12; hh = h * sc
        for i in range(n // rows):
            x = x0 + (x1 - x0) * (i + .5 * (r_ % 2)) / max(1, n // rows - (0 if r_ % 2 else 1) or 1); tt = round(t0 + k * dt, 3); k += 1
            hr = hh * .12; hy = yb - hh + hr
            st.append(dict(points=circ(x, hy, hr, 12), t=tt, d=.08, lw=lw, color=color))
            st.append(dict(points=R([[x, hy + hr], [x, yb - hh * .42], [x - hh * .16, yb], [x, yb - hh * .42], [x + hh * .16, yb]]), t=round(tt + .04, 3), d=.08, lw=lw, color=color))
            st.append(dict(points=R([[x - hh * .2, yb - hh * .52], [x, yb - hh * .7], [x + hh * .2, yb - hh * .52]]), t=round(tt + .06, 3), d=.06, lw=lw, color=color))
    e = el(type='ink', kind='hatch', id=id, strokes=st, lw=lw, color=color, alpha=alpha)
    if rig_: e['rig'] = rig_
    return e

# ================================================================= narration timeline
ORDER = [('a1', .25),
         ('b1', .35), ('b2', .15),
         ('c1', .55), ('c2', .15), ('c3', .35), ('c4', .45), ('c5', .15), ('c6', .45), ('c7', .35), ('c8', .35), ('c9', .45),
         ('d1', .6), ('d2', .3), ('d3', .25),
         ('e1', .6), ('e2', .25), ('e3', .5), ('e4', .25), ('e5', .5), ('e6', .25),
         ('f1', 1.1), ('f2', .3), ('f3', .3), ('f4', .3), ('f5', 1.2),
         ('g1', .6)]
MINSUB = {'f1': 1.8}
T = {}; t = 0.0; prev_end = 0.0
for k, gap in ORDER:
    t0 = max(prev_end + gap, t); t0 = round(math.ceil(t0 / SIX - 1e-9) * SIX, 4)
    T[k] = t0; d = VO[k]; t = t0 + max(1.8, d + .45); prev_end = t0 + d
# beat-specific holds: the countdown needs room between f3 and f4, the trials need their stamps
END = lambda k: T[k] + VO[k]
DUR = round(END('g1') + 3.4, 3)

# ================================================================= A: the real car (rail at RY)
RY = 1400; PIV = (1300, RY)                     # the car rocks about its rail contact
CX0, CX1 = 500, 2100                           # 40 ft = 1600 board px
CAB = (500, 830, 900, 1210); DECK = 1210; CH = (500, 1210, 2100, 1310)
G1, G2 = (1180, 1342), (1420, 1342)             # gyro casings in the belly
t_wob = .35
rig('car', PIV, moves=[], wobs=[dict(t=t_wob, amp=1.6, f=.75, k=1.25, len=4.0)])

# the rail (one thin line across the frame) and the ground
line('rail', [[60, RY], [2640, RY]], None, lw=9)
el(type='ink', kind='hatch', id='sleepers', lw=6, color='grey', alpha=.7,
   strokes=[dict(points=R([[x, RY + 6], [x + 10, RY + 34]]), t=None, d=.05, lw=6, color='grey') for x in range(90, 2640, 70)])
CAR = []
def cl(id, pts, lw=11, color='graphite', **k): CAR.append(line(id, pts, None, lw=lw, color=color, rig='car', **k))
cl('cab', box(*CAB)); cl('chassis', box(*CH), lw=12)
cl('cabwin1', rbox(540, 880, 690, 1010, 14), lw=7); cl('cabwin2', rbox(730, 880, 860, 1010, 14), lw=7)
cl('cabdoor', box(590, 1060, 700, 1210), lw=6, color='grey')
cl('roof', [[480, 830], [920, 830]], lw=13)
cl('rail_top', [[900, 1100], [2100, 1100]], lw=7)
el(type='ink', kind='hatch', id='posts', lw=6, color='graphite', alpha=.85, rig='car',
   strokes=[dict(points=R([[x, 1100], [x, DECK]]), t=None, d=.05, lw=6) for x in range(960, 2101, 120)])
cl('belly', rbox(1060, 1300, 1540, 1388, 30), lw=9)
for i, (gx, gy) in enumerate((G1, G2)):
    el(type='ink', kind='glow', id=f'glow{i}', c=[gx, gy], r=150, color=OR, alpha=.55, t=None, rig='car',
       lvl=[[0, 1], [0, 1]])
    el(type='ink', kind='spin', id=f'gy{i}', c=[gx, gy], r=34, n=3, lw=6, color=OR, t=None, rig='car', dir=1 if i == 0 else -1,
       rps=[[-1, 1.1]])
for i, bx in enumerate((700, 1900)):          # two bogies, each two wheels in line on the one rail
    for j, dx in enumerate((-60, 60)):
        cl(f'wh{i}{j}', circ(bx + dx, RY - 45, 44, 28), lw=9)
    cl(f'bog{i}', [[bx - 120, RY - 92], [bx + 120, RY - 92]], lw=9)
cl('buf0', [[470, 1260], [500, 1260]], lw=12); cl('buf1', [[2100, 1260], [2130, 1260]], lw=12)

# ---- hook HUD (frame 0 = cover)
hud(kind='block', t0=-1, t1=round(T['b1'] - .05, 3), fin=0, fout=.25, y=880, w=1000, pad=30, bg='#111318', bgA=.9, rule=OR,
    lines=[dict(text='THIS 22-TON TRAIN', size=78, color='#F4F1EB', weight=900, track=1, fit=1),
           dict(text='STANDS ON ONE RAIL', size=78, fit=1, color='#F59A45', weight=900, track=1)])

# ---- b1: no stand, no second rail (dashed, struck out)
tb1 = snap(T['b1'] + .05)
line('stand0', [[620, 1310], [560, RY], [680, RY], [620, 1310]], tb1, d=.3, lw=8, color='grey', dash=[14, 12])
line('stand1', [[1980, 1310], [1920, RY], [2040, RY], [1980, 1310]], round(tb1 + .2, 3), d=.3, lw=8, color='grey', dash=[14, 12])
write('w_stand', 'STAND', [520, 1540], round(tb1 + .1, 3), size=70, color='grey', d=.3)
line('rail2', [[300, RY + 95], [2400, RY + 95]], round(tb1 + .85, 3), d=.5, lw=8, color='grey', dash=[18, 14])
write('w_rail2', '2ND RAIL', [1700, 1560], round(tb1 + .9, 3), size=70, color='grey', d=.35)
ev(tb1, 'ink', d=.5, kind='line', v=.6); ev(tb1 + .85, 'dimzip', d=.5, v=.6)
tx1 = snap(T['b1'] + VO['b1'] * .35); tx2 = snap(T['b1'] + VO['b1'] * .85)
for i, (tt, x0, x1, y) in enumerate(((tx1, 480, 760, 1515), (tx2, 1660, 2040, 1535))):
    line(f'x{i}a', [[x0, y - 70], [x1, y + 20]], tt, d=.15, lw=12, color='graphite')
    line(f'x{i}b', [[x0, y + 20], [x1, y - 70]], round(tt + .12, 3), d=.15, lw=12, color='graphite')
    ev(tt, 'strike', v=.8)
for e in E:
    if e['id'] in ('stand0', 'stand1', 'w_stand', 'rail2', 'w_rail2', 'x0a', 'x0b', 'x1a', 'x1b'): e['out'] = round(T['c1'] + .1, 3); e['outD'] = .35
# ---- b2: the question, as a stamp over the car
tq = snap(T['b2'] + .15)
el(type='stamp', id='st_q', text="WHY DOESN'T IT FALL?", xy=[1300, 640], size=86, rot=-3, t=tq, seed=5, color=OR, out=round(T['c3'] - .3, 3), outD=.4)
ev(tq, 'stamp', v=.9)

# ---- c1: REAL tag clips onto the car (rides the car's rig)
tag('tag_real', 'REAL', [930, 960], snap(T['c1'] + .1), size=84, rot_=-4, mc=OR, rig='car')
# ---- c2: 40 passengers on the deck, then the stat chips one by one
tc2 = snap(T['c2'] + .05)
figures('pax', 950, 2070, DECK - 4, 96, 40, tc2, dt=.022, rows=2, rig_='car')
ev(tc2, 'ink', d=.9, kind='write', v=.5)
CHIPS = [('ch1909', '1909', [560, 1660]), ('ch40ft', '40 FT', [980, 1660]), ('ch22t', '22 TONS', [1480, 1660]), ('ch40p', '40 PASSENGERS', [760, 1850])]
for i, (cid, txt, xy) in enumerate(CHIPS):
    tag(cid, txt, xy, snap(T['c2'] + .5 + i * .42), size=72, rot_=(-2, 1.5, -1, 2)[i], mc=OR)

# ---- c3: guests push on one end; it doesn't roll. Quote chip from the 1909 press.
tc3 = snap(T['c3'] + .1)
for i, (hx, hy) in enumerate(((2215, 960), (2325, 1060))):
    hand = R([[hx, hy], [hx + 40, hy - 50], [hx + 75, hy - 40], [hx + 70, hy + 10], [hx + 110, hy - 10], [hx + 120, hy + 25], [hx + 60, hy + 75], [hx, hy + 60], [hx - 20, hy + 30], [hx, hy]])
    line(f'hand{i}', hand, round(tc3 + .15 * i, 3), d=.3, lw=8, color='graphite')
    line(f'push{i}', [[hx + 200, hy - 80], [hx + 125, hy + 5]], round(tc3 + .4 + .1 * i, 3), d=.2, lw=10, color='graphite', arrow=True)
ev(tc3, 'ink', d=.5, kind='line', v=.6); ev(tc3 + .5, 'arrow', v=.7)
rig('car', PIV, moves=[], wobs=RIGS['car']['wobs'] + [dict(t=round(tc3 + .55, 3), amp=.25, f=3.2, k=6, len=1.2), dict(t=round(tc3 + 1.0, 3), amp=.2, f=3.2, k=6, len=1.2)])
el(type='card', id='quote', xy=[1300, 640], w=1460, h=250, rot=-1, z=8, magnetR=20, magnets=[[-680, -95, 'graphite'], [680, -95, 'graphite']],
   arrive=dict(t=round(snap(T['c3'] + 1.3), 3), kind='drop', d=.3, lift=220, land=.9), leave=dict(t=round(T['c8'] - .1, 3), kind='pop', d=.4),
   lines=[dict(text='"could not be induced... to roll"', font='sans', weight=900, size=70, x=60, y=-6, color='graphite'),
          dict(text='1909 PRESS REPORT', font='mono', weight=600, size=44, x=62, y=78, color='grey', track=3)])
ev(T['c3'] + 1.6, 'land', size='mid', v=.7); ev(T['c3'] + 1.7, 'pin', v=.5)
for e in E:
    if e['id'] in ('hand0', 'hand1', 'push0', 'push1'): e['out'] = round(T['c4'] - .2, 3)

# ---- c4: the belly cutaway: two discs, counter-spun
IC = (1300, 2440); D1, D2 = (1030, 2440), (1570, 2440); DR = 175
tc4 = snap(T['c4'] - .35)
line('lead0', [[1080, 1392], [760, 2190]], tc4, d=.35, lw=6, color='grey', dash=[12, 10])
line('lead1', [[1520, 1392], [1840, 2190]], tc4, d=.35, lw=6, color='grey', dash=[12, 10])
line('inset', rbox(720, 2190, 1880, 2700, 40, 8), round(tc4 + .3, 3), d=.5, lw=8, color='grey', dash=[16, 12])
write('w_cut', 'CUTAWAY', [748, 2676], round(tc4 + .4, 3), size=44, color='grey', d=.3)
ev(tc4, 'dimzip', d=.6, v=.6)
GLOW_LVL = []   # filled below once the fear beat is timed
for i, (c_, dr) in enumerate(((D1, 1), (D2, -1))):
    el(type='ink', kind='glow', id=f'iglow{i}', c=list(c_), r=260, color=OR, alpha=.4, t=round(tc4 + .5, 3), d=.4)
    el(type='ink', kind='spin', id=f'disc{i}', c=list(c_), r=DR, n=4, lw=12, color='graphite', t=round(tc4 + .5 + .15 * i, 3), d=.4, dir=dr, mark=OR, rps=[[-1, .9]])
    a0, a1 = (-2.3, -.8) if dr > 0 else (-.8, -2.3)
    line(f'rot{i}', circ(c_[0], c_[1], DR + 45, 18, a0, a1), round(T['c4'] + VO['c4'] * .55 + .2 * i, 3), d=.35, lw=10, color=OR, arrow=True)
ev(tc4 + .5, 'ink', d=.6, kind='line', v=.6); ev(T['c4'] + VO['c4'] * .55, 'arrow', v=.8); ev(T['c4'] + VO['c4'] * .55 + .2, 'arrow', v=.7)
write('w_opp', 'opposite ways', [1300, 2660], round(T['c4'] + VO['c4'] * .75, 3), size=62, color=OR, align='center', d=.4)
tag('ch_pat', 'PATENTED 1903 · LOUIS BRENNAN', [520, 2840], snap(T['c4'] + .4), size=60, rot_=-1.5, mc='graphite', leave=dict(t=round(T['c6'] + .2, 3), kind='pop', d=.4))

# ---- c5: the car leans 3°, the orange push-back arrow fires, it snaps upright
tl = snap(T['c5'] + .25); tpush = snap(T['c5'] + VO['c5'] * .55)
RIGS['car']['moves'] += [mv(tl, .55, dr=3.0, a=2, b=2.4), mv(tpush + .12, .32, dr=-3.0, a=2.6, b=2)]
RIGS['car']['wobs'].append(dict(t=round(tpush + .44, 3), amp=.5, f=2.2, k=4, len=2))
write('w_3', '3°', [2230, 1500], round(tl + .35, 3), size=80, color='grey', d=.25)
line('arcpush', circ(2150, 1130, 330, 24, math.radians(80), math.radians(-40)), tpush, d=.3, lw=18, color=OR, arrow=True, out=round(T['c6'] + .2, 3))
ev(tl, 'creak', v=.8); ev(tpush, 'push', v=1.0)
for e in E:
    if e['id'] == 'w_3': e['out'] = round(tpush + .5, 3)

# ---- c6: public rides in London (a queue at the left, a chip)
tc6 = snap(T['c6'] + .05)
figures('queue', 80, 430, RY - 2, 110, 6, tc6, dt=.08, rows=1, color='grey')
line('q_rope', [[60, RY - 40], [450, RY - 40]], round(tc6 + .5, 3), d=.3, lw=5, color='grey')
ev(tc6, 'ink', d=.6, kind='write', v=.5)
tag('ch1910', '1910 · PUBLIC RIDES · LONDON', [560, 2025], snap(T['c6'] + .6), size=58, rot_=1.5, mc=OR)

# ---- c7: it worked, nobody bought it: grey stamp
tc7 = snap(T['c7'] + VO['c7'] * .55)
el(type='stamp', id='st_na', text='NOT ADOPTED', xy=[1730, 955], size=88, rot=-6, t=tc7, seed=9, color='grey', alpha=.85, rig='car')
ev(tc7, 'stamp', v=.6, grey=1)

# ---- c8: THE FEAR: gyros slow, a dashed ghost of the car tipping (a drawing, never an event)
tc8 = snap(T['c8'] + .1); tfall = snap(T['c8'] + VO['c8'] * .7)
GLOW_LVL = [[tc8, 1], [tc8 + 1.2, .12], [T['c9'] + .2, .12], [T['c9'] + 1.2, 1]]
for e in E:
    if e['id'] in ('glow0', 'glow1', 'iglow0', 'iglow1'): e['lvl'] = R(GLOW_LVL)
    if e['id'] in ('gy0', 'gy1', 'disc0', 'disc1'):
        v = 1.1 if e['id'].startswith('gy') else .9
        e['rps'] = R([[-1, v], [tc8, v], [tc8 + 1.4, .05], [T['c9'] + .2, .05], [T['c9'] + 1.4, v]])
HIDE = lambda pre: R(pre + [[T['c9'] + 1.0, pre[-1][1] if pre else 1], [T['c9'] + 1.6, 0], [T['g1'] - .4, 0], [T['g1'] + .6, 1]])
for e in E:
    if e['id'] in ('lead0', 'lead1', 'inset', 'w_cut', 'disc0', 'disc1', 'rot0', 'rot1', 'w_opp'): e['lvl'] = HIDE([[0, 1]])
    if e['id'] in ('iglow0', 'iglow1'): e['lvl'] = HIDE([[tc8, 1], [tc8 + 1.2, .12]])
ghost = rot(box(CX0, CAB[1], CX1, RY - 90), PIV, -17)
line('ghost', ghost, round(tfall - .2, 3), d=.5, lw=10, color='graphite', dash=[14, 12], out=round(T['c9'] + .3, 3))
line('fallarc', circ(PIV[0], PIV[1], 700, 22, math.radians(-90), math.radians(-150)), tfall, d=.4, lw=12, color='graphite', dash=[18, 12], arrow=True, out=round(T['c9'] + .3, 3))
tag('tag_fear', 'THE FEAR', [560, 590], snap(tfall + .1), size=80, rot_=-3, mc='graphite', leave=dict(t=round(T['c9'] + .25, 3), kind='pop', d=.4))
ev(tc8, 'spindown', v=1.0); ev(tfall - .2, 'ink', d=.6, kind='line', v=.5)

# ================================================================= B: the 1:8 model on its wire rope -> PLUMBLINE's cable
RP = 3450                                       # rope height
tc9 = snap(T['c9'] - .1)
line('post0', [[300, RP - 30], [300, RP + 380]], tc9, d=.25, lw=12)
line('post1', [[1300, RP - 30], [1300, RP + 380]], round(tc9 + .15, 3), d=.25, lw=12)
line('base_b', [[200, RP + 380], [1400, RP + 380]], round(tc9 + .2, 3), d=.3, lw=7, color='grey')
line('rope', [[300, RP], [1300, RP]], round(tc9 + .35, 3), d=.4, lw=6)
MCX = 800
rig('model', (MCX, RP), wobs=[dict(t=round(tc9 + 1.0, 3), amp=1.2, f=.9, k=1.6, len=3)])
for id_, pts, lw in (('m_body', box(MCX - 150, RP - 150, MCX + 150, RP - 50), 8), ('m_cab', box(MCX - 150, RP - 200, MCX - 60, RP - 150), 7),
                     ('m_wh0', circ(MCX - 70, RP - 24, 22, 16), 6), ('m_wh1', circ(MCX + 70, RP - 24, 22, 16), 6),
                     ('m_bel', rbox(MCX - 60, RP - 52, MCX + 60, RP - 8, 14), 6)):
    line(id_, pts, round(tc9 + .7, 3), d=.35, lw=lw, rig='model')
el(type='ink', kind='glow', id='m_glow', c=[MCX, RP - 30], r=90, color=OR, alpha=.5, t=round(tc9 + 1.0, 3), d=.4, rig='model')
ev(tc9, 'ink', d=1.0, kind='line', v=.6)
write('w_rope', 'steel wire rope', [330, RP + 120], round(tc9 + 1.2, 3), size=60, color='grey', d=.4)
for i, (cid, txt, xy) in enumerate((('ch1907', '1907', [200, RP + 560]), ('ch18', '1:8 MODEL', [560, RP + 560]), ('ch6ft', '6 FT', [1180, RP + 560]))):
    tag(cid, txt, xy, snap(T['c9'] + 1.0 + i * .35), size=66, rot_=(-1.5, 1, -2)[i], mc=OR, leave=dict(t=round(T['d1'] - .5 + .08 * i, 3), kind='pop', d=.4))
    ev(T['d1'] - .5 + .08 * i, 'pop', v=.6)

# ---- d1: the rope stretches right and becomes one long cable over a gorge
td1 = snap(T['d1'] - .2)
line('cable', [[1300, RP], [2620, RP]], td1, d=.8, lw=8, ease='linear')
ev(td1, 'dimzip', d=.8, v=.8)
gor = R([[1380, RP + 60], [1450, RP + 180], [1520, RP + 330], [1600, RP + 470], [1700, RP + 560], [1800, RP + 600]])
gor2 = R([[2560, RP + 60], [2480, RP + 200], [2420, RP + 320], [2300, RP + 480], [2150, RP + 560], [1950, RP + 610]])
line('gorge0', gor, round(td1 + .6, 3), d=.5, lw=9); line('gorge1', gor2, round(td1 + .8, 3), d=.5, lw=9)
line('river0', [[1800, RP + 600], [1950, RP + 610]], round(td1 + 1.2, 3), d=.2, lw=8, color='water')
el(type='ink', kind='hatch', id='rock', lw=5, color='grey', alpha=.6,
   strokes=[dict(points=R([[x, y], [x + 40, y + 30]]), t=round(td1 + 1.0 + i * .03, 3), d=.06, lw=5, color='grey')
            for i, (x, y) in enumerate([(1430, RP + 120), (1500, RP + 260), (1580, RP + 400), (1680, RP + 520), (2500, RP + 140), (2420, RP + 270), (2320, RP + 410), (2180, RP + 520)])])
ev(td1 + .6, 'ink', d=.8, kind='line', v=.5)
hud(kind='block', t0=round(snap(T['d1'] + .1), 3), t1=round(T['e1'] - .2, 3), pop=True, y=210, w=900, pad=26, bg='#111318', bgA=.9, rule=OR,
    lines=[dict(text='PLUMBLINE', size=110, color='#F4F1EB', weight=900, track=6), dict(text='FILE 08 · A WHAT-IF PROGRAM', size=40, color='#F59A45', weight=600, font='mono', track=3)])
ev(T['d1'] + .1, 'title', v=1.0)

def carriage(name, cx, cy, s, t0, glow_lvl=None, rps=None, label=False):
    """PLUMBLINE carriage, side-on, standing upright ON a cable (cable at cy): cable wheels on the top of the cable, a longer gyro housing"""
    ids = []
    def L(id_, pts, lw): ids.append(line(f'{name}_{id_}', pts, t0, d=.35, lw=lw, rig=name))
    L('body', rbox(cx - 200 * s, cy - 250 * s, cx + 200 * s, cy - 95 * s, 30 * s), 9 * max(.7, s))
    L('nose', R([[cx + 200 * s, cy - 230 * s], [cx + 250 * s, cy - 170 * s], [cx + 200 * s, cy - 110 * s]]), 8 * max(.7, s))
    for k in range(4): L(f'win{k}', rbox(cx - 170 * s + k * 85 * s, cy - 225 * s, cx - 110 * s + k * 85 * s, cy - 170 * s, 10 * s, 4), 5 * max(.7, s))
    L('hous', rbox(cx - 170 * s, cy - 98 * s, cx + 170 * s, cy - 40 * s, 28 * s), 8 * max(.7, s))
    for k, dx in enumerate((-110, 110)):
        L(f'cw{k}', circ(cx + dx * s, cy - 20 * s, 20 * s, 16), 7 * max(.7, s))
    el(type='ink', kind='glow', id=f'{name}_glow', c=[cx, cy - 69 * s], r=170 * s, color=OR, alpha=.5, t=t0, d=.4, rig=name, **({'lvl': glow_lvl} if glow_lvl else {}))
    for k, dx in enumerate((-80, 80)):
        el(type='ink', kind='spin', id=f'{name}_g{k}', c=[cx + dx * s, cy - 69 * s], r=24 * s, n=3, lw=5 * max(.7, s), color=OR, t=t0, d=.3, rig=name, dir=1 if k else -1, rps=rps or [[-1, 1.2]])
    return ids

# ---- d2: the carriage on the cable, no towers between
CCX = 1960
rig('pl', (CCX, RP), wobs=[dict(t=round(snap(T['d2']) + .6, 3), amp=1.0, f=.8, k=1.5, len=3)])
carriage('pl', CCX, RP, 1.0, round(snap(T['d2']), 3))
ev(T['d2'], 'ink', d=.8, kind='line', v=.6)
write('w_notow', 'no towers', [1960, RP + 300], snap(T['d2'] + VO['d2'] * .72), size=66, color='graphite', align='center', d=.4)
# ---- d3: the spec plate
el(type='card', id='spec', xy=[1960, 4260], w=1380, h=330, rot=-.8, z=8, magnetR=22, magnets=[[-630, -120, OR], [630, -120, 'graphite']],
   arrive=dict(t=round(snap(T['d3']), 3), kind='drop', d=.3, lift=220, land=.9), leave=dict(t=round(T['e1'] - .6, 3), kind='pop', d=.4),
   lines=[dict(text='PLUMBLINE · SPEC', font='mono', weight=600, size=46, x=60, y=-70, color='grey', track=3),
          dict(text='1 CABLE · 2 COUNTER-SPUN GYROS', font='sans', weight=900, size=60, x=60, y=20, color='graphite'),
          dict(text='9,000 RPM', font='sans', weight=900, size=64, x=60, y=110, color=OR)])
ev(T['d3'] + .3, 'land', size='mid', v=.8); ev(T['d3'] + .4, 'pin', v=.5)

# ================================================================= C: trials
# ---- TRIAL 01: 40 riders rush to one side, lean < 2°
Y1 = 4950; T1X = 1000; S1 = 1.3
te1 = snap(T['e1'] - .1)
write('w_t1', 'TRIAL 01 · PLUMBLINE', [260, Y1 - 360], te1, size=78, color='graphite', d=.45)
line('t1_p0', [[250, Y1 - 40], [250, Y1 + 300]], round(te1 + .2, 3), d=.25, lw=11)
line('t1_p1', [[1750, Y1 - 40], [1750, Y1 + 300]], round(te1 + .3, 3), d=.25, lw=11)
line('t1_cab', [[250, Y1], [1750, Y1]], round(te1 + .45, 3), d=.4, lw=7)
write('w_t1c', 'test cable', [280, Y1 + 110], round(te1 + .7, 3), size=56, color='grey', d=.3)
rig('t1', (T1X, Y1), moves=[mv(snap(T['e1'] + VO['e1'] * .55), .6, dr=-2.0, a=2, b=2.4)])
carriage('t1', T1X, Y1, S1, round(te1 + .5, 3))
ev(te1, 'ink', d=.8, kind='write', v=.8)
rig('riders', (T1X, Y1), moves=[mv(snap(T['e1'] + VO['e1'] * .5), .7, dx=-95, a=2, b=2.6)])
figures('t1_pax', T1X - 120, T1X + 230, Y1 - 128, 84, 40, round(te1 + 1.0, 3), dt=.012, rows=2, rig_=['t1', 'riders'], lw=3.6)
ev(te1 + 1.0, 'ink', d=.5, kind='write', v=.4); ev(T['e1'] + VO['e1'] * .5, 'rush', v=.9)
GX, GY = 1480, Y1 + 280   # lean gauge
line('g_dial', circ(GX, GY, 140, 24, math.radians(-150), math.radians(-30)), round(te1 + .9, 3), d=.35, lw=8)
el(type='ink', kind='hatch', id='g_ticks', lw=6, color='graphite', alpha=.85,
   strokes=[dict(points=R([[GX + 140 * math.cos(math.radians(a)), GY + 140 * math.sin(math.radians(a))], [GX + 110 * math.cos(math.radians(a)), GY + 110 * math.sin(math.radians(a))]]), t=round(te1 + 1.1 + i * .04, 3), d=.05, lw=6) for i, a in enumerate(range(-150, -29, 20))])
rig('needle', (GX, GY), moves=[mv(snap(T['e1'] + VO['e1'] * .55), .35, dr=-24, a=1.6, b=3)])
RIGS['needle']['wobs'] = [dict(t=round(snap(T['e1'] + VO['e1'] * .55) + .35, 3), amp=3, f=2.4, k=4, len=1.5)]
line('g_needle', [[GX, GY], [GX, GY - 125]], round(te1 + 1.2, 3), d=.2, lw=9, color=OR, rig='needle')
write('w_lean', 'LEAN', [GX - 60, GY + 70], round(te1 + 1.3, 3), size=50, color='grey', d=.3)
write('w_2deg', '< 2°', [GX + 170, GY - 90], snap(T['e2'] + .5), size=90, color=OR, d=.3)
ts1 = snap(T['e2'] + .02)
el(type='stamp', id='stT1', text='HELD', xy=[1480, Y1 - 470], size=90, rot=-7, t=ts1, seed=11, color=OR)
ev(ts1, 'stamp', v=.85)

# ---- TRIAL 02: a 300 m span over a river, 12 t, a 70 km/h crosswind
Y2 = 5800; T2X = 1150
te3 = snap(T['e3'] - .1)
write('w_t2', 'TRIAL 02', [260, Y2 - 400], te3, size=78, color='graphite', d=.35)
line('t2_p0', [[250, Y2 - 40], [250, Y2 + 320]], round(te3 + .15, 3), d=.25, lw=11)
line('t2_p1', [[2050, Y2 - 40], [2050, Y2 + 320]], round(te3 + .25, 3), d=.25, lw=11)
line('t2_cab', [[250, Y2], [2050, Y2]], round(te3 + .35, 3), d=.5, lw=7)
el(type='ink', kind='hatch', id='t2_riv', lw=7, color='water', alpha=.8,
   strokes=[dict(points=R([[x0 + 30 * j, Y2 + 250 + 26 * j], [x0 + 30 * j + 140, Y2 + 240 + 26 * j], [x0 + 30 * j + 280, Y2 + 252 + 26 * j]]), t=round(te3 + .7 + .05 * (i + j), 3), d=.12, lw=7, color='water')
            for j in range(2) for i, x0 in enumerate(range(380, 1800, 340))])
el(type='ink', kind='dim', id='t2_dim', **{'from': [250, Y2 + 110], 'to': [2050, Y2 + 110]}, lw=7, color='blue', t=snap(T['e3'] + VO['e3'] * .35), d=.6)
write('w_300', '300 m', [T2X, Y2 + 200], snap(T['e3'] + VO['e3'] * .45), size=72, color='blue', align='center', d=.3)
rig('t2', (T2X, Y2), wobs=[])
carriage('t2', T2X, Y2, 1.2, round(te3 + .5, 3))
tag('ch12t', '12 T', [1640, Y2 - 230], snap(T['e3'] + VO['e3'] * .8), size=70, rot_=2, mc=OR)
ev(te3, 'ink', d=.8, kind='line', v=.7); ev(T['e3'] + VO['e3'] * .35, 'dimzip', d=.6, v=.7)
tw2 = snap(T['e4'] + .05)
for i, y in enumerate((Y2 - 290, Y2 - 210, Y2 - 130)):
    line(f't2_w{i}', [[330, y], [500 + 40 * i, y - 10], [700, y + 5]], round(tw2 + .1 * i, 3), d=.3, lw=7, color='grey', dash=[30, 14], arrow=True)
tag('chw70', 'WIND 70 KM/H', [1480, Y2 - 420], snap(T['e4'] + .5), size=62, rot_=-1.5, mc='graphite')
RIGS['t2']['wobs'] = [dict(t=round(tw2 + .5, 3), amp=1.4, f=1.1, k=1.6, len=3)]
ev(tw2, 'wind', d=2.6, v=.7)
ts2 = snap(T['e4'] + VO['e4'] * .78)
el(type='stamp', id='stT2', text='HELD', xy=[1000, Y2 - 470], size=90, rot=5, t=ts2, seed=12, color=OR)
ev(ts2, 'stamp', v=.9)

# ---- TRIAL 03: 1.2 km, 60 t, 90 km/h at mid-span: the cable runs on into the right third
Y3 = 6560; X3A, X3B = 260, 3100; MID = (X3A + X3B) / 2
te5 = snap(T['e5'] - .15)
write('w_t3', 'TRIAL 03', [980, Y3 - 400], te5, size=78, color='graphite', d=.35)
line('t3_p0', [[X3A, Y3 - 40], [X3A, Y3 + 230]], round(te5 + .1, 3), d=.25, lw=11)
line('t3_cab', [[X3A, Y3], [X3B, Y3]], round(te5 + .3, 3), d=1.6, lw=7, ease='linear')
line('t3_p1', [[X3B, Y3 - 40], [X3B, Y3 + 230]], round(te5 + 1.8, 3), d=.25, lw=11)
line('plat', box(X3B - 10, Y3 - 10, X3B + 300, Y3 + 60), round(te5 + 1.9, 3), d=.4, lw=9)
write('w_plat', 'PLATFORM', [X3B + 20, Y3 + 150], round(te5 + 2.1, 3), size=52, color='grey', d=.3)
el(type='ink', kind='dim', id='t3_dim', **{'from': [X3A, Y3 + 140], 'to': [X3B, Y3 + 140]}, lw=7, color='blue', t=snap(T['e5'] + VO['e5'] * .4), d=1.0)
write('w_12k', '1.2 km', [MID, Y3 + 112], snap(T['e5'] + VO['e5'] * .55), size=78, color='blue', align='center', d=.3)
ev(te5, 'ink', d=.5, kind='write', v=.8); ev(te5 + .3, 'dimzip', d=1.6, v=.8)
# trees under the span, bending in the wind
TREES = [(620, 6950), (1050, 6960), (2300, 6950), (2700, 6960)]
tw3 = snap(T['e6'] + .1)
for i, (x, y) in enumerate(TREES):
    rig(f'tree{i}', (x, y), moves=[mv(tw3 + .1 * i, .6, dr=9 + i % 2 * 3, a=1.8, b=2.4)], wobs=[dict(t=round(tw3 + .6 + .1 * i, 3), amp=2.5, f=1.4, k=1.2, len=4)])
    line(f'tr{i}', [[x, y], [x, y - 70]], round(te5 + .8 + .1 * i, 3), d=.2, lw=8, color='grey', rig=f'tree{i}')
    line(f'trc{i}', circ(x, y - 105, 40, 18), round(te5 + .9 + .1 * i, 3), d=.25, lw=7, color='grey', rig=f'tree{i}')
# the trial-03 carriage: starts at the left end, rolls to mid-span; at the verdict, creeps on to the platform
rig('t3', (X3A + 330, Y3))
tf3 = snap(T['f3'] + VO['f3'] * .45); tf4e = round(END('f4') + .15, 3)
CL_LVL = R([[0, 1], [tf3, 1], [tf4e, .08]])
carriage('t3', X3A + 330, Y3, 1.2, round(te5 + .4, 3), glow_lvl=CL_LVL, rps=R([[-1, 1.2], [tf3, 1.2], [tf4e, .04]]))
RIGS['t3']['moves'] = [mv(snap(T['e5'] + .6), 3.0, dx=MID - (X3A + 330), a=2, b=2.4), mv(tf3, tf4e - tf3, dx=X3B + 50 - MID, a=1.6, b=1.6)]
RIGS['t3']['wobs'] = [dict(t=round(tw3 + .4, 3), amp=1.6, f=1.0, k=1.2, len=4)]
tag('ch60t', '60 T', [MID - 560, Y3 - 250], snap(T['e5'] + VO['e5'] * .82), size=72, rot_=-2, mc=OR)
for i, y in enumerate((Y3 - 300, Y3 - 220, Y3 - 140)):
    line(f't3_w{i}', [[MID - 760 + 40 * i, y + 60], [MID - 560, y + 48], [MID - 360, y + 66]], round(tw3 + .08 * i, 3), d=.3, lw=8, color='grey', dash=[34, 14], arrow=True)
tag('chw90', 'WIND 90 KM/H', [MID + 380, Y3 - 330], snap(T['e6'] + .55), size=64, rot_=2, mc='graphite')
ev(tw3, 'wind', d=3.2, v=1.0)
ts3 = snap(T['e6'] + VO['e6'] * .8)
el(type='stamp', id='stT3', text='HELD', xy=[MID + 40, Y3 - 460], size=90, rot=-4, t=ts3, seed=13, color=OR)
ev(ts3, 'stamp', v=.95)

# ================================================================= verdict (f1-f5): one catch, power cut, 41 minutes, the platform, the stamp
tf2 = snap(T['f2'] + .2)
tag('pw_on', 'POWER ON', [MID + 420, Y3 - 650], snap(T['f1'] + .2), size=66, rot_=-2, mc=OR, strike=dict(t=round(T['f3'] + .3, 3), d=.25, color='red'))
tag('pw_0', 'POWER 0', [MID + 420, Y3 - 500], snap(T['f3'] + .55), size=66, rot_=2, mc='red')
ev(T['f3'] + .3, 'strike', v=.9); ev(T['f3'] + .3, 'cut', v=1.0)
hud(kind='block', t0=round(T['f3'] + .5, 3), t1=round(T['f5'] - .1, 3), pop=True, x=300, y=300, w=500, pad=18, bg='#111318', bgA=.88, rule=OR,
    lines=[dict(text='SPIN-DOWN', size=40, color='#F59A45', weight=600, font='mono', track=4),
           dict(clock={'ta': tf3, 'tb': round(tf4e - .05, 3), 'from': 2460, 'to': 0}, text='41:00', size=150, color='#F4F1EB', weight=900, track=2)])
ev(tf3, 'countdown', d=tf4e - tf3, v=1.0)
# the stamp sheet (right third), drawn on the board so the stamp ink sits on it
SX0, SY0, SX1, SY1 = 2830, 5400, 3470, 6150
line('sheet', box(SX0, SY0, SX1, SY1), round(te5 + 2.0, 3), d=.5, lw=8, color='graphite')
write('sh1', 'FILE 08 · PLUMBLINE', [SX0 + 40, SY0 + 90], round(te5 + 2.3, 3), size=50, color='grey', d=.4)
line('sh_r', [[SX0 + 40, SY0 + 125], [SX1 - 40, SY0 + 125]], round(te5 + 2.5, 3), d=.3, lw=4, color='grey')
write('sh2', '1.2 km · 60 t', [SX0 + 40, SY0 + 210], round(te5 + 2.6, 3), size=52, color='graphite', d=.4)
write('sh3', 'spin-down 41 min', [SX0 + 40, SY0 + 290], round(T['f3'] + 1.0, 3), size=52, color='graphite', d=.5)
tst = snap(T['f5'] - .05)
el(type='stamp', id='stamp_cleared', text='CLEARED', xy=[(SX0 + SX1) / 2, SY0 + 470], size=120, rot=-7, t=tst, seed=31, color=OR)
el(type='stamp', id='stamp_never', text='NEVER SWITCH IT OFF', xy=[(SX0 + SX1) / 2, SY0 + 650], size=46, rot=-4, t=round(tst + .45, 3), seed=37, color=OR)
ev(tst, 'stamp', v=1.0, big=1); ev(tst + .45, 'stamp', v=.7)

# ================================================================= outro: pull-back, end text, comment ask
tg = T['g1']
hud(kind='block', t0=round(tg - .1, 3), t1=None, pop=True, y=24, w=860, pad=18, bg='#111318', bgA=.9, rule=OR,
    lines=[dict(text='NEXT CASE SUNDAY', size=64, color='#F4F1EB', weight=900, track=2), dict(text='FOLLOW @compandgrow', size=54, color='#F59A45', weight=800, track=1)])
TASK = round(DUR - 3.0, 3)
hud(kind='block', t0=TASK, t1=None, pop=True, y=1060, w=900, pad=24, bg='#FBFAF6', bgA=.96, rule=OR,
    lines=[dict(text='POWER CUT AT MID-SPAN.', size=48, color='#23272E', weight=900),
           dict(text='HOW MANY OF THE 41 MINUTES', size=48, color='#23272E', weight=900),
           dict(text='WOULD YOU STAY ON?', size=48, color='#23272E', weight=900),
           dict(text='COMMENT A NUMBER', size=60, color='#E8761C', weight=900, track=2)])
ev(TASK, 'tag', v=.6)

# ================================================================= camera
def fit(x0, x1, y0, y1, m=60, at=.42, zmax=1.4, top=230, bot=1480):
    """frame board box (x0..x1, y0..y1) inside the screen band top..bot (above the subtitle strip), centred at `at`"""
    w, h = x1 - x0 + 2 * m, y1 - y0 + 2 * m
    z = min(1080 / w, (bot - top) / h, zmax)
    cy_screen = (top + bot) / 2
    y = (y0 + y1) / 2 - (cy_screen - 960) / z
    y = max(y, 960 / z + 15)          # never show the wall above the board
    y = min(y, BH - 960 / z - 15)     # ... or below it
    return dict(x=(x0 + x1) / 2, y=y, z=round(z, 4))
def go(t, d, f, a=2, b=2.6, roll=None): return c.to(t, d, x=f['x'], y=f['y'], z=f['z'], roll=roll, a=a, b=b)
F0 = fit(440, 2160, 600, 1460, m=40, top=560, bot=1500)
c = Cam(F0['x'], 960 / (F0['z'] * 1.04) + 15, F0['z'] * 1.04)
c.to(0, 3.0, y=F0['y'], a=1.4, b=2.6)
c.to(0, 3.0, z=F0['z'], a=1.4, b=2.6)
go(T['c2'] + .3, 1.6, fit(420, 2180, 880, 1980, m=40, top=250))
go(T['c3'] - .1, 1.2, fit(380, 2600, 500, 1980, m=40, top=230))
go(T['c4'] - .45, 1.3, fit(400, 1950, 1150, 2930, m=40, top=230))
go(T['c5'] - .05, 1.0, fit(380, 2600, 700, 1640, m=40, top=380))
go(T['c6'] - .2, 1.2, fit(40, 2200, 560, 2120, m=30, top=230))
go(T['c8'] - .1, 1.0, fit(40, 2200, 380, 1700, m=40, top=230))
go(T['c9'] - .35, 1.6, fit(100, 1560, 3100, 4140, m=50, top=250))
go(T['d1'] - .3, 2.0, fit(1150, 2640, 3150, 4420, m=40, top=430))
go(T['e1'] - .45, 1.5, fit(200, 1800, 4500, 5300, m=40, top=230))
go(T['e3'] - .45, 1.4, fit(200, 2100, 5300, 6150, m=30, top=230))
go(T['e5'] - .45, 1.4, fit(200, 1900, 6080, 7000, m=30, top=230))
go(T['e5'] + .6, 3.0, fit(MID - 950, MID + 950, 6080, 7000, m=30, top=230), a=2, b=2.4)
go(T['f1'] - .3, 2.2, fit(MID - 760, MID + 1000, 5800, 6800, m=30, top=230, zmax=.85), a=1.6, b=2.6)
go(tf3, tf4e - tf3, fit(X3B - 1050, BW - 40, 5350, 6800, m=30, top=230), a=1.6, b=1.6)
c.shake(tst, amp=7, f=8.5, k=6.5, dir=(0, 1), roll=.02)
WALL = dict(x=BW / 2, y=BH / 2, z=min(1080 / BW, 1920 / BH) * .985)
c.to(tg - .45, 2.6, x=WALL['x'], y=WALL['y'], a=1.5, b=3.2); c.to(tg - .45, 2.9, z=WALL['z'], a=1.4, b=3.2)
c.to(tg + 2.5, DUR - tg - 2.5, z=WALL['z'] * 1.015, a=1.6, b=1.2)
ev(tg - .45, 'reveal')
for t_ in (T['c4'] - .45, T['c9'] - .35, T['d1'] - .3, T['e1'] - .45, T['e3'] - .45, T['e5'] - .45, tg - .45):
    ev(t_, 'whoosh', v=.45)

# ================================================================= subtitles and output
subs = []; keys = [k for k, _ in ORDER]
for i, k in enumerate(keys):
    t0 = T[k]; d = VO[k]; t1 = t0 + max(MINSUB.get(k, 1.8), d + .5)
    if i + 1 < len(keys): t1 = min(t1, T[keys[i + 1]] - .02)
    if k == 'g1': t1 = DUR
    subs.append(dict(t0=round(t0, 3), t1=round(t1, 3), zh='', en=SUBTXT[k], speech=d)); ev(t0, 'vo', id=k)
for s in subs:
    if s['t1'] - s['t0'] < 1.5: print('WARNING short subtitle', s['en'], round(s['t1'] - s['t0'], 2))
SIL = [[round(END('e6') + .25, 3), round(T['f1'] - .05, 3)], [round(END('f4') + .25, 3), round(tst - .02, 3)]]
scene = dict(dur=DUR, reveal=tg - .45, board=dict(w=BW, h=BH, seed=61, texScale=.42, ghosts=120), hand=1.0, sheen=.07,
             light=dict(x=-1600, y=-2600, r=19000, min=.8),
             tray=[dict(kind='marker', color='graphite', x=700, rot=-2), dict(kind='marker', color='#E8761C', x=1100, rot=1.5),
                   dict(kind='marker', color='blue', x=1450, rot=-1), dict(kind='eraser', x=2500, rot=.5)],
             cam=c.json(), mb=[], rigs=RIGS, hud=HUD, elements=E, ev=sorted(EV, key=lambda e: e['t']), subs=subs, right_zone=RIGHT_ZONE)
json.dump(scene, open(os.path.join(HERE, 'film.json'), 'w'), indent=1)
json.dump([dict(t0=s['t0'], t1=s['t1'], text=s['en']) for s in subs], open(os.path.join(FILM, 'audio', 'cues.json'), 'w'), indent=1)
json.dump(dict(T=T, DUR=DUR, BPM=BPM, reveal=tg - .45, sil=SIL, tst=tst, tf3=tf3, tf4e=tf4e, tpush=tpush, tc8=tc8, tw2=tw2, tw3=tw3), open(os.path.join(FILM, 'audio', 'timeline.json'), 'w'), indent=1)

# ---- the Tue cut's opening (seg 0): the same first seconds, with the cut-only line x1 and its own hook plate
XD = round(VO['x1'] + .25 + .55, 3)
cut = json.loads(json.dumps(scene))
cut['dur'] = XD
cut['hud'] = [dict(kind='block', t0=-1, t1=None, fin=0, y=880, w=1000, pad=30, bg='#111318', bgA=.9, rule=OR,
                   lines=[dict(text='A REAL 22-TON TRAIN', size=69, color='#F4F1EB', weight=900, track=1, fit=1),
                          dict(text='BALANCED ON ONE RAIL', size=69, fit=1, color='#F59A45', weight=900, track=1)])]
cut['subs'] = [dict(t0=.25, t1=XD, zh='', en=CUTSUB['x1'], speech=VO['x1'])]
DROP = {'stand0', 'stand1', 'w_stand', 'rail2', 'w_rail2', 'x0a', 'x0b', 'x1a', 'x1b', 'st_q'}
cut['elements'] = [e for e in cut['elements'] if e.get('id') not in DROP]
cut['ev'] = [e for e in cut['ev'] if e['t'] < T['b1'] - .1 and e['type'] != 'vo'] + [dict(t=.25, type='vo', id='x1')]
json.dump(cut, open(os.path.join(HERE, 'film-cut.json'), 'w'), indent=1)
print('film.json', DUR, 's ·', len(E), 'elements ·', len(EV), 'events ·', len(subs), 'subtitles · cut seg0', XD, 's')
print('T', {k: round(v, 2) for k, v in T.items()})

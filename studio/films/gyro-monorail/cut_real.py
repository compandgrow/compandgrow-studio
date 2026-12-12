#!/usr/bin/env python3
"""Tue this_was_real cut for PLUMBLINE -> out/gyro-monorail-cut-real.mp4
seg 0: the cut-only opening (scenes/film-cut.json rendered to out/cut0.mp4: the film's first seconds with the hook plate
       A REAL 22-TON TRAIN / BALANCED ON ONE RAIL and the cut-only line x1), audio = the film's music/fx/room stems + x1,
       levelled to the film's own opening.
seg 1: c2-c5 (film 10.80-23.78)   seg 2: c7-d1 (film 26.90-40.25), with the comment ask on its last 3 s.
Then studio/tools/cutdown.py adds the 2.2 s end card FULL BRIEFING / on @compandgrow · FOLLOW.
Run from anywhere with LIB set:  $LIB/.venv/bin/python cut_real.py
"""
import json, os, subprocess, sys
import numpy as np, soundfile as sf, soxr
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'out'); A = os.path.join(HERE, 'audio')
LIB = os.environ['LIB']; sys.path.insert(0, LIB)
from core.audio.sfx import SR, hp, compress, add
REPO = os.environ.get('REPO', '/home/claude/compandgrow-studio')
SEGS = [(10.80, 23.78), (26.90, 40.25)]
FULL = os.path.join(OUT, 'gyro-monorail.mp4')
FONT = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
def run(c): r = subprocess.run(c, capture_output=True, text=True); r.returncode and sys.exit(r.stderr[-3000:]); return r.stderr
def lufs(path, ss=None, to=None):
    c = ['ffmpeg', '-hide_banner', '-nostats'] + (['-ss', str(ss), '-to', str(to)] if ss is not None else []) + ['-i', path, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-']
    e = run(c); I = [l for l in e.splitlines() if l.strip().startswith('I:')][-1]; return float(I.split()[1])

# ---- seg 0 audio: stems (no voice) + x1
cut = json.load(open(os.path.join(HERE, 'scenes', 'film-cut.json'))); XD = cut['dur']
st = {k: sf.read(os.path.join(A, 'stems', k + '.wav'), dtype='float32')[0] for k in ('music', 'fx', 'amb', 'vo')}
n = int(XD * SR); bed = (st['music'] + st['fx'] * .78 + st['amb'])[:n]
x, sr = sf.read(os.path.join(A, 'vo', 'x1.wav'), dtype='float32'); x = x.mean(1) if x.ndim > 1 else x
x = soxr.resample(x, sr, SR) if sr != SR else x; x = hp(x, 80); x = compress(x / (np.abs(x).max() + 1e-9), thr=.3, ratio=3.0)
vo = np.zeros((n, 2), np.float32); add(vo, x.astype(np.float32), .25, 1.0)
a1 = st['vo'][:n]; vo *= np.sqrt(np.mean(a1[np.abs(a1).max(1) > 1e-4] ** 2)) / np.sqrt(np.mean(vo[np.abs(vo).max(1) > 1e-4] ** 2))
seg0 = bed + vo; fo = int(.2 * SR); seg0[-fo:] *= np.linspace(1, .3, fo)[:, None]
sf.write(os.path.join(OUT, 'cut0.wav'), seg0, SR)
# level seg 0 to the finished film's own opening (same picture span)
target = lufs(FULL, 0, XD); have = lufs(os.path.join(OUT, 'cut0.wav')); g = target - have
print(f'seg0: film opening {target:.1f} LUFS, raw {have:.1f} -> gain {g:+.1f} dB')
run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(OUT, 'cut0.mp4'), '-i', os.path.join(OUT, 'cut0.wav'), '-filter_complex',
     f'[1:a]volume={g:.2f}dB,aresample=192000,alimiter=limit=0.82:attack=5:release=100:level=disabled:latency=1,aresample=48000[a]',
     '-map', '0:v', '-map', '[a]', '-t', f'{XD:.3f}', '-c:v', 'libx264', '-crf', '10', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '24', '-c:a', 'pcm_s16le', os.path.join(OUT, 'cut0.mov')])

# ---- intermediate: seg 0 + seg 1 + seg 2 (crf 10), comment ask burned on the last 3 s
fc, cat, tot = [], '', XD
fc.append('[0:v]setpts=PTS-STARTPTS,format=yuv420p[v0]'); fc.append('[0:a]asetpts=PTS-STARTPTS,afade=t=out:st=%.3f:d=0.06[a0]' % (XD - .06))
for i, (a, b) in enumerate(SEGS, 1):
    d = b - a
    fc.append(f'[1:v]trim={a}:{b},setpts=PTS-STARTPTS,format=yuv420p[v{i}]')
    fc.append(f'[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.06,afade=t=out:st={d - .12:.3f}:d=0.12[a{i}]'); tot += d
fc.append('[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[vc][ac]')
en = f"enable='between(t,{tot - 3.0:.3f},{tot - 1.5 / 24:.3f})'"; y0 = 1200  # ask off on the last frame: the end card holds that frame and must not show the ask under it
ask = (f"[vc]drawbox=x=90:y={y0}:w=900:h=230:color=0xFBFAF6@0.96:t=fill:{en},drawbox=x=90:y={y0}:w=900:h=10:color=0xE8761C@1:t=fill:{en},"
       f"drawtext=fontfile={FONT}:text='HOW LONG A CABLE WOULD YOU CROSS?':fontsize=42:fontcolor=0x23272E:x=(w-tw)/2:y={y0 + 48}:{en},"
       f"drawtext=fontfile={FONT}:text='COMMENT A NUMBER (M)':fontsize=58:fontcolor=0xE8761C:x=(w-tw)/2:y={y0 + 132}:{en}[v]")
fc.append(ask)
inter = os.path.join(OUT, 'cut-real-inter.mov')
run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(OUT, 'cut0.mov'), '-i', FULL, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[ac]',
     '-c:v', 'libx264', '-crf', '10', '-preset', 'medium', '-r', '24', '-c:a', 'pcm_s16le', inter])
final = os.path.join(OUT, 'gyro-monorail-cut-real.mp4')
r = subprocess.run(['python3', os.path.join(REPO, 'studio/tools/cutdown.py'), inter, final, f'0:{tot:.3f}', '--card-y', str(y0), '--line2', 'on @compandgrow · FOLLOW'], capture_output=True, text=True)
print(r.stdout, r.stderr[-1500:])
print('cut', round(tot + 2.2, 2), 's · segments', SEGS, '· seg0', XD)

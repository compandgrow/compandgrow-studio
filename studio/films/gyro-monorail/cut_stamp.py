#!/usr/bin/env python3
"""Tue stamp cut for PLUMBLINE -> media/2026-w53/gyro-monorail-cut-stamp.mp4  (review round 1 fixes)
One film segment, e5-f5 (film 64.75-88.40), from the archived full-film upload, plus cut-only overlays:
  0.00-0.04 s  subtitle strip (frame 0 only) patched from film frame 1555 / 64.79 s, between subtitles (the faded trial-2 subtitle "A 70 km/h crosswind. Held." is gone there)
  0.00-3.00 s  hook plate (cut-real style: dark box, orange rule, Archivo Black): PLUMBLINE · what-if / TRIAL 03 · 60 TONS /
               ON ONE CABLE, 1.2 KM, top-middle, over trials 01-02 (already HELD)
  3.00-8.00 s  comment ask in the same slot (opaque paper box): POWER CUT AT MID-SPAN. / HOW MANY OF THE 41 MINUTES /
               WOULD YOU STAY ON? / COMMENT A NUMBER
Then studio/tools/cutdown.py adds the 2.2 s end card, fully opaque at card-y 1240 (covers the PLATFORM label, clear of the
platform box and the subtitle strip).  Needs system ffmpeg 6.1 (drawtext).  Run: python3 cut_stamp.py
"""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
SRC = os.path.join(REPO, 'media/2026-w50/gyro-monorail-full.mp4')
OUT = os.path.join(REPO, 'media/2026-w53/gyro-monorail-cut-stamp.mp4')
A, B = 64.75, 88.40; D = B - A
FFMPEG = '/usr/bin/ffmpeg'
BLACK = '/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'
MONO = next((p for p in ['/tmp/lemo-opuscar/films/brain-08/kit/fonts/IBMPlexMono-SemiBold.ttf',
                         os.path.join(os.environ.get('LIB', '/tmp/lemo-opuscar'), 'films/gyro-monorail/kit/fonts/IBMPlexMono-SemiBold.ttf'),
                         '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'] if os.path.exists(p)))
def run(c):
    r = subprocess.run(c, capture_output=True, text=True); r.returncode and sys.exit(r.stderr[-3000:]); return r

tmp = tempfile.mkdtemp(prefix='cutstamp-')
def tf(name, text):  # drawtext via textfile: no escaping of ':' '·' ',' '?'
    p = os.path.join(tmp, name); open(p, 'w', encoding='utf-8').write(text); return p
def txt(font, size, color, y, text, en, name):
    return f"drawtext=fontfile={font}:textfile={tf(name, text)}:fontsize={size}:fontcolor={color}:x=(w-tw)/2:y={y}:{en}"

# clean subtitle-strip patch (film frame 1555)
patch = os.path.join(tmp, 'patch.png')
run([FFMPEG, '-v', 'error', '-y', '-i', SRC, '-frames:v', '1', '-vf', 'trim=start_frame=1555,crop=700:120:190:1515', patch])  # film frame 1555 = 64.79 s, strip empty

X, W = 60, 960
# hook plate 0-3 s, y 250-590
h_en = "enable='lt(t,3.0)'"; hy = 250
hook = [f"drawbox=x={X}:y={hy}:w={W}:h=340:color=0x23272E@1:t=fill:{h_en}",
        f"drawbox=x={X}:y={hy}:w={W}:h=10:color=0xE8761C@1:t=fill:{h_en}",
        txt(MONO, 36, '0xB9B4AA', hy + 40, 'PLUMBLINE · what-if', h_en, 'h0'),
        txt(BLACK, 68, '0xF4F1EB', hy + 108, 'TRIAL 03 · 60 TONS', h_en, 'h1'),
        txt(BLACK, 68, '0xE8761C', hy + 208, 'ON ONE CABLE, 1.2 KM', h_en, 'h2')]
# comment ask 3-8 s, same slot, y 250-600
a_en = "enable='between(t,3.0,8.0)'"; ay = 250
ask = [f"drawbox=x={X}:y={ay}:w={W}:h=350:color=0xFBFAF6@1:t=fill:{a_en}",
       f"drawbox=x={X}:y={ay}:w={W}:h=10:color=0xE8761C@1:t=fill:{a_en}",
       f"drawbox=x={X}:y={ay}:w={W}:h=350:color=0x23272E@1:t=3:{a_en}",
       txt(BLACK, 46, '0x23272E', ay + 42, 'POWER CUT AT MID-SPAN.', a_en, 'a1'),
       txt(BLACK, 46, '0x23272E', ay + 104, 'HOW MANY OF THE 41 MINUTES', a_en, 'a2'),
       txt(BLACK, 46, '0x23272E', ay + 166, 'WOULD YOU STAY ON?', a_en, 'a3'),
       txt(BLACK, 64, '0xE8761C', ay + 252, 'COMMENT A NUMBER', a_en, 'a4')]
fc = (f"[0:v]trim={A}:{B},setpts=PTS-STARTPTS[b];[b][1:v]overlay=190:1515:enable='lt(t,0.02)'[p];"
      f"[p]{','.join(hook + ask)}[v];[0:a]atrim={A}:{B},asetpts=PTS-STARTPTS[a]")
inter = os.path.join(tmp, 'inter.mov')
run([FFMPEG, '-v', 'error', '-y', '-i', SRC, '-loop', '1', '-i', patch, '-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-t', f'{D:.3f}',
     '-c:v', 'libx264', '-crf', '10', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '24', '-c:a', 'pcm_s16le', '-ar', '48000', inter])
r = run(['python3', os.path.join(REPO, 'studio/tools/cutdown.py'), inter, OUT, f'0:{D:.3f}', '--card-y', '1240', '--card-alpha', '1.0',
         '--line2', 'on @compandgrow · FOLLOW'])
print(r.stdout.strip(), '| cut', round(D + 2.2, 2), 's | temp', tmp)

"""QA for the L I G H T reel. Run: python qa/test_reel.py  (exit code 1 on any failure)."""
import subprocess, json, numpy as np, os, sys
R = os.path.join(os.path.dirname(__file__), "..")
N = "NW-CONTENT-PENDANT-20261214-light-word-10s"
V = os.path.join(R, "renders", N + "-9x16.mp4"); V45 = os.path.join(R, "renders", N + "-4x5.mp4")
lay = json.load(open(os.path.join(R, "assets", "word_layout.json")))
CUTS = [0, 2.2, 4.4, 5.5, 6.6, 10.2]; res = []
def ok(name, cond, info): res.append((name, bool(cond), info)); print(("PASS " if cond else "FAIL ") + name + "  " + info)
def probe(p, e): return subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries",e,"-of","csv=p=0",p],capture_output=True,text=True).stdout.replace(",", " ").split()
raw = subprocess.run(["ffmpeg","-v","error","-i",V,"-vf","scale=540:960,format=gray","-f","rawvideo","-"],capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, 960, 540).astype(np.float32); t = np.arange(len(fr)) / 30
# 1 format
w, h = probe(V, "stream=width,height")[:2]; d = float(probe(V, "format=duration")[0])
ok("format 9:16", (w, h) == ("1080", "1920") and abs(d - 10.2) < 0.05, f"{w}x{h} {d:.2f}s")
w, h = probe(V45, "stream=width,height")[:2]; ok("format 4:5", (w, h) == ("1080", "1350"), f"{w}x{h}")
# 2 tube sits in the I slot in every product shot frame (brightest column in the letter band +/- above/below)
cap_t, cap_b = lay["cap_top"] // 2, lay["cap_bottom"] // 2; sx = lay["slot_x"] / 2
errs = []
for f, tt in zip(fr, t):
    if tt >= 6.6: break
    band = np.vstack([f[300:cap_t - 10], f[cap_b + 10:700]])   # outside the letter row
    prof = np.convolve(band.mean(0), np.ones(7) / 7, "same"); lo = int(sx) - 75
    win = prof[lo:int(sx) + 75]; wt = np.clip(win - (win.max() - 12), 0, None)   # lit tube near the slot
    errs.append(abs((wt * np.arange(lo, lo + len(win))).sum() / wt.sum() - sx) * 2)   # brightness-weighted centre
ok("pendant locked in I slot", max(errs) <= 24, f"max offset {max(errs):.0f}px over {len(errs)} frames")
# 3 the tube actually passes through the letter row (the I is drawn by the light)
cover = []
for f, tt in zip(fr, t):
    if tt >= 6.6: break
    col = f[cap_t:cap_b, int(sx) - 4:int(sx) + 5].mean(1); wall = np.median(f[cap_t:cap_b, 30:80])
    cover.append((col > wall + 25).mean())
ok("light fills the I", min(cover) >= 0.9, f"min share of I height lit {min(cover):.2f}")
# 4 letters readable: white letter pixels vs wall right next to them
m = []
for tt in (1.0, 3.3, 4.9, 6.0):
    f = fr[int(tt * 30)]; lx = lay["x"]["H"] // 2
    m.append(f[(cap_t + cap_b) // 2, lx + 5:lx + 15].mean() - np.median(f[cap_b + 20:cap_b + 60, lx:lx + 80]))
ok("letter contrast", min(m) >= 45, "white minus wall: " + ", ".join(f"{x:.0f}" for x in m))
# 5 flicker inside each shot (frame-to-frame mean brightness jumps, excluding cuts)
mean = fr.mean((1, 2)); j = np.abs(np.diff(mean)); worst = 0
for a, b in zip(CUTS[:-1], CUTS[1:]):
    seg = j[int(a * 30) + 1:int(b * 30) - 2]
    if len(seg): worst = max(worst, seg.max())
ok("no flicker", worst <= 2.5, f"max in-shot jump {worst:.2f}")
# 6 cuts on the beat: biggest jumps sit at the planned cut frames
for c in CUTS[1:-1]:
    k = int(round(c * 30)); ok(f"cut at {c}s", j[k - 2:k + 1].max() > np.median(j) * 3, f"jump {j[k-2:k+1].max():.1f}")
# 7 4:5 keeps the letters and the logo
ok("4:5 keeps word", lay["cap_top"] > 300 + 40 and lay["cap_bottom"] < 1650 - 40, f"caps {lay['cap_top']}-{lay['cap_bottom']} inside 300-1650")
# 8 audio
a = subprocess.run(["ffmpeg","-i",V,"-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr
I = float(a.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0]); ok("loudness", -15.5 <= I <= -12.5, f"{I} LUFS")
print(f"\n{sum(r[1] for r in res)}/{len(res)} passed"); sys.exit(0 if all(r[1] for r in res) else 1)

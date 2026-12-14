"""NixWoods 'L I G H T' word reel (format from an Instagram reference: a word with one letter
missing, a real object fills the gap). Here the glowing rosewood pendant is the I.

All footage is the owner's REAL pendant footage (graded clips from projects/lumen-wood-pendant-reel).
Each shot is speed-adjusted, then every frame is tracked and re-framed so the glowing tube sits
exactly in the I slot while the letters stay still.

Usage: python build.py   -> assets/shot*.mp4, assets/brand.mp4, assets/mix.wav, renders/*.mp4
"""
import subprocess, numpy as np, json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "..", "lumen-wood-pendant-reel", "hyperframes", "assets")
A = os.path.join(ROOT, "assets"); os.makedirs(A, exist_ok=True)
W, H, FPS = 1080, 1920, 30
FONT = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
X_I = 420            # where the tube sits (centre of the I slot)
Y_MID = 980          # vertical centre of the capitals

# (name, clip, start, source seconds, speed)  -> output length = seconds / speed
SHOTS = [
    ("shot1", "s2_line",   0.00, 2.20, 1.00),   # macro of the glowing line
    ("shot2", "s4_reveal", 0.05, 1.50, 0.682),   # thick walnut body, slow tilt
    ("shot3", "s5c",       0.00, 0.60, 0.545),  # full pendant on its cord
    ("shot4", "s5b",       0.07, 0.53, 0.48),   # wider, pendant smaller
]
# grade: a touch darker in the mids so white letters read on the cream wall; highlights untouched
GRADE = "curves=all='0/0 0.35/0.26 0.7/0.62 1/1'"


def run(cmd):
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode: sys.exit(r.stderr.decode()[-2000:])
    return r.stdout


def frames(path, ss, dur, speed):
    vf = f"setpts=PTS/{speed},fps={FPS}" if speed == 1 else f"setpts=PTS/{speed},framerate={FPS}:interp_start=0:interp_end=255"
    raw = run(["ffmpeg", "-v", "error", "-ss", str(ss), "-t", str(dur), "-i", path,
               "-vf", f"{vf},{GRADE},format=rgb24", "-f", "rawvideo", "-"])
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)


def tube_x(f):
    g = f[600:1350].astype(np.float32).mean(2).mean(0)
    g = np.convolve(g, np.ones(15) / 15, "same")
    k = int(np.argmax(g)); lo, hi = max(0, k - 160), min(W, k + 160)    # centre of the lit plateau, not its edge
    xs = np.nonzero(g[lo:hi] > g[k] - 12)[0] + lo
    return float((xs.min() + xs.max()) / 2)


def layout(size):
    """x positions for L _ G H T with the I slot centred on X_I."""
    font = ImageFont.truetype(FONT, size)
    wd = {c: font.getbbox(c)[2] - font.getbbox(c)[0] for c in "LGHT"}
    gap = 0.16 * size; slot = 0.26 * size
    xs = {"L": X_I - slot / 2 - gap - wd["L"]}
    x = X_I + slot / 2 + gap
    for c in "GHT":
        xs[c] = x; x += wd[c] + gap
    return font, xs, x - gap


def word_overlay():
    size = 300
    while True:
        font, xs, right = layout(size)
        if right <= W - 40 and xs["L"] >= 40: break
        size -= 2
    img = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(img)
    asc = font.getbbox("H"); cap_h = asc[3] - asc[1]
    y = Y_MID - cap_h / 2 - asc[1]
    for c, x in xs.items(): d.text((x - font.getbbox(c)[0], y), c, font=font, fill=(255, 255, 255, 255))
    # soft shadow so the white reads on a light wall
    a = np.array(img)[..., 3]
    sh = Image.fromarray(a).filter(ImageFilter.GaussianBlur(14))
    shadow = Image.new("RGBA", (W, H), (20, 12, 6, 0)); shadow.putalpha(sh.point(lambda v: int(v * 0.45)))
    out = Image.alpha_composite(shadow, img)
    out.save(os.path.join(A, "word_light.png"))
    meta = {"font_size": size, "x": {k: round(v) for k, v in xs.items()}, "right": round(right),
            "cap_top": round(Y_MID - cap_h / 2), "cap_bottom": round(Y_MID + cap_h / 2), "slot_x": X_I}
    json.dump(meta, open(os.path.join(A, "word_layout.json"), "w"), indent=1)
    return np.array(out).astype(np.float32) / 255, meta


def build_shot(name, clip, ss, dur, speed, ov):
    fr = frames(os.path.join(SRC, clip + ".mp4"), ss, dur, speed)
    n = int(round(dur / speed * FPS)); fr = fr[:n]
    xs = np.array([tube_x(f) for f in fr])
    xs = np.convolve(np.pad(xs, 4, mode="edge"), np.ones(9) / 9, "valid")      # smooth jitter
    # one zoom for the whole shot: the smallest that lets every frame put the tube on X_I
    z = max(1.0, max((W - X_I) / (W - x) for x in xs), max(X_I / x for x in xs)) * 1.02
    cw, ch = W / z, H / z
    # vertical: centre the lit part of the tube on the letter row (within the zoom margin)
    cys = []
    for f, x in zip(fr[::3], xs[::3]):
        col = f[:, int(x) - 6:int(x) + 7].astype(np.float32).mean((1, 2)); ys = np.nonzero(col > col.max() - 30)[0]
        cys.append((ys.min() + ys.max()) / 2)
    cy = float(np.median(cys)); y0 = min(max(cy - Y_MID / z, 0), H - ch)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "16", "-preset", "slow",
                          "-pix_fmt", "yuv420p", os.path.join(A, name + ".mp4")], stdin=subprocess.PIPE)
    rgb, al = ov[..., :3], ov[..., 3:]
    log = []
    for f, x in zip(fr, xs):
        x0 = min(max(x - X_I / z, 0), W - cw)
        im = Image.fromarray(f).resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
        a = np.asarray(im).astype(np.float32) / 255
        a = a * (1 - al) + rgb * al
        p.stdin.write((a * 255 + 0.5).astype(np.uint8).tobytes())
        log.append(round((x - x0) * z, 1))
    p.stdin.close(); p.wait()
    return {"shot": name, "clip": clip, "frames": len(fr), "zoom": round(z, 3), "tube_lit_centre_y_out": round((cy - y0) * z),
            "tube_x_out_min": min(log), "tube_x_out_max": max(log)}


def brand(bg_frame_path):
    """Card: last pendant frame, blurred + darkened, NixWoods lockup and two lines."""
    bg = Image.open(bg_frame_path).convert("RGB").filter(ImageFilter.GaussianBlur(28))
    bg = Image.blend(bg, Image.new("RGB", (W, H), (26, 17, 10)), 0.62)
    logo = Image.open(os.path.join(ROOT, "..", "wall-light-reference-reel", "brand", "nixwoods_lockup_cream.png"))
    logo = logo.crop(logo.getbbox()); lw = 600; logo = logo.resize((lw, round(logo.size[1] * lw / logo.size[0])), Image.LANCZOS)
    card = bg.copy().convert("RGBA")
    ly = 700; card.alpha_composite(logo, ((W - lw) // 2, ly))
    d = ImageDraw.Draw(card)
    f1 = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 46)
    f2 = ImageFont.truetype("/usr/share/fonts/opentype/inter/InterDisplay-Black.otf", 52)
    cream = (243, 232, 214)
    y = ly + logo.size[1] + 70
    for txt, f, yy in [("Handmade wood lights", f1, y), ("NIXWOODS.COM", f2, y + 80)]:
        bb = d.textbbox((0, 0), txt, font=f); d.text(((W - (bb[2] - bb[0])) / 2 - bb[0], yy), txt, font=f, fill=cream)
    card.convert("RGB").save(os.path.join(A, "brand_card.png")); bg.save(os.path.join(A, "brand_bg.png"))
    # bg holds, card fades in over 0.5s, gentle 3% push-in
    run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", "3.6", "-i", os.path.join(A, "brand_bg.png"),
         "-loop", "1", "-t", "3.6", "-i", os.path.join(A, "brand_card.png"),
         "-filter_complex", "[1]format=rgba,fade=in:st=0.15:d=0.5:alpha=1[c];[0][c]overlay,"
         "scale=w='1080*(1+0.03*t/3.6)':h=-2:eval=frame,crop=1080:1920,fps=30,format=yuv420p",
         "-c:v", "libx264", "-crf", "16", "-preset", "slow", os.path.join(A, "brand.mp4")])


if __name__ == "__main__":
    ov, meta = word_overlay(); print("layout", meta)
    report = []
    for s in SHOTS:
        report.append(build_shot(*s, ov)); print(report[-1])
    run(["ffmpeg", "-v", "error", "-y", "-ss", "0.5", "-i", os.path.join(SRC, "s5b.mp4"), "-frames:v", "1",
         "-vf", GRADE, os.path.join(A, "last.png")])   # clean frame (no letters) for the card background
    brand(os.path.join(A, "last.png"))
    json.dump({"layout": meta, "shots": report}, open(os.path.join(A, "build_report.json"), "w"), indent=1)
    print("done")

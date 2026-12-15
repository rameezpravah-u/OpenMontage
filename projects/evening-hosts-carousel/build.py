"""NixWoods 'Every good evening needs a few things' carousel (1080x1350, 9 slides).
Editorial curation format: cover, 7 lights (one per slide), closing slide."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
from pathlib import Path
R = Path(__file__).parent; A = R / "assets"; P = A / "products"; OUT = R / "renders"; OUT.mkdir(exist_ok=True)
W, H = 1080, 1350
CREAM = (243, 234, 219); TEAK = (74, 46, 30); INK = (43, 30, 22); GOLD = (196, 150, 90); MUTED = (122, 98, 80)
SERIF = str(A / "cormorant-garamond-latin-500-normal.ttf"); ITAL = str(A / "cormorant-garamond-latin-400-italic.ttf")
SANS = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"; SANSB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
f = lambda p, s: ImageFont.truetype(p, s)

# (file, crop box in source px, role line, product name, detail line, shopify handle)
PRODUCTS = [
    ("scandi.jpg", (30, 0, 1224, 1116), "The one that sets the table", "SCANDINAVIAN PENDANT", "Rosewood and teak · handcrafted in India", "scandinavian-rosewood-round-pendant-light"),
    ("drum.jpg", (60, 0, 1020, 897), "The one everyone gathers under", "AURA DRUM PENDANT", "Solid wood drum · made for the dining table", "aura-drum-solid-wood-pendant-light"),
    ("aurora.jpg", (0, 250, 1254, 1254), "The one that warms up the wall", "AURORA WALL LIGHT", "Solid teak · warm glow up and down", "nixwoods-aurora-linear-wall-light"),
    ("luma.jpg", (0, 120, 1254, 1188), "The one for late conversations", "LUMA PILLAR TABLE LAMP", "A slim column of warm light", "luma-pillar-ambient-lamp"),
    ("spiral.jpg", (0, 80, 1254, 1146), "The one that makes an entrance", "SCULPTED GLOW FLOOR LAMP", "Rosewood frame · sculpted light", "luminous-spiral-sculptural-sheesham-wood"),
    ("arden.jpg", (0, 40, 1254, 1212), "The one that keeps it soft", "ARDEN WALL LIGHT", "Rosewood · up and down LED", "arden-12-inch-rosewood-wooden-wall-light"),
    ("pendant3ft.jpg", (0, 0, 1024, 1024), "The one that knows when to dim", "3FT ROSEWOOD PENDANT", "Vertical pendant · built-in dimmer", "rosewood-vertical-pendant-lamp-3ft-dimmable"),
]

# size-callout lines baked into two product photos: (x0, x1, y_above, y_below) rows bridged by vertical interpolation
CLEAN = {"drum.jpg": [(225, 995, 668, 724)], "arden.jpg": [(145, 1145, 566, 610)]}

def load(fn):
    import numpy as np
    a = np.asarray(Image.open(P / fn).convert("RGB")).astype(float)
    for x0, x1, ya, yb in CLEAN.get(fn, []):
        top, bot = a[ya, x0:x1], a[yb, x0:x1]
        for y in range(ya + 1, yb):
            t = (y - ya) / (yb - ya); a[y, x0:x1] = top * (1 - t) + bot * t
    return Image.fromarray(a.astype("uint8")).filter(ImageFilter.SMOOTH) if fn in CLEAN else Image.fromarray(a.astype("uint8"))

def centered(d, y, text, font, fill, tracking=0):
    if tracking:
        widths = [d.textlength(c, font=font) for c in text]; tw = sum(widths) + tracking * (len(text) - 1)
        x = (W - tw) / 2
        for c, w in zip(text, widths): d.text((x, y), c, font=font, fill=fill); x += w + tracking
    else:
        d.text(((W - d.textlength(text, font=font)) / 2, y), text, font=font, fill=fill)

def fit(img, box_w, box_h):
    return ImageOps.fit(img, (box_w, box_h), Image.LANCZOS, centering=(0.5, 0.5))

def rounded(img, r):
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, *img.size), r, fill=255)
    out = Image.new("RGBA", img.size); out.paste(img, (0, 0), m); return out

def footer(d, n):
    centered(d, H - 70, f"{n:02d} / 09", f(SANS, 22), MUTED, tracking=3)

def cover():
    src = Image.open(P / "halo.jpg").convert("RGB")
    im = fit(src, W, H)
    grad = Image.new("L", (1, H)); [grad.putpixel((0, y), int(255 * min(1, max(0, (y - H * 0.38) / (H * 0.30))) ** 0.8)) for y in range(H)]
    dark = Image.new("RGB", (W, H), (28, 18, 12)); im = Image.composite(dark, im, grad.resize((W, H)))
    d = ImageDraw.Draw(im)
    centered(d, 860, "THE NIXWOODS EDIT", f(SANS, 24), GOLD, tracking=6)
    for i, line in enumerate(["Every good evening", "needs a few things."]):
        centered(d, 910 + i * 98, line, f(SERIF, 92), CREAM)
    centered(d, 1150, "Good company, something warm to pour,", f(ITAL, 40), (225, 210, 190))
    centered(d, 1198, "and a light that knows how to set the mood.", f(ITAL, 40), (225, 210, 190))
    centered(d, H - 70, "SWIPE  →", f(SANS, 22), (210, 190, 165), tracking=4)
    return im

def product(i, spec):
    fn, box, role, name, detail, _ = spec
    im = Image.new("RGB", (W, H), CREAM); d = ImageDraw.Draw(im)
    src = load(fn).crop(box)
    ph = rounded(fit(src, 920, 860), 28); im.paste(ph, (80, 80), ph)
    centered(d, 990, f"No. {i:02d}", f(ITAL, 38), GOLD)
    centered(d, 1036, role, f(SERIF, 64), INK)
    centered(d, 1132, name, f(SANSB, 26), TEAK, tracking=4)
    centered(d, 1176, detail, f(ITAL, 34), MUTED)
    footer(d, i + 1)
    return im

def closing():
    im = Image.new("RGB", (W, H), TEAK); d = ImageDraw.Draw(im)
    logo = Image.open(R.parent / "wall-light-reference-reel/brand/nixwoods_lockup_cream.png").convert("RGBA")
    logo = logo.resize((520, int(logo.height * 520 / logo.width)), Image.LANCZOS); im.paste(logo, ((W - 520) // 2, 300), logo)
    y = 300 + logo.height + 120
    centered(d, y, "Now, who's hosting tonight?", f(SERIF, 72), CREAM)
    centered(d, y + 110, "Seven handmade wood lights,", f(ITAL, 40), (225, 205, 180))
    centered(d, y + 160, "every one of them a good host.", f(ITAL, 40), (225, 205, 180))
    bw, bh, bx, by = 420, 84, (W - 420) // 2, y + 280
    d.rounded_rectangle((bx, by, bx + bw, by + bh), 42, fill=CREAM)
    centered(d, by + 27, "TAP TO SHOP", f(SANSB, 26), TEAK, tracking=5)
    centered(d, by + 130, "NIXWOODS.COM", f(SANS, 24), GOLD, tracking=5)
    centered(d, H - 70, "09 / 09", f(SANS, 22), (190, 160, 130), tracking=3)
    return im

slides = [cover()] + [product(i + 1, s) for i, s in enumerate(PRODUCTS)] + [closing()]
for n, s in enumerate(slides, 1):
    s.save(OUT / f"NW-CONTENT-EDIT-20261215-evening-hosts-{n:02d}-4x5.jpg", quality=95)
sheet = Image.new("RGB", (5 * 270, 2 * 338), "white")
for n, s in enumerate(slides): sheet.paste(s.resize((270, 338)), ((n % 5) * 270, (n // 5) * 338))
sheet.save(OUT / "contact_sheet.jpg", quality=90)
print("built", len(slides))

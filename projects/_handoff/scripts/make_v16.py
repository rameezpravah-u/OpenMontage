"""Build handoff v16 = v15 + evening-hosts carousel (OWNER OK NEEDED) + pendant L I G H T reel row from v11 (APPROVED),
so there is one current doc again. Usage: python3 make_v16.py v15.html out.html"""
import re, sys, html as H
src, out = sys.argv[1], sys.argv[2]
v = open(src, encoding="utf-8").read()
TD = ('<td colspan="1" rowspan="1" style="border-right-style:solid;padding:2.2pt 2.2pt 2.2pt 2.2pt;border-bottom-color:#000000;'
      'border-top-width:1pt;border-right-width:1pt;border-left-color:#000000;vertical-align:top;border-right-color:#000000;'
      'border-left-width:1pt;border-top-style:solid;border-left-style:solid;border-bottom-width:1pt;width:46.8pt;'
      'border-top-color:#000000;border-bottom-style:solid">')
P = '<p style="padding:0;margin:0;color:#000000;font-size:11pt;font-family:&quot;Arial&quot;;line-height:1.0;text-align:left">'
def span(t, bold=False):
    return (f'<span style="color:#000000;font-weight:{700 if bold else 400};text-decoration:none;vertical-align:baseline;'
            f'font-size:9pt;font-family:&quot;Arial&quot;;font-style:normal">{H.escape(t)}</span>')
def link(label, url):
    return (f'<span style="color:#0000ee;font-weight:400;text-decoration:underline;font-size:9pt;font-family:&quot;Arial&quot;">'
            f'<a href="{H.escape(url)}" style="color:inherit;text-decoration:inherit">{H.escape(label)}</a></span>')
def cell(inner): return TD + P + inner + '</p></td>'
def row(asset, typ, size, prod, real, status, links, caption, notes):
    files = '<span style="font-size:9pt"> · </span>'.join(link(l, u) for l, u in links)
    cells = [span("0"), span(asset), span(typ), span(size), span(prod), span(real), span(status, True), files, span(caption), span(notes)]
    return '<tr style="height:0pt">' + ''.join(cell(c) for c in cells) + '</tr>'

CDN = "https://cdn.shopify.com/s/files/1/0650/8488/3079/files/NW-CONTENT-EDIT-20261215-evening-hosts-{:02d}-4x5.jpg?v=1797323732"
carousel = row(
    "NW-CONTENT-EDIT-20261215-evening-hosts-carousel-v1", "carousel", "9 slides · 1080×1350 · 4:5 (JPG)",
    "brand edit: scandinavian-rosewood-round-pendant-light, aura-drum-solid-wood-pendant-light, nixwoods-aurora-linear-wall-light, "
    "luma-pillar-ambient-lamp, luminous-spiral-sculptural-sheesham-wood, arden-12-inch-rosewood-wooden-wall-light, "
    "rosewood-vertical-pendant-lamp-3ft-dimmable (cover photo: rosewood-pendant-light-hollow-curved-hanging)",
    "MIXED: photos are the store's own Shopify product images (several look like generated room scenes, not studio shoots); "
    "layout and text built in code",
    "OWNER OK NEEDED (made 15 Dec; owner saw the draft and said 'Ok'; not yet approved to post)",
    [(f"slide {n}", CDN.format(n)) for n in range(1, 10)] + [("cover", CDN.format(1))],
    "Every good evening needs a few things: good company, something warm to pour, and a light that knows how to set the mood. "
    "Seven handmade wood lights, every one of them a good host. Which one is hosting at yours? nixwoods.com "
    "#nixwoods #woodenlighting #pendantlight #homedecorindia #handmade",
    "Made 15 Dec. Format: a curation carousel inspired by IG Dg7uEkziImN (@thehouseofthings, bar cabinets as 'the unofficial hosts "
    "of every gathering'). Only the caption idea was used (its slides could not be opened); no images or layout copied. "
    "Slides: 1 cover 'Every good evening needs a few things.'; 2-8 one light each with a 'host' line (The one that sets the table / "
    "everyone gathers under / warms up the wall / for late conversations / makes an entrance / keeps it soft / knows when to dim), "
    "product name and one fact taken from that product's own Shopify title (checked live 15 Dec); 9 NixWoods logo, "
    "'Now, who's hosting tonight?', TAP TO SHOP, NIXWOODS.COM. No price, discount or delivery time on any slide. "
    "Size callouts ('20 INCH', '14 INCH') were removed from the Aura Drum and Arden store photos. Static post: no music in the files; "
    "add an in-app licensed track only if posting as a slideshow. AI label: D-114 (15 Dec) says no AI label, line or IG 'AI info' "
    "flag on new creatives; because several store photos look generated, ask Rameez before posting whether D-114 applies here. "
    "Do not change: slide order, on-screen text or crops; do not add prices. Source: projects/evening-hosts-carousel/build.py.")

PEND = "https://drive.google.com/file/d/{}/view"
pendant = row(
    "NW-CONTENT-PENDANT-20261214-light-word-10s-v1", "reel", "10.2 s · 1080×1920 · 9:16 (music in file); 4:5 cut 1080×1350",
    "rosewood-vertical-pendant-lamp-3ft-dimmable",
    "REAL (owner's own rosewood pendant footage; letters and music made in code)",
    "APPROVED (owner 14 Dec; never posted; organic)",
    [("9:16 file", PEND.format("1AtOBOjS1B8eHwmlEvk8GwpolTZ2g4Py1")), ("4:5 file", PEND.format("1BXaofl7wClVXS_JrKQdVJAgVBWxG3UhH")),
     ("cover", PEND.format("17YQ9H4GXNIyyFAyMWesOIctC4DseZ3NU"))],
    "Light, spelled in rosewood. One line of warm, even light, handmade by NixWoods. "
    "#nixwoods #pendantlight #woodenlight #warmlighting #handmade",
    "Carried over from v11 so this doc is complete on its own (v12-v15 did not include it). Made 14 Dec. Format: a word with one "
    "letter missing, filled by a real object (inspired by IG Df-W9t4oNLo, @industrias_mar: format only). On screen: L I G H T four "
    "times, the glowing pendant is the I; end card NixWoods logo, 'Handmade wood lights', NIXWOODS.COM. No price on screen. Music is "
    "baked in: original track made in code (projects/pendant-light-word-reel/score.py), ours, no licence needed. Nobody has "
    "listened to it yet: listen before posting. Do not change: letter positions, cut points or the end card. Checks passed 12/12. "
    "Files are in Google Drive 30-Creative/produced/rosewood-vertical-pendant-lamp-3ft-dimmable/ because the Shopify plan is at "
    "its 250-video limit.")

rows = list(re.finditer(r'<tr[^>]*>.*?</tr>', v, re.S))
plain = lambda r: H.unescape(re.sub(r'<[^>]+>', '\x00', r)).split('\x00')
def info(r):
    cells = [c for c in plain(r) if c.strip()]
    return cells[1] if len(cells) > 1 else "", cells[6] if len(cells) > 6 else ""
def insert_at(status_word, asset):
    last = None
    for i, m in enumerate(rows[1:], 1):
        a, st = info(m.group(0))
        if st.startswith(status_word):
            if a > asset: return m.start()
            last = m.end()
    return last
pos_c = insert_at("OWNER OK NEEDED", "NW-CONTENT-EDIT-20261215-evening-hosts-carousel-v1")
pos_p = insert_at("APPROVED", "NW-CONTENT-PENDANT-20261214-light-word-10s-v1")
for pos, r in sorted([(pos_c, carousel), (pos_p, pendant)], reverse=True):
    v = v[:pos] + r + v[pos:]
# renumber first cell of every data row
n = 0
def renum(m):
    global n
    r = m.group(0)
    if n == 0: n += 1; return r          # header
    r2 = re.sub(r'(<td[^>]*>\s*<p[^>]*>\s*<span[^>]*>)\d+(</span>)', lambda k: f"{k.group(1)}{n}{k.group(2)}", r, count=1)
    n += 1; return r2
v = re.sub(r'<tr[^>]*>.*?</tr>', renum, v, flags=re.S)
total = n - 1
# header text
v = v.replace("NW-OS-HANDOFF-20261215-video-studio-to-social-v15", "NW-OS-HANDOFF-20261215-video-studio-to-social-v16")
rep = [("Current version; replaces v14 (15 Dec).", "Current version; replaces v15 (15 Dec)."),
       ("375 rows", f"{total} rows"), ("APPROVED 92", "APPROVED 93"), ("OWNER OK NEEDED 44", "OWNER OK NEEDED 45")]
for a, b in rep:
    assert a in v, a; v = v.replace(a, b, 1)
m = re.search(r'Still read together with NW-OS-HANDOFF-20261214-video-studio-to-social-v11.*?not in this table\)\.', H.unescape(v), re.S)
# replace the 'read together with v11' sentence in the raw html (it may contain entities) by locating its start/end text
s0 = v.find("Still read together with")
if s0 >= 0:
    e0 = v.find("not in this table).", s0)
    if e0 > 0:
        v = v[:s0] + ("This doc now stands alone: the pendant L I G H T reel from v11 is included as a row. Updated 15 Dec (v16): adds "
                      "NW-CONTENT-EDIT-20261215-evening-hosts-carousel-v1, a 9-slide 'Every good evening needs a few things' carousel, "
                      "OWNER OK NEEDED.") + v[e0 + len("not in this table)."):]
open(out, "w", encoding="utf-8").write(v)
print("rows", total)

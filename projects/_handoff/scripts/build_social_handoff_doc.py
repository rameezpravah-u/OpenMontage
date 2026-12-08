import html, json
C = "https://cdn.shopify.com/s/files/1/0650/8488/3079/files/"
V = "https://cdn.shopify.com/videos/c/o/v/"
D = "checked 8 Dec 2026 on the live product page"
REPO = "GitHub rameezpravah-u/OpenMontage, branch claude/nixwoods-reels, "
AUR = "nixwoods-aurora-linear-wall-light"
rows = []
def r(aid, typ, size, prod, src, status, link, cover, cap, notes):
    rows.append(dict(aid=aid, typ=typ, size=size, prod=prod, src=src, status=status, link=link, cover=cover, cap=cap, notes=notes))

# ---------- older work (v3/v4 rows 1-37), re-checked 8 Dec ----------
r("NW-CONTENT-E4-20261115-rubiks-cube-one-turn-cinematic-v2","reel","15 s · 1080×1920 · 9:16","rubiks-cube-table-lamp-sheesham-wood","REAL (real hand, real lamp)","APPROVED (already posted on Instagram 24 Nov 2026, reel DgIXQtgqByC). Don't repost on IG.",
  C+"NW-CONTENT-E4-20261115-rubiks-cube-one-turn-cinematic-v2.mp4", C+"NW-CONTENT-E4-20261115-rubiks-cube-one-turn-cinematic-v2-cover.jpg",
  "One turn, and the whole room changes mood. Turn the glass: red, green, amber or warm. Solid Sheesham base, made by hand in India. #nixwoods #rubikscubelamp #moodlighting #homedecorindia #handmadeinindia",
  f"On screen: 'from ₹2,999' (Candy Glass) — matches live price, {D}. Music: Mixkit 'Vastness' (Mixkit free licence; credit in caption). A second 15 s 'One turn' reel went up on IG on 8 Dec (DgsO7XnByWK) — it may be this file or row 2; check before posting either again. Facebook/Pinterest/X/YouTube not checked. Don't trim the ending (it loops).")
r("NW-CONTENT-E4-20261114-rubiks-cube-one-turn-cinematic-v1","reel","15 s · 1080×1920 · 9:16","rubiks-cube-table-lamp-sheesham-wood","REAL","DO NOT POST (superseded by row 1; possibly the reel posted on IG 8 Dec, DgsO7XnByWK)",
  C+"NW-CONTENT-E4-20261114-rubiks-cube-one-turn-cinematic-v1.mp4", C+"NW-CONTENT-E4-20261114-rubiks-cube-one-turn-cinematic-v1-cover.jpg","—","Earlier cut of row 1's idea. Original score.")
r("NW-CONTENT-E4-20261114-rubiks-cube-just-turn-it-v1","reel","15 s · 1080×1920 · 9:16","rubiks-cube-table-lamp-sheesham-wood","REAL","APPROVED (already posted on Instagram 5 Dec 2026, reel Dgkr3kBuyBd)",
  C+"NW-CONTENT-E4-20261114-rubiks-cube-just-turn-it-v1.mp4", C+"NW-CONTENT-E4-20261114-rubiks-cube-just-turn-it-v1-cover.jpg",
  "No buttons. No remote. No app. Just turn it. Real glass on a solid Sheesham base, handcrafted in India. Which mood tonight? #nixwoods #rubikscubelamp #moodlighting #homedecorindia #handmadeinindia",
  "No price on screen. Original track. Posted on IG (matched by caption + length); other platforms not checked.")
r("NW-CONTENT-E3-20261111-teak-linear-pendant-installation-guide-v1","reel (install guide)","68 s · 1080×1920 · 9:16","teak-wood-hollow-bowl-pendant-light (Teak Linear pendant; confirm)","Animated guide (graphics, no camera footage)","APPROVED (live on site: nixwoods.com/pages/installation-video#pendant; posted on Instagram 19 Nov 2026, reel Df78zpWhmAL)",
  C+"NX-teak-linear-install-v2.mp4", C+"NX-teak-linear-install-v2-poster.jpg",
  "Hanging your Teak Linear pendant? Here's the whole install, step by step. Save this for fitting day. #nixwoods #pendantlight #installation #lightingtips #homedecorindia",
  "Shopify filename kept as NX-… on purpose: it is embedded on the live install page, and renaming an image/file changes its link. Tracking ID is the asset id in this row.")
r("NW-CONTENT-E3-20261112-wall-light-installation-guide-v1","reel (install guide)","68 s · 1080×1920 · 9:16","linear wall lights (several; keyhole mounting)","Animated guide (graphics, no camera footage)","APPROVED (live on site: nixwoods.com/pages/installation-video#wall; posted on Instagram 19 Nov 2026, reel Df82GR0g5Zn)",
  C+"NX-wall-light-install-v1.mp4", C+"NX-wall-light-install-v1-poster.jpg",
  "How to mount a linear wooden wall light, start to finish. Save this for fitting day. #nixwoods #walllight #installation #lightingtips #homedecorindia",
  "Shopify filename kept as NX-… on purpose (live on the install page; a rename would break it).")
r("NW-CREATIVE-20261112-thank-you-insert-A5-v1","print (A5 card)","A5 PDF + PNG","— (parcel insert)","Design (no footage)","DO NOT POST (print item, not social content)",
  "Drive: 30-Creative/_to-be-tagged/ (not in Shopify Files)","—","—","Print only. Could be photographed for an unboxing post later.")
r("NW-ADS-VID-20261124-aurora-7pm-v2-9x16-v3","reel","22 s · 1080×1920 · 9:16",AUR,"MIXED: real Aurora footage + a drawn tubelight in the first 1.2 s (labelled illustration, not AI)","OWNER OK NEEDED",
  V+"c0e69227d17e48f791fa8604b639d693.mp4", C+"NW-ADS-VID-20261124-aurora-7pm-v2-9x16-v3-cover.jpg",
  "Every Indian home at 7 pm… and then the Aurora. Solid teak, warm white glow, made by hand in Khatauli. #nixwoods #walllight #woodenlighting #homedecorindia #handmadeinindia",
  f"On screen: 'Our most-ordered wall light' (re-checked 8 Dec: Aurora is still by far the most-ordered wall light over the last 30 days), '30 or 48 inches, from ₹1,999' ({D}), 'Free shipping on prepaid orders'. Not found in the Meta ad account by name. Music not recorded in v4. Best version of the tube-light idea: use this, not rows 70–71.")
r("NW-ADS-VID-20261124-aurora-7pm-v2-4x5-v3","reel (feed cut)","22 s · 1080×1350 · 4:5",AUR,"MIXED (as row 7)","OWNER OK NEEDED",
  V+"f88a432e8d8e4fd38e8e15c999a3e35a.mp4", C+"NW-ADS-VID-20261124-aurora-7pm-v2-4x5-v3-cover.jpg","Same as row 7.","Feed version of row 7. Same checks.")
trade = [("your-client-wants-warm-spec","Compact designer spec","compact-wooden-wall-light","c38bd3daeac84912936057757fb138ec","e69587e774e642e486af97c3174eabd0","12.5 s",
          "Your client wants warm. Here's the spec: solid Sheesham, two 3000K LED strips, dims by remote. Made to your size in Khatauli. #nixwoods #interiordesignindia #architectsofindia #lightingdesign #walllight",
          "On screen: 24 or 40 in, two LED strips 3000K, remote dims, hardwired; trade card 'trade pricing · GST invoice · made to your size · nixwoods.com/pages/office'. No price."),
         ("aurora-spec","Aurora designer spec",AUR,"e50cfc59e10d4abb92bbc0968bb4c00e","9460c0a8601d40bdb2519a020f10f562","12.5 s",
          "One line of solid teak. Here's the spec for your next project: 30 or 48 in, warm 3000K, down or up and down, hidden bracket. #nixwoods #interiordesignindia #architectsofindia #lightingdesign #walllight",
          "On screen: 30 or 48 in solid teak, 3000K up to 2,200 lm, down or up+down, hidden bracket; trade card. No price."),
         ("three-walls-amberline","Amberline: three walls clients ask about","amberline-27-inch-wooden-wall-light","1bc2b380ffac47ca9cb38af00859abc4","03a61c4e51154db59aaae7aa947ab2d8","12.8 s",
          "Three walls clients always ask about: above the art, above the vanity mirror, the bare wall. One warm wooden light for each. #nixwoods #interiordesignindia #architectsofindia #lightingdesign #walllight",
          "Store photos of Amberline. Say 'real wood grain' only — never 'solid wood / not MDF' for Amberline. No price."),
         ("made-to-your-size","Made to your size, by hand in Khatauli","(custom / trade — no single handle)","a4b8ae1f08a74b34815f947af8903c5e","70bfa2cd5da44eac8a7072e7841f21da","10 s",
          "Your wall isn't a catalogue size. So your light needn't be. Made to your size, by hand in Khatauli. #nixwoods #interiordesignindia #architectsofindia #madetoorder #handmadeinindia",
          "Own workshop footage. No price.")]
for slug, what, prod, v916, v45, dur, cap, note in trade:
    for ratio, vid, size in (("9x16", v916, f"{dur} · 1080×1920 · 9:16"), ("4x5", v45, f"{dur} · 1080×1350 · 4:5")):
        src = "REAL (store photos)" if "amberline" in slug else ("REAL (own workshop footage)" if "size" in slug else "REAL (product footage + spec graphics)")
        r(f"NW-CONTENT-TRADE-2026112{'3'}-nixwoods-designers-{slug}-{ratio}-v2","reel (trade / designers)",size,prod,src,"OWNER OK NEEDED",
          V+vid+".mp4", C+f"NW-CONTENT-TRADE-20261123-nixwoods-designers-{slug}-{ratio}-v2-cover.jpg", cap,
          note+" Renamed from NW-SOCIAL-VID-… (tracking name is in the Shopify alt text; Shopify does not allow renaming video files, and the video link did not change). Post as a designer/trade group or in trade DMs, not mixed into the consumer grid.")
stat = [
 ("NW-ADS-STATIC-20261124-nixwoods-tubelight-amberline-7pm-45-v2","1080×1350 · 4:5","amberline-27-inch-wooden-wall-light","DO NOT POST (on-screen price is out of date)","On screen 'Amberline · ₹1,199' but the live price is ₹1,499 ("+D+"). Rebuild with ₹1,499 before any use. Meta ad T1 is paused."),
 ("NW-ADS-STATIC-20261124-nixwoods-tubelight-amberline-7pm-916-v2","1080×1920 · 9:16 (Story)","amberline-27-inch-wooden-wall-light","DO NOT POST (on-screen price is out of date)","Same as row 17 (₹1,199 shown, live ₹1,499)."),
 ("NW-ADS-STATIC-20261124-nixwoods-tubelight-amberline-mirror-45-v2","1080×1350 · 4:5","amberline-27-inch-wooden-wall-light","DO NOT POST (on-screen price is out of date)","On screen 'Amberline · ₹1,199', live ₹1,499 ("+D+"). Meta ad T2 is paused."),
 ("NW-ADS-STATIC-20261124-nixwoods-tubelight-amberline-mirror-916-v2","1080×1920 · 9:16 (Story)","amberline-27-inch-wooden-wall-light","DO NOT POST (on-screen price is out of date)","Same as row 19."),
 ("NW-ADS-STATIC-20261124-nixwoods-tubelight-aure-11pm-45-v1","1080×1350 · 4:5","aure-wood-linear-wall-light","AD ONLY (running as Meta ad T3 — ACTIVE on 8 Dec; organic only with owner OK after the brand-font rebuild)","On screen 'Aure · ₹1,799' — matches live price ("+D+"). Fonts are off the brand kit."),
 ("NW-ADS-STATIC-20261124-nixwoods-tubelight-aure-11pm-916-v1","1080×1920 · 9:16 (Story)","aure-wood-linear-wall-light","AD ONLY (Meta ad T3 active; organic only with owner OK after the brand-font rebuild)","Same as row 21."),
 ("NW-ADS-STATIC-20261124-nixwoods-tubelight-compact-flat-45-v1","1080×1350 · 4:5","compact-wooden-wall-light","AD ONLY (Meta ad T4, paused; organic only with owner OK after the brand-font rebuild)","On screen 'Compact · from ₹4,999' — matches ("+D+"). Weakest of the four (bare wall). Meta ad T4 is paused. Fonts off brand kit."),
 ("NW-ADS-STATIC-20261124-nixwoods-tubelight-compact-flat-916-v1","1080×1920 · 9:16 (Story)","compact-wooden-wall-light","AD ONLY (Meta ad T4, paused)","Same as row 23."),
 ("NW-ADS-STATIC-20261124-nixwoods-search-aurora-45-v1","1080×1350 · 4:5",AUR,"OWNER OK NEEDED","On screen 'from ₹1,999', '30 or 48 in · warm 3000K' — matches ("+D+"). Fonts off brand kit."),
 ("NW-ADS-STATIC-20261124-nixwoods-mythfact-aure-45-v1","1080×1350 · 4:5","aure-wood-linear-wall-light","OWNER OK NEEDED","On screen '₹1,799' (Aure) — matches ("+D+"). Fonts off brand kit."),
 ("NW-ADS-STATIC-20261124-nixwoods-usvsthem-compact-45-v1","1080×1350 · 4:5","compact-wooden-wall-light","OWNER OK NEEDED","On screen 'Compact · from ₹4,999' — matches ("+D+")."),
 ("NW-ADS-STATIC-20261124-nixwoods-tierlist-amberline-45-v1","1080×1350 · 4:5","amberline-27-inch-wooden-wall-light","DO NOT POST (on-screen price is out of date)","On screen 'Amberline · ₹1,199', live ₹1,499 ("+D+"). Rebuild before use."),
 ("NW-ADS-STATIC-20261124-nixwoods-dontbuy-aurora-45-v1","1080×1350 · 4:5",AUR,"OWNER OK NEEDED","On screen 'Aurora · from ₹1,999' — matches ("+D+")."),
 ("NW-ADS-STATIC-20261124-nixwoods-venn-aure-45-v1","1080×1350 · 4:5","aure-wood-linear-wall-light","OWNER OK NEEDED","On screen 'Aure · ₹1,799' — matches ("+D+")."),
]
caps = {
 "aure": "Not a lamp. Not furniture. Somewhere in between. Solid teak, warm light, made by hand. #nixwoods #walllight #woodenwalllight #homedecorindia #handmadeinindia",
 "compact": "Swap the cold white for a warm wall glow. Solid Sheesham, dims with a remote. #nixwoods #walllight #woodenwalllight #homedecorindia #warmlighting",
 "aurora": "A wall light that doesn't look like a tubelight. Solid teak, warm 3000K glow, 30 or 48 inch. #nixwoods #walllight #woodenlighting #homedecorindia #handmadeinindia",
}
for aid,size,prod,status,note in stat:
    key = "aure" if "aure" in aid else "compact" if "compact" in aid else "aurora" if "aurora" in aid else None
    r(aid,"image" + (" (Story)" if "916" in aid else ""),size,prod,"Builder's note: NixWoods product photo + drawn tubelight illustration (made in code), no AI recorded. The room scenes look like lifestyle renders — confirm the photo source before organic use","%s"%status,
      C+aid+".jpg", C+aid+".jpg (the image is its own cover)", "—" if status.startswith("DO NOT") else caps[key], note)
des = [("NW-CONTENT-TRADE-20261124-nixwoods-designers-aurora-light-the-art-4x5-v1",AUR,"Light the art. Not the room. Solid teak, warm 3000K, for designers who light the wall, not the ceiling. #nixwoods #interiordesignindia #architectsofindia #lightingdesign #walllight"),
       ("NW-CONTENT-TRADE-20261124-nixwoods-designers-compact-client-will-ask-4x5-v1","compact-wooden-wall-light","Your client will ask where it's from. Compact, solid Sheesham, made in Khatauli. #nixwoods #interiordesignindia #architectsofindia #lightingdesign #walllight"),
       ("NW-CONTENT-TRADE-20261124-nixwoods-designers-made-to-your-drawing-4x5-v1","(custom / trade)","Made to your drawing. Wall lights to your size, by hand in Khatauli. #nixwoods #interiordesignindia #architectsofindia #madetoorder #handmadeinindia"),
       ("NW-CONTENT-TRADE-20261124-nixwoods-designers-amberline-mirror-light-4x5-v1","amberline-27-inch-wooden-wall-light","The mirror light they'll mention. Amberline, 27 inch, real wood grain. #nixwoods #interiordesignindia #architectsofindia #lightingdesign #bathroomdesign"),
       ("NW-CONTENT-TRADE-20261123-nixwoods-designers-aurora-tear-sheet-4x5-v1",AUR,"Spec sheet: Aurora, solid teak linear wall light. Save it for your next project. #nixwoods #interiordesignindia #architectsofindia #lightingdesign #walllight"),
       ("NW-CONTENT-TRADE-20261123-nixwoods-designers-compact-tear-sheet-4x5-v1","compact-wooden-wall-light","Spec sheet: Compact, solid Sheesham wall light. Save it for your next project. #nixwoods #interiordesignindia #architectsofindia #lightingdesign #walllight"),
       ("NW-CONTENT-TRADE-20261123-nixwoods-designers-aurora-four-ways-4x5-v1",AUR,"Specify it four ways: 30 or 48 inch, down only or up and down. #nixwoods #interiordesignindia #architectsofindia #lightingdesign #walllight")]
for aid,prod,cap in des:
    sheet = "tear-sheet" in aid or "four-ways" in aid
    r(aid,"image (carousel slide)" if sheet else "image",("1080×1350 · 4:5"),prod,"Not recorded in v4 (product photos with type); check before posting","OWNER OK NEEDED",
      C+aid+".png", C+aid+".png (the image is its own cover)", cap,
      "Renamed today from NW-SOCIAL-IMG-… → the old v4 link no longer works; use this link. No price on screen."+(" Tear sheets state lumen/wattage, warranty (3 yrs wood · 1 yr LED) and fitting time — re-check against the product page before posting. Small text: carousel only." if sheet else ""))


P = "From the parallel video-studio session's v5 (8 Dec), carried over as written there. "
def pr(aid,typ,size,prod,src,status,link,cover,cap,notes): r(aid,typ,size,prod,src,status,link,cover,cap,P+notes)
for ratio,vid,cov,size in (("9x16","0b4f07a74c2b429cbf04e307f2f7d35f","https://drive.google.com/file/d/1zjXcOeTMQVZtcrzWo8tmmnBoWZigMCjZ/view","15 s · 1080×1920 · 9:16"),("4x5","9af94ff07afa4b51abd91c83746bdaf3","https://drive.google.com/file/d/163QDN-bQh91G0GbXgaDGfU5opfDnoeC7/view","15 s · 1080×1350 · 4:5")):
    pr(f"NW-ADS-VID-20261117-rubiks-cube-zero-buttons-{ratio}-v1","ad",size,"rubiks-cube-table-lamp-sheesham-wood","REAL footage (owner clips, hand-turn clips, photo shoot) + product sheet on screen; voiceover is AI text-to-speech (Kokoro). No AI shots.","AD ONLY (never posted)",V+vid+".mp4",cov,
       "This lamp has zero buttons. No remote, no app: you just turn the glass. Three hand-painted faces, solid sheesham. #nixwoods #rubikscubelamp #moodlighting #homedecorindia #handmadeinindia",
       "On screen: 'From ₹2,999' (checked 8 Dec) and '₹100 OFF PREPAID · FLY100' (FLY100 is active on 8 Dec). Music: original score; drums MuldjordKit by Lars Muldjord, CC BY 4.0 — credit required. Shopify filename is still NW-CONTENT-E5-20261117-rubiks-cube-zero-buttons-meta-ad-… (videos can't be renamed; the NW-ADS id is in the alt text).")
for ratio,vid,cov,size in (("9x16","44c3ae894c9f48debba1135c801b7faa","https://drive.google.com/file/d/1iczk8IDAIu4PdgkrfB5gNvtW93Ly1QKZ/view","15 s · 1080×1920 · 9:16"),("4x5","44331f69ac3b42538a3df0208856a970","https://drive.google.com/file/d/1-fYY81tsjRc5gA3BnXh3d_l-xP3nNQD0/view","15 s · 1080×1350 · 4:5")):
    pr(f"NW-ADS-VID-20261117-aurora-one-piece-of-teak-{ratio}-v1","ad",size,AUR,"REAL footage (owner clips IMG_8290/8291/8292, photo shoot); light-direction diagram drawn in code; voiceover is AI text-to-speech (Kokoro). No AI shots.","AD ONLY (never posted)",V+vid+".mp4",cov,
       "One piece of solid teak. No MDF, no veneer. Switch it on and the wall glows warm. Made by hand in India. #nixwoods #walllight #woodenwalllight #handmadeinindia #homedecorindia",
       "On screen: 'from ₹1,999' with ₹2,749 struck, 'DOWN ONLY from ₹1,999', 'UP & DOWN from ₹2,499', '3000K', 'FREE SHIPPING · PREPAID' — checked 8 Dec. Music: original score; drums MuldjordKit (Lars Muldjord), CC BY 4.0 — credit required.")
pr("NW-CONTENT-E2-20261120-nixwoods-made-slowly-atelier-v1","reel","24 s · 1080×1920 · 9:16","brand (several products)","REAL footage only (owner's 02-RAW-WORKSHOP clips); dust and light beam added in code. No AI shots.","OWNER OK NEEDED (never posted)",V+"30bd6b4ee03044c8a6ed17cf63ddbe84.mp4","https://drive.google.com/file/d/1jsxaHbu_iTXE4pLpcVwkPDtLZLjJqiqW/view",
   "Shavings, grain, brass and light. Every NixWoods piece is made slowly, by hand, in Khatauli. #nixwoods #handmadeinindia #craftsmanship #woodworking #woodenlighting",
   "No price on screen. Music: original score (VSCO 2 CE / VCSL samples, CC0 — no credit needed). Sound-on piece: keep the original audio.")
pr("NW-CONTENT-E2-20261120-aurora-atelier-v1","reel","20 s · 1080×1920 · 9:16",AUR,"REAL footage only (owner clips + photo shoot); an AI clip in the Drive folder was deliberately left out.","OWNER OK NEEDED (never posted)",V+"3f81f3a4c0ab4d809e39657f6da5fc0f.mp4","https://drive.google.com/file/d/1Meul867l0I69NjHu1VlYHW7LNYR07kFC/view",
   "Raw grain, first light, then the wall glows. Aurora, made by hand in Khatauli. #nixwoods #walllight #woodenwalllight #handmadeinindia #warmlight",
   "No price on screen. Owner to confirm: some shots show a darker-finish bar while the product page sells natural teak only — don't call those shots teak. Music: original score (CC0 samples).")
pr("NW-CONTENT-E5-20261124-aurora-showcase-v1","reel","24 s · 1080×1920 · 9:16",AUR,"REAL only (photo shoot + owner clips IMG_8290/8291/8292); camera moves on the photo done in edit. No AI shots.","OWNER OK NEEDED (never posted)",V+"485f252ac8504fd68d9ebdb1883764e2.mp4","https://drive.google.com/file/d/1GmXl7-p-oHTbQWpTExBb9d4N5byvjUc3/view",
   "Aurora: one solid teak bar, two warm lines of light, a hidden bracket. Down only, or up and down. #nixwoods #walllight #woodenwalllight #handmadeinindia #homedecorindia",
   "On screen: 'from ₹1,999', '30 or 48 inch', '3000K', 'down or up & down' — checked 8 Dec. Music: original piano score; piano = 'Salamander Grand Piano V3' by Alexander Holm, CC BY 3.0 — credit required in the caption or description.")

# ---------- this session's work ----------
new = [
 ("NW-CONTENT-E2-20261111-aurora-how-its-made-28s-v1","28 s",AUR,"REAL (own workshop footage, 61 clips; real workshop sound)","OWNER OK NEEDED",
  "2f280c6a6cc943d0afef7acab74ec56c","fea2f7d48ae849f9a4e53f08a8ce9695",
  "This light started as a plank of teak. Planed, cut, sanded, routed for the light, polished by hand, then switched on. #nixwoods #howitsmade #woodworking #handmadeinindia #walllight",
  "On screen: 'from ₹1,999', '₹2,749' struck through, '27% OFF', '30″ & 48″', 'Extra ₹100 off on prepaid · code FLY100' — all match today ("+D+"; FLY100 is ACTIVE, but its prepaid-only rule was not verifiable). Re-check the struck-through price before posting; if the sale ends this must be re-cut. Music: original score made for this reel (owned) — not yet listened to by a person. Similar 'plank to light' reels by another tab were posted 3 and 5 Dec: space this out."),
 ("NW-CONTENT-E4-20261111-aurora-satisfying-loop-8s-v1","8 s",AUR,"REAL (own workshop footage)","OWNER OK NEEDED",
  "b3e3113478a14b71b8ed3c1a89b8143f","7e8db90f47b84ee9a367c6169107fb78",
  "Sand, route, polish, glow. Eight seconds of a teak light being made. #nixwoods #satisfyingvideo #woodworking #handmadeinindia #woodenlighting",
  "No text and no price on screen. Seamless loop: don't trim. Real workshop sound only."),
 ("NW-CONTENT-E2-20261124-aurora-slow-light-cinematic-23s-v1","23 s",AUR,"REAL (own workshop + product footage)","OWNER OK NEEDED",
  "8f32e7a267204d6d9fbecb007b326348","115d52f57f704af98c0f8f4d8f88acde",
  "It begins with teak. Shaped by hand, left in the sun, until it holds light. #nixwoods #woodenlighting #handmadeinindia #slowliving #walllight",
  "On screen: 'from ₹1,999', '₹2,749' struck through, '30″ · 48″ · extra ₹100 off · FLY100' — match today ("+D+"). Re-check the struck-through price before posting. Music: original score (owned) — not yet listened to by a person."),
 ("NW-CONTENT-E4-20261125-aurora-warm-up-your-walls-12s-v3","12.4 s",AUR,"REAL (own footage of the installed Aurora; no AI)","OWNER OK NEEDED",
  "5fa86c9038554c3696cd5d1795b318e2","d7388f8ee27141f599c8814038bb1fa3",
  "Warm up your walls. Solid teak, light up and down, in 30 or 48 inch. #nixwoods #walllight #warmlighting #homedecorindia #handmadeinindia",
  "On screen: product card 'from ₹1,999' + 'Free shipping on prepaid orders', labels 'Solid Teak', 'Up + Down Glow', '30″ or 48″' — match today ("+D+"). Passed automated QA 21/21 (flicker, colour, nothing over the product, 4:5 crop). Music: original score (owned) — not yet listened to by a person."),
 ("NW-CONTENT-E2-20261126-aurora-we-turned-this-into-this-15s-v1","14.6 s",AUR,"REAL (raw teak, workshop steps, real switch-on; real workshop sound)","OWNER OK NEEDED",
  "fe014b049a2b4cf9aabb9f2274e3b79e","5dc4cfee4da24a8da29d0f737b5beafe",
  "We turned this raw teak into this. Cut, planed, routed, sanded by hand, LED fitted, switched on. #nixwoods #beforeandafter #woodworking #handmadeinindia #walllight",
  "On screen: 'Made by hand in Khatauli', 'from ₹1,999', '30″ · 48″ · Free shipping on prepaid orders' — match today ("+D+"). QA 17/17. Also the body for the AD ONLY hook variants (rows 60–67). Music: original score + real workshop sound — score not yet listened to by a person."),
 ("NW-CONTENT-E4-20261126-aurora-faceless-moody-11s-v1","11 s",AUR,"REAL (own footage, darker grade; no AI)","OWNER OK NEEDED",
  "fd855b8060dd4477894c26ad368b984e","9b8d14a151584adc9d573203dc9dd364",
  "Still using a tube light? Here's the upgrade. Solid teak, warm light up and down the wall. #nixwoods #walllight #moodylighting #homedecorindia #warmlighting",
  "On screen: 'Still using a tube light? Here's the upgrade.', end 'Aurora · solid teak wall light · from ₹1,999 · (nixwoods.com)' — matches today ("+D+"). QA 21/21 (light stays warm-white, grain visible). Music: original ambient score (owned) — not yet listened to by a person."),
]
for aid,dur,prod,src,status,v916,v45,cap,note in new:
    for ratio,vid,size in (("9x16",v916,f"{dur} · 1080×1920 · 9:16"),("4x5",v45,f"{dur} · 1080×1350 · 4:5")):
        r(f"{aid}-{ratio}","reel" if ratio=="9x16" else "reel (feed cut)",size,prod,src,status,V+vid+".mp4",C+f"{aid}-{ratio}-cover.jpg",cap if ratio=="9x16" else "Same as the 9:16 row above.",note if ratio=="9x16" else "Feed version of the row above; same checks.")
r("NW-CONTENT-E4-20261124-rosewood-pendant-one-line-of-light-18s-v2-9x16","reel","18 s · 1080×1920 · 9:16","handcrafted-wood-pendant-light-30-scandinavian-linear-design (rosewood 30″ linear pendant — confirm)","REAL (owner's own 7 clips of the pendant)","OWNER OK NEEDED",
  V+"85def51ebb6141e38a5776cbf1d02ae6.mp4", C+"NW-CONTENT-E4-20261124-rosewood-pendant-one-line-of-light-18s-v2-9x16-cover.jpg",
  "One line of light. A single line of warm, even light, hand-finished and set in solid rosewood. #nixwoods #pendantlight #woodenlight #diningroomlighting #warmlighting",
  "On screen: 'One Line of Light', 'Rosewood · LED pendant', 'DM TO ORDER'. No price. First cut by this tab on 11 Nov; rosewood revision by another tab on 24 Nov (this file). Music: original score per the decision log — check the audio of the revised file before posting. Three short rosewood pendant reels by another tab were posted 2 Dec.")
for ratio,vid,size in (("9x16","629e75a78d2d4ca88602115db60cb59a","15 s · 1080×1920 · 9:16"),("4x5","4fb99ed8eda14591b52686921af8ff6a","15 s · 1080×1350 · 4:5")):
    r(f"NW-ADS-VID-20261111-compact-wall-art-spotlight-15s-v1-{ratio}","ad",size,"compact-wooden-wall-light","MIXED: store product photos (source not recorded — may be renders) + one real pan clip","AD ONLY (owner OK needed before it runs)",
      V+vid+".mp4", C+f"NW-ADS-VID-20261111-compact-wall-art-spotlight-15s-v1-{ratio}-cover.jpg","—",
      "On screen: '₹4,999', '₹6,999' struck through, '28% OFF', '24″ & 40″', 'Remote dimmable', 'made by hand in Khatauli, UP', 'Extra ₹100 off on prepaid · code FLY100' — prices match today ("+D+"). Says 'Twin warm-white LED tubes' (product page: two LED strips). Never uploaded to the ad account. Music: original score (owned).")
hooks = [("v1-tube-light-upgrade","#50 'Still using a tube light? → Here's the upgrade.'","58424fd2a88a479f825cc13882d3c360","74a4a0efa2db434ba99bfc70ca555e3b"),
         ("v2-stop-buying","#2 'Stop buying wall lights → until you watch this.'","6bf349b1faab4740833bdab3941587cd","3ee87fd7c6a243c1b295c535b224e474"),
         ("v3-what-1999-gets-you","#15 'Here's what ₹1,999 → actually gets you ↓'","3751c4f7482c4efe8752e082f506735b","e35369a4727347ae9586fe5f003601fd"),
         ("v4-whats-inside","#30 'What's actually inside → a NixWoods wall light?'","ab6f9734860f45a8ae503f03d0bef5cb","3f6eb947882a4ff79e592360edea71f3")]
for slug,hook,v916,v45 in hooks:
    for ratio,vid,size in (("9x16",v916,"14.6 s · 1080×1920 · 9:16"),("4x5",v45,"14.6 s · 1080×1350 · 4:5")):
        aid=f"NW-ADS-VID-20261126-aurora-hook-{slug}-15s-v1-{ratio}"
        r(aid,"ad (hook A/B variant)",size,AUR,"REAL (own footage)","AD ONLY",V+vid+".mp4",C+aid+"-cover.jpg","—",
          f"Hook {hook} on the body of row 53. For a Meta hook test with row 46: one broad ad set, keep the winner by 3-second view rate and CTR. "+("Hook shows '₹1,999' — matches today ("+D+"). " if "1999" in slug else "")+"End card 'from ₹1,999' matches. QA 16/16. Not uploaded to the ad account yet.")
dnp = [
 ("NW-CONTENT-E4-20261111-rubiks-cube-turn-it-change-the-mood-v1","reel","15 s · 1080×1920 · 9:16","rubiks-cube-table-lamp-sheesham-wood","REAL (owner's lamp video)","DO NOT POST (superseded by rows 1 and 3, both already posted)",REPO+"projects/rubiks-cube-lamp-reel/renders/rubiks-cube-lamp_reel.mp4","Same idea as the posted reels. Shows 'Code FLY100 · ₹100 off prepaid'."),
 ("NW-CONTENT-E1-20261111-wall-lights-your-wall-at-8pm-v1","reel","16 s · 1080×1920 · 9:16","collection: wooden-wall-lights","MIXED: AI (Veo) room clips for bedroom / living room / hallway / dining + store product montage","DO NOT POST (out-of-date claim + AI rooms)",REPO+"projects/wall-lights-viral-reel/renders/wall-lights_reel.mp4","End card says '13 designs · from ₹1,599' — no longer true (Amberline is ₹1,499, "+D+")."),
 ("NW-ADS-VID-20261111-aurora-pov-tube-light-swap-17s-v1-9x16","ad","17 s · 1080×1920 · 9:16",AUR,"MIXED: real Aurora clips + store renders for 4 room uses","DO NOT POST (superseded by rows 7–8, Aurora 7 pm v3)",REPO+"projects/aurora-wall-light-ad/renders/aurora-wall-light_ad_9x16.mp4","Same tube-light idea, weaker execution. Shows ₹1,999/₹2,499, ₹2,749 struck, 27% OFF, FLY100."),
 ("NW-ADS-VID-20261111-aurora-pov-tube-light-swap-17s-v1-4x5","ad","17 s · 1080×1350 · 4:5",AUR,"MIXED (as above)","DO NOT POST (superseded by rows 7–8)",REPO+"projects/aurora-wall-light-ad/renders/aurora-wall-light_ad_4x5.mp4","4:5 cut of the row above."),
 ("NW-ADS-VID-20261111-aurora-raw-teak-to-light-15s-v1-9x16","ad","15 s · 1080×1920 · 9:16",AUR,"REAL (own workshop footage)","DO NOT POST (superseded by rows 53–54, 'We turned this into this')",REPO+"projects/aurora-making-reel/renders/aurora_raw-teak-to-light_ad_15s_9x16.mp4","Same raw-teak-to-light idea; the newer cut is flicker-checked and has a stronger hook."),
 ("NW-ADS-VID-20261111-aurora-raw-teak-to-light-15s-v1-4x5","ad","15 s · 1080×1350 · 4:5",AUR,"REAL","DO NOT POST (superseded by rows 53–54)",REPO+"projects/aurora-making-reel/renders/aurora_raw-teak-to-light_ad_15s_4x5.mp4","4:5 cut of the row above."),
]
for aid,typ,size,prod,src,status,path,note in dnp:
    r(aid,typ,size,prod,src,status,"Not uploaded on purpose (DO NOT POST). Master: "+path,"—","—",note)

def cell(s, link=False):
    s = str(s)
    if link and s.startswith("http"):
        u = s.split(" ")[0]; rest = s[len(u):]
        return f'<a href="{html.escape(u)}">{html.escape(u)}</a>{html.escape(rest)}'
    return html.escape(s)
hdr = ["#","Asset id","Type","Length / size · ratio","Product (Shopify handle)","Real / AI","Status","Full-res file","Cover","Caption (no price, ≤5 hashtags)","Notes"]
trs = []
for i,x in enumerate(rows,1):
    tds = [str(i),x["aid"],x["typ"],x["size"],x["prod"],x["src"],x["status"]]
    t = "".join(f"<td>{cell(v)}</td>" for v in tds) + f"<td>{cell(x['link'],True)}</td><td>{cell(x['cover'],True)}</td><td>{cell(x['cap'])}</td><td>{cell(x['notes'])}</td>"
    trs.append(f"<tr>{t}</tr>")
from collections import Counter
cnt = Counter(("DO NOT POST" if x["status"].startswith("DO NOT") else "AD ONLY" if x["status"].startswith("AD ONLY") else "APPROVED" if x["status"].startswith("APPROVED") else "OWNER OK NEEDED") for x in rows)
summary = ", ".join(f"{k}: {v}" for k,v in sorted(cnt.items()))
doc = f"""<html><head><meta charset="utf-8"></head><body>
<h1>Video studio → Social handoff (READ FIRST): v6, current</h1>
<p>Written by the video-studio Claude session on 8 Dec 2026. Replaces both v5 docs: two video-studio sessions each wrote a v5 today, and this v6 merges them into one list. It covers everything this tab has made for NixWoods: the v3/v4 work (rows 1–37, re-checked today), the parallel session's 17–24 Nov pieces (rows 38–44), and this session's 11–26 Nov OpenMontage work (rows 45–73). One row per file. {len(rows)} rows: {summary}.</p>
<h2>What changed since v4</h2>
<ul>
<li><b>Already posted on Instagram:</b> row 1 (Rubik's “One Turn” v2, 24 Nov), row 3 (“Just turn it”, 5 Dec), rows 4–5 (install guides, 19 Nov). Another 15 s “One turn” reel went up 8 Dec. Facebook, Pinterest, X and YouTube were not checked.</li>
<li><b>Price changed:</b> Amberline is now ₹1,499 on the live page. Rows 17–20 and 28 still show ₹1,199, so they are DO NOT POST until rebuilt.</li>
<li><b>Superseded, marked DO NOT POST:</b> row 2 (older Rubik's cut), rows 68–73 (older cuts of ideas that have a better version in this doc).</li>
<li><b>Renamed for tracking:</b> the seven designer stills (rows 31–37) are now NW-CONTENT-TRADE-… in Shopify; their old v4 links stop working, so use the links here. The eight designer reels (rows 9–16) keep their links; Shopify does not allow renaming video files, so the NW-CONTENT-TRADE-… name is in their alt text and in this doc. The two install guides (rows 4–5) keep their NX-… names because they are embedded on the live install page.</li>
<li><b>New uploads:</b> every file from this session's work (rows 45–67) is now in Shopify Files at full resolution, with a cover for every video. The v4 videos also got covers today. Rows 38–44 keep the parallel session's links (covers in Drive).</li>
<li><b>Ignore</b> five FAILED Shopify file records from a 24 Nov upload attempt (…-one-piece-of-teak-meta-ad-916/45-v1, …-made-slowly-atelier-v1, …-aurora-atelier-v1, …-aurora-showcase-v1 without a ratio suffix). The working files are the ones linked here.</li>
</ul>
<h2>Status meanings</h2>
<ul>
<li><b>APPROVED</b>: owner approved for organic (or it is already live). Check the notes before re-posting.</li>
<li><b>OWNER OK NEEDED</b>: finished and checked, not yet approved. Add to 40-Content/APPROVAL-QUEUE.md and ask the owner.</li>
<li><b>AD ONLY</b>: made for paid ads or A/B tests. Don't post organically.</li>
<li><b>DO NOT POST</b>: superseded, out of date, or not social content.</li>
</ul>
<h2>Rules for every row</h2>
<ul>
<li>Prices and numbers on screen were checked against the live product pages on 8 Dec 2026. Check again before posting anything that shows a struck-through price or “% OFF”; sales change.</li>
<li>Shipping wording is exactly “Free shipping on prepaid orders”. Never promise a delivery or dispatch time.</li>
<li>Amberline: say “real wood grain”, never “solid wood / not MDF”.</li>
<li>Don't add claims that aren't on the product page. Don't trim loop endings. Don't swap the on-screen text.</li>
<li>Music: rows 38–44 list their own licences (some CC BY: credit required). Rows 45–67 use original scores made for each video (owned, no licence needed), but no person has listened to them yet. Listen before posting. Row 1 uses Mixkit “Vastness” (free licence, credit in caption).</li>
<li>NixWoods only. Never post assets for other businesses on NixWoods channels.</li>
</ul>
<h2>Assets</h2>
<table border="1" cellpadding="4"><tr>{''.join(f'<th>{h}</th>' for h in hdr)}</tr>
{''.join(trs)}
</table>
<p>HANDOFF | Claude Code (video studio) | 2026-12-08 | v6 (merges both v5 docs): {len(rows)} rows ({summary}) | uploaded 46 new files + 13 covers to Shopify Files; renamed 7 designer stills | social tab: add the OWNER OK NEEDED rows to APPROVAL-QUEUE with the captions here</p>
</body></html>"""
open("/tmp/claude-0/s/554726384960/scratchpad/doc/v6.html","w").write(doc)
json.dump(rows, open("/tmp/claude-0/s/554726384960/scratchpad/doc/rows6.json","w"), indent=1, ensure_ascii=False)
print(len(rows), summary)

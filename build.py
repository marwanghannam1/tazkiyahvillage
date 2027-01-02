# -*- coding: utf-8 -*-
"""tazkiyahvillage.com: run `python build.py` to write the finished website into docs/ (GitHub Pages serves docs/).
Badge names, ayahs and "5 ways" come from the friendofallah.com copy in ../friendofallah-site, so both sites say the same.
To add someone to the Achievers page: add an entry to achievers.json, photo (optional) in photos/, then build and push.
  {"name": "First name", "badge": "<badge id, see docs/js/names.js>", "date": "2027-01-04", "photo": "file.webp", "words": "optional quote"}
The Global page reads global.json: the countries by region, those still waiting for a first person, and the date they were counted.
"""
from urllib.parse import quote
import json, re, math, random, shutil, hashlib, html, datetime, pathlib, certificate
R = pathlib.Path(__file__).parent; FOA = R.parent / "friendofallah-site"; OUT = R / "docs"
SITE = "https://tazkiyahvillage.com"; FURL = "https://friendofallah.com"
SOCIAL = {"Instagram": "https://www.instagram.com/tazkiyahvillage/", "Facebook": "https://www.facebook.com/tazkiyahvillage"}                       # paste the page addresses here; links appear in the footer
e = lambda s: html.escape(str(s), quote=True)

# ---------- badge data ----------
def grab(f, n):
    t = (FOA / f).read_text(encoding="utf8"); k = "window." + n + "="
    return json.JSONDecoder().raw_decode(t[t.index(k) + len(k):])[0]
B, I, WAYS, SHEETS = grab("badges.html", "BADGES"), grab("inspiration.html", "INSP"), grab("inspiration.html", "INSP_WAYS"), grab("inspiration.html", "INSP_PL")
def nopink(c):   # this site uses purple instead of pink: move pink enamel to violet
    m = re.match(r"hsl\((\d+),(.*)", c); h = int(m[1])
    return f"hsl({258 + round((h - 305) * 32 / 47)},{m[2]}" if 305 <= h <= 352 else c
N = []
for b, i in zip(B, I):
    assert b["p"] == i["p"]
    N.append(dict(id=i["id"], ar=b["ar"], tr=b["tr"], en=b["en"], s=b["s"], g=b["g"], c=[nopink(x) for x in b["c"]],
                  say=(b["pos"] or b["ln"]).strip(), e=i["e"], ea=i["ea"], r=i["r"], p=b["p"], w=i["nk"], rt=i.get("rt", ""), how=i["how"]))
BY = {n["id"]: n for n in N}
assert len(BY) == len(N) == 148 and all(n["say"] for n in N)
STAGES = [("steps", "The 3 simple steps", "Five Names to live with every hour and every day. A good place to start."),
          ("body", "Body", "Purify each part of the body by reflecting a Name of Allah through it."),
          ("mind", "Mind", "Clear the mind of harmful thoughts and fill it with the Names of Allah."),
          ("heart", "Heart", "Build the qualities of the heart that the Names of Allah call us to."),
          ("nafs", "Nafs", "Bring every desire of the self into the presence of the Names of Allah."),
          ("khalwa", "In-person gathering", "Names to carry into time set aside for Allah alone."),
          ("beyond", "A journey to truly love Allah", "Generosity, purpose, love and connection, and more Names from the Qur'an and Sunnah.")]
# Essential Names of Allah on /badges: (badge id, the major sin it guards against). These badges also appear in their own sections, so the page shows them twice.
STARTER = [("the-private-parts-al-hafiz", "Unlawful sexual relations"), ("the-stomach-at-tayyib", "Alcohol, drugs and unlawful food"), ("the-tongue-al-aqq", "Lying and writing lies"),
           ("the-tongue-ash-shah-d", "Giving false witness"), ("the-tongue-al-al-m-2", "Lying about Allah, His prophets or angels"), ("the-tongue-as-sitt-r", "Slander and backbiting"),
           ("the-ears-al-hakam", "Listening to backbiting"), ("the-tongue-al-qawiyy", "Swearing a false oath"), ("the-tongue-an-n-fi", "Carrying tales between people, and stealing"),
           ("the-ears-al-wakil", "Eavesdropping"), ("the-tongue-al-malik", "Making false promises"),
           ("the-feet-al-jalil", "Being alone with, or touching, a non-mahram")]
EV = json.loads((R / "evidence.json").read_text(encoding="utf8"))   # Quran 4:31 and the evidences for each starter Name: [source, Arabic, English, note]
SIN = dict(STARTER); assert len(SIN) == len(STARTER) and set(SIN) == set(EV["ev"]) and set(SIN) <= set(BY)
MAJOR = f'<figure class="ayah"><p lang="ar" dir="rtl">{EV["ayah"][1]}</p><blockquote>{e(EV["ayah"][2])}</blockquote><figcaption>{EV["ayah"][0]}</figcaption></figure>'
YOUR = {"body": ", your actions", "mind": ", your thoughts", "heart": ", your character", "nafs": ", your emotions"}   # shown on the home page

# ---------- drawing ----------
def star(R_, r):
    return " ".join(f"{130 + (r if i % 2 else R_) * math.cos(math.pi / 8 * i - math.pi / 2):.1f},{130 + (r if i % 2 else R_) * math.sin(math.pi / 8 * i - math.pi / 2):.1f}" for i in range(16))
DEFS = ('<svg width="0" height="0" class="defs" aria-hidden="true"><defs>'
  '<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff3c4"/><stop offset=".35" stop-color="#e9bf62"/><stop offset=".6" stop-color="#b9822f"/><stop offset=".85" stop-color="#f1d184"/><stop offset="1" stop-color="#9b6a24"/></linearGradient>'
  '<pattern id="girih" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M10 0L13 7L20 10L13 13L10 20L7 13L0 10L7 7Z" fill="none" stroke="rgba(244,213,141,.14)"/></pattern>'
  f'<polygon id="so" points="{star(124, 104)}"/><polygon id="si" points="{star(114, 96)}"/></defs></svg>')
_u = [0]
def badge(n):
    _u[0] += 1; u = f"e{_u[0]}"; L = len(re.sub("[\u064b-\u065f\u0670\u06e1]", "", n["ar"])); T = len(n["tr"])
    a = 44 if L <= 7 else 38 if L <= 9 else 31 if L <= 12 else 25 if L <= 16 else 19
    t = 18 if T <= 11 else 15 if T <= 15 else 12.5 if T <= 20 else 10.5
    return (f'<svg class="star" viewBox="0 0 260 260" aria-hidden="true"><radialGradient id="{u}" cx="45%" cy="35%"><stop offset="0" stop-color="{n["c"][0]}"/><stop offset="1" stop-color="{n["c"][1]}"/></radialGradient>'
      f'<use href="#so" fill="url(#gold)"/><use href="#si" fill="url(#{u})"/><use href="#si" fill="url(#girih)"/><circle cx="130" cy="130" r="76" fill="none" stroke="url(#gold)" stroke-width="2.5"/><circle cx="130" cy="130" r="70" fill="rgba(0,0,0,.25)"/>'
      f'<text x="130" y="129" class="sa" font-size="{a}" fill="url(#gold)">{e(n["ar"])}</text><text x="130" y="178" class="st" font-size="{t}">{e(n["tr"])}</text></svg>')
def brush(seed, w=600, h=100, rag=30):   # a paint stroke with bristle-thin ragged ends, used as a CSS mask
    q = random.Random(seed); rows = 44; rh = h / rows; d = []; l = r = .5
    for k in range(rows):
        y = k * rh; edge = abs(k / (rows - 1) - .5) * 2
        l = min(1, max(0, l + q.uniform(-.34, .34))); r = min(1, max(0, r + q.uniform(-.34, .34)))
        x0 = l * rag + edge ** 5 * 26; x1 = w - r * rag - edge ** 5 * 34; m = y + rh / 2; bow = q.uniform(-1, 1)
        d.append(f"M{x0:.1f} {m:.1f}L{x0 + 26:.1f} {y - .5:.1f}Q{w/2} {y - .5 + bow:.1f} {x1 - 26:.1f} {y - .5:.1f}L{x1:.1f} {m:.1f}L{x1 - 26:.1f} {y + rh + .5:.1f}Q{w/2} {y + rh + .5 + bow:.1f} {x0 + 26:.1f} {y + rh + .5:.1f}z")
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -2 {w} {h + 4}" preserveAspectRatio="none"><path d="{"".join(d)}"/></svg>'
DOME = ('<svg class="dome" viewBox="0 0 120 84" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">'
  '<path d="M64 3a7 7 0 1 0 4 11a8 8 0 0 1-4-11z" fill="currentColor" stroke="none"/><path d="M60 20v7M60 27c5 13 31 17 31 38v14M60 27c-5 13-31 17-31 38v14M10 79V62l9-9 6 6M110 79V62l-9-9-6 6"/></svg>')
ORN = '<div class="orn" aria-hidden="true"><i></i><svg viewBox="0 0 48 48" width="40" height="40" fill="none" stroke="currentColor" stroke-width="2"><path d="M24 3l6 9 11-5-5 11 9 6-9 6 5 11-11-5-6 9-6-9-11 5 5-11-9-6 9-6-5-11 11 5z"/><path d="M24 13l11 11-11 11-11-11zM16.200 16.200h15.600v15.600H16.200z"/></svg><i></i></div>'
IC = {"globe": '<circle cx="12" cy="12" r="9.500"/><path d="M2.500 12h19M12 2.500c3 2.600 4.300 5.900 4.300 9.500S15 18.900 12 21.500C9 18.900 7.700 15.600 7.700 12S9 5.100 12 2.500z"/>', "fill": '<circle cx="12" cy="12" r="9.500"/><path d="M2.800 14h18.400A9.500 9.500 0 0 1 2.800 14z" fill="currentColor"/>',
  "home": '<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/>', "badge": '<path d="M12 2l2.700 3.500 4.400-.6-.6 4.400L22 12l-3.500 2.700.6 4.400-4.400-.6L12 22l-2.700-3.500-4.400.6.6-4.400L2 12l3.500-2.700-.6-4.400 4.400.6z"/>',
  "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M19 5l-2 2M7 17l-2 2"/>', "share": '<path d="M13.500 5.200v4C7 9.800 3.600 13.500 2.500 19c2.700-3.500 6-5 11-5v4.300l8-6.600z"/>', "people": '<circle cx="9" cy="8" r="3.500"/><path d="M2.500 20c0-4 3-6.500 6.500-6.500s6.500 2.500 6.500 6.500M16 5a3.500 3.500 0 0 1 0 6.500M18 14c2.300.8 3.700 3 3.700 6"/>',
  "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 2v5M16 2v5"/>', "clock": '<circle cx="12" cy="12" r="9.500"/><path d="M12 6v6l4 3"/>', "pin": '<path d="M12 22s7-7.500 7-12.500a7 7 0 0 0-14 0C5 14.500 12 22 12 22z"/><circle cx="12" cy="9.500" r="2.500"/>'}
icon = lambda k, z=24: f'<svg viewBox="0 0 24 24" width="{z}" height="{z}" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round">{IC[k]}</svg>'

# ---------- page shell ----------
NAV = [("/", "Home", "home"), ("/badges", "Badges", "badge"), ("/challenge", "Challenge", "fill"), ("/inspiration", "Inspiration", "sun"), ("/global", "Global", "globe"), ("/about", "About", "people"), ("/achievers", "Share", "share")]
VER = {}
def page(path, title, desc, body, scripts=(), cls="", bg=""):   # bg: the page's own scenery, static/img/<bg>-tall/-wide
    url = SITE + ("" if path == "/" else path); nav = "".join(f'<a href="{h}"{" aria-current=page" if h == path else ""}>{icon(k, 22)}<span>{l}</span></a>' for h, l, k in NAV)
    soc = "".join(f'<a href="{e(u)}" rel="noopener">{n}</a>' for n, u in SOCIAL.items() if u)
    s = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/img/og.jpg"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#5a2487"><link rel="icon" href="/img/icon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Kaushan+Script&family=Source+Serif+4:ital,opsz,wght@0,8..60,400..700;1,8..60,400..600&display=swap">
<link rel="stylesheet" href="/css/site.css?v={VER['css/site.css']}"></head>
<body class="{cls}"><a class="skip" href="#main">Skip to content</a>{DEFS}
<header class="top"><a class="brand" href="/">{DOME}<span>Tazkiyah Village</span></a><nav class="nav" aria-label="Main">{nav}</nav></header>
{scene(bg) if bg else ""}<main id="main">{body}</main>
<footer class="foot"><div class="wrap"><p class="script">Tazkiyah Village</p>
<p>{soc}</p></div></footer>
{"".join(f'<script src="/js/{x}?v={VER["js/" + x]}" defer></script>' for x in scripts)}</body></html>'''
    (OUT / ("index.html" if path == "/" else path[1:] + ".html")).write_text(s, encoding="utf8", newline="\n")

def scene(k):
    return f'<picture class="bg" aria-hidden="true"><source media="(min-width: 48rem)" srcset="/img/{k}-wide.webp"><img src="/img/{k}-tall.webp" alt="" fetchpriority="high"></picture>'
def pic(alt=""):
    return f'<picture class="scene"><source media="(min-width: 48rem)" srcset="/img/valley-wide-1600.webp 1600w, /img/valley-wide-2400.webp 2400w" sizes="100vw"><img src="/img/valley-tall-900.webp" srcset="/img/valley-tall-600.webp 600w, /img/valley-tall-900.webp 900w" sizes="100vw" width="900" height="1350" alt="{alt}" fetchpriority="high"></picture>'
def head(h1, p): return f'<section class="phead"><div class="wrap"><h1>{h1}</h1><p>{p}</p></div></section>'

# ---------- pages ----------
def home():
    f = lambda t, s=None: next(n for n in N if n["tr"] == t and (s is None or n["s"] == s))
    row = [f("As-Samad"), f("Al-Wadud"), f("Ar-Rahman"), f("An-Nur"), f("As-Salam")]
    ex = f("As-Sittīr"); cnt = lambda k: sum(n["s"] == k for n in N)
    face = {"steps": f("Ar-Raqib"), "body": f("Al-Basit"), "mind": f("Al-Quddus"), "heart": f("Ash-Shakur"), "nafs": f("Al-Hakim"), "khalwa": f("Al-Qarib"), "beyond": f("Al-Jamil")}
    steps = [("Choose one badge", 'Pick a Name of Allah that speaks to something you want to change, or go to the <a href="/inspiration">inspiration page</a> to select a Name at random. The 3 simple steps are a good place to start.'),
             ("Choose your activity", "Select the specific activity you will be doing to reflect that Name of Allah."),
             ("Select the number of days", 'Select how many days you can do it consistently. Then go to the <a href="/challenge">challenge page</a> every day until you have completed the task.'),
             ("Print off or take a photo of your phone", "Take a photo holding up the poster or holding your phone with an image of the badge. By sharing, you will inspire members of the Tazkiyah Village."),
             ("Share with the village", 'Inspire others by sharing what you have achieved, and use this as motivation to keep progressing on your journey. Send us your photo from the <a href="/achievers#share">Share page</a>.')]
    start = [n for n in N if n["s"] == "steps"]
    body = f'''<section class="hero">{pic("A purple prayer mat, prayer beads and a book on a rock above a green river valley at sunrise")}
<div class="lock"><div class="rule">{DOME}</div><p class="who">Tazkiyah Village</p>
<h1><span class="names">Names of Allah</span> <span class="script">Badges</span><svg class="swash" viewBox="0 0 600 50" aria-hidden="true" preserveAspectRatio="none"><path d="M8 46C120 8 420-8 594 34 420 6 130 18 8 46z"/></svg></h1><p class="all-of">Collect them all!</p>{ORN}
<p class="tag">One small act repeated each day, until a Name of Allah is reflected in your life</p>
<div class="btns"><a class="btn" href="/badges">See all the badges</a><a class="btn light" href="/inspiration">Get inspired today</a></div></div>
<div class="row" aria-hidden="true">{"".join(badge(n) for n in row)}</div></section>

<section class="sec"><div class="wrap two flip"><figure class="ayah"><p lang="ar" dir="rtl">وَإِذْ قَالَ رَبُّكَ لِلْمَلَٰٓئِكَةِ إِنِّى جَاعِلٌ فِى ٱلْأَرْضِ خَلِيفَةً</p><blockquote>And when your Lord said to the angels, “Indeed, I will make upon the earth a khalifah.”</blockquote><figcaption>Surah Al-Baqarah 2:30</figcaption></figure>
<div><h2>What is the village?</h2>
<p class="lead">When Allah announced our creation to the angels, the ayah says that Allah is creating a Khalifah.</p>
<p>A khalifah is a representative of Allah and the way we fulfill this mission is by reflecting Allah’s attributes. Allah is All-Merciful so we have mercy with our family. Allah is The Absolute Truth, Al-Haqq, so we never tell a lie.</p>
<p>We know that it is hard to do this alone, which is why we have created a village. Tazkiyah Village is a community that comes together to work on developing ourselves and to support one another in between.</p></div></div></section>

<section class="sec tint"><div class="wrap two right"><div class="big">{badge(ex)}</div><div><h2>What does a badge mean?</h2>
<p class="lead">Each badge stands for one of Allah’s Names, and for one simple way to reflect it in how you speak, think and treat people.</p>
<p>Take this one. {e(ex["tr"])} is {e(ex["en"])}: Allah covers our faults.</p>
<p>To earn it, you choose 3, 7, 14, 21 or 30 days and spend them covering the faults of others. No backbiting, not even a hint.</p>
<p class="say">“{e(ex["say"])}”</p><p>By the end, the badge is a reminder of something that has truly changed in you.</p>
<p><a class="more" href="/inspiration#{ex["id"]}">Read more about {e(ex["tr"])}</a></p></div></div></section>

<section class="sec"><div class="wrap"><h2 class="mid">How the village helps you collect them</h2>
<ol class="steps">{"".join(f'<li><div class="band"><b>{a}</b></div><p>{b}</p></li>' for a, b in steps)}</ol></div></section>

<section class="sec tint"><div class="wrap"><h2 class="mid">{len(N)} badges, for every part of you</h2>
<ul class="paths">{"".join(f'<li><a href="/badges#{k}">{badge(face[k])}<span><b>{t}{YOUR.get(k, "")}</b><small>{cnt(k)} badges</small></span></a></li>' for k, t, _ in STAGES)}</ul></div></section>

<section class="sec"><div class="wrap"><h2 class="mid">Start with one of these</h2><p class="mid sub">Five Names to live with every hour and every day.</p>
<ul class="bgrid five">{"".join(f'<li><a class="open" href="/inspiration#{n["id"]}">{badge(n)}<b>{e(n["en"])}</b><small>{e(n["say"])}</small></a></li>' for n in start)}</ul></div></section>'''
    page("/", "Names of Allah Badges: collect them all! · Tazkiyah Village", "A community that helps you reflect the Names of Allah in your life. Repeat one small act each day, earn its badge, then choose the next.", body, cls="home")

def badges():
    chips = "".join(f'<a href="#{k}">{t}</a>' for k, t, _ in [STAGES[0], ("starter", "Essential Names of Allah", ""), *STAGES[1:]]); secs = ""
    def item(n, sin=""): return f'<li data-id="{n["id"]}" data-q="{e((n["tr"] + " " + n["en"] + " " + n["say"] + (" essential " + sin if sin else "")).lower())}"><a class="open" href="/inspiration#{n["id"]}" aria-label="{e(n["tr"])}, {e(n["en"])}: open this Name">{badge(n)}<b>{e(n["en"])}</b><small>{e(n["say"])}</small></a>{f'<p class="vs"><span>Guards against</span> {e(sin)}</p>' if sin else ""}<button class="earn" type="button" aria-pressed="false">I\'ve earned this</button><a class="print" href="{n["p"]}" target="_blank" rel="noopener" aria-label="Print the {e(n["tr"])} poster (PDF)">Print poster</a></li>'
    for k, t, d in STAGES:
        groups = list(dict.fromkeys(n["g"] for n in N if n["s"] == k)); inner = ""
        for g in groups:
            li = "".join(item(n) for n in N if n["s"] == k and n["g"] == g)
            inner += f'<div class="grp">{f"<h3>{e(g)}</h3>" if len(groups) > 1 else ""}<ul class="bgrid">{li}</ul></div>'
        secs += f'<section class="stage" id="{k}"><div class="wrap"><h2>{t}</h2><p class="sub">{d}</p>{inner}</div></section>'
        if k == "steps": secs += f'<section class="stage" id="starter"><div class="wrap"><h2>Essential Names of Allah</h2>{MAJOR}<p class="sub">Allah promises that if we avoid the major sins, He will forgive our lesser ones. These Names are essential because going against them means falling into a major sin. Tap a Name to read the evidences.</p><div class="grp"><ul class="bgrid">{"".join(item(BY[i], x) for i, x in STARTER)}</ul></div></div></section>'
    page("/badges", "All the badges · Tazkiyah Village", f"All {len(N)} badges of the Names of Allah. Tap a badge to read about the Name, print its poster and mark it as earned.",
      head("The badges", "Practise a badge for 3, 7, 14, 21 or 30 days: you choose. Tap any badge to read about that Name.") +
      f'''<div class="tools wrap"><p class="prog" aria-live="polite"><b id="n">0</b> of {len(N)} earned<span class="bar"><i id="bar"></i></span></p>
<button class="btn won-go" id="won-b" type="button" aria-expanded="false" aria-controls="won">See the badges I’ve achieved</button>
<div id="won" hidden><p id="won-0">No badges yet. Finish a <a href="/challenge">challenge</a>, or tap “I’ve earned this” under a badge below.</p><ul id="won-ul"></ul></div>
<p class="note">Your earned badges are remembered on this phone or computer only.</p>
<label class="find"><span>Find a badge</span><input id="q" type="search" placeholder="Try patience, Al-Karim or tongue" autocomplete="off"></label>
<nav class="chips" aria-label="Badge sections">{chips}</nav><p id="none" hidden>No badge matches that. Try a shorter word, or clear the box to see them all.</p></div>{secs}''', ["badges.js"], bg="lavender")

PROG = "/downloads/Tazkiyah-Village-Full-Programme.pdf"   # made by brand_pdf.py
def allnames():   # every Name, by stage and then by section of the tazkiyah journey, as on friendofallah.com
    out = ""
    for k, t, _ in STAGES:
        ns = [(i, n) for i, n in enumerate(N) if n["s"] == k]; out += f"<h3>{t}</h3>"
        for g in dict.fromkeys(n["g"] for _, n in ns):
            out += f"<h4>{e(g)}</h4><p>" + "".join(f'<button type="button" data-i="{i}">{e(n["tr"])}<small>{e(n["en"])}</small></button>' for i, n in ns if n["g"] == g) + "</p>"
    return out
def inspiration():
    page("/inspiration", "Inspiration: a Name of Allah to live with today · Tazkiyah Village", "Tap for a new Name of Allah: its badge, an ayah or hadith, five ways to reflect it today, exactly what to do, and the full programme to download.",
      f'''<section class="insp"><div class="wrap narrow"><h1 class="sr">Inspiration: a Name of Allah to live with today</h1><noscript>Please turn on JavaScript to see the Names.</noscript>
<div id="page" hidden><article id="card" aria-live="polite">
<button class="btn go" id="go" type="button">Click for a New Name of Allah</button>
<div class="big" id="big"></div><h2 id="tr"></h2><p class="en" id="en-t"></p><p class="say" id="say"></p>
<div class="refl"><button class="tick" id="tick" type="button" role="checkbox" aria-checked="false" aria-label="I reflected this Name for a day">✓</button><span>Reflected for a day</span><button class="count" id="count-b" type="button" aria-label="See the Names you have reflected"><b id="count">0</b>/{len(N)}</button></div>
<a class="btn mine-go" id="fill" href="/challenge">Make this my challenge</a>
<div class="rest"><figure class="ayah" id="ayah"><p id="ayah-ar" lang="ar" dir="rtl"></p><blockquote id="ayah-en"></blockquote><figcaption id="ayah-r"></figcaption></figure>
<section id="major" hidden><h3>Why this Name is essential</h3><p id="major-p"></p>{MAJOR}<h4>The evidences</h4><div id="ev"></div></section>
<section id="ways-box"><h3 id="ways-h"></h3><ol class="ways" id="ways"></ol></section>
<section id="sheets"><h3>The full tazkiyah transformation programme</h3><p class="lead">If you want to become a Friend of Allah, you need to complete each task for <b>30 days</b>, for proper transformation. The items below are part of this programme. You can download the full programme using the PDF link below.</p><a class="btn" id="prog" href="{PROG}" target="_blank" rel="noopener">Download the full programme (PDF)</a><div id="tasks"></div></section>
<div class="btns"><a class="btn" id="print" href="#" target="_blank" rel="noopener">Print the badge poster (PDF)</a><button class="btn light" id="share" type="button">Copy a link to this Name</button></div>
<h3 id="root-t" hidden>The Quran and this Name of Allah</h3>
<section class="root" id="root" hidden><h3 id="root-h"></h3><div id="root-b"></div></section></div></article>
<section class="browse"><h2>Browse all {len(N)} Names, by stage</h2><p>See every Name in the order of the tazkiyah journey, from the 3 simple steps to the body, mind, heart and nafs. Tap a Name to open it.</p>
<button class="btn" id="names-b" type="button" aria-expanded="false" aria-controls="names">Show all the Names</button><div class="all" id="names" hidden>{allnames()}</div></section>
</div>
<section id="list" hidden><button class="btn light back" type="button">Back to Inspiration</button><h2 id="list-h" tabindex="-1">Names you have reflected</h2><p><b id="list-n">0</b> of {len(N)} Names reflected for a day. Your ticks are remembered on this phone or computer only.</p>
<p id="list-0" hidden>You haven't ticked any Names yet. Go back and tick the box above a Name once you have reflected it for a day.</p><ul id="list-ul"></ul></section></div></section>''', ["common.js", "names.js", "sheets.js", "inspiration.js"], bg="clouds")

def mybadge():
    lands = "".join(f'<option value="{k}">{e(n)}</option>' for k, n in certificate.COUNTRIES)
    opts = "".join(f'<label><input type="radio" name="days" value="{d}"><span><b>{d}</b> days</span></label>' for d in (3, 7, 14, 21, 30))
    page("/challenge", "My challenge: fill a badge with colour, day by day · Tazkiyah Village", "Choose a Name of Allah and 3, 7, 14, 21 or 30 days. Tick each day and watch your badge fill with colour, then share your certificate.",
      f'''<section class="mine"><div class="wrap narrow"><h1>My challenge</h1><noscript>Please turn on JavaScript to take a challenge.</noscript>
<div id="work"><div class="stick"><div class="fillb" id="fillb"><div class="under" id="under"></div><div class="over" id="over"></div></div>
<p class="mid prog" id="state" aria-live="polite"></p></div>
<h2 hidden id="done-h" tabindex="-1">Your badge is complete!</h2><div class="cf" id="you"><label class="find"><span>Your name</span><input id="who" type="text" maxlength="40" autocomplete="name"></label><label class="find"><span>Your country</span><select id="land" autocomplete="country"><option value="">Choose</option>{lands}</select></label></div><p class="note" id="you-n">These go on your certificate, with your country’s flag.</p>
<div id="done" hidden><div class="cb"><button class="btn wa" id="send" type="button" disabled><svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true" fill="currentColor"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21c5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0 0 12.04 2m.01 1.67c2.2 0 4.26.86 5.82 2.42a8.23 8.23 0 0 1 2.41 5.83c0 4.54-3.7 8.23-8.24 8.23-1.48 0-2.93-.39-4.19-1.15l-.3-.17-3.12.82.83-3.04-.2-.32a8.19 8.19 0 0 1-1.26-4.38c.01-4.54 3.7-8.24 8.25-8.24M8.53 7.33c-.16 0-.43.06-.66.31-.22.25-.87.86-.87 2.07 0 1.22.89 2.39 1 2.56.14.17 1.76 2.67 4.25 3.73.59.27 1.05.42 1.41.53.59.19 1.13.16 1.56.1.48-.07 1.46-.6 1.67-1.18s.21-1.07.15-1.18c-.07-.1-.23-.16-.48-.27-.25-.14-1.47-.74-1.69-.82-.23-.08-.37-.12-.56.12-.16.25-.64.81-.78.97-.15.17-.29.19-.53.07-.26-.13-1.06-.39-2-1.23-.74-.66-1.23-1.47-1.38-1.72-.12-.24-.01-.39.11-.5.11-.11.27-.29.37-.44.13-.14.17-.25.25-.41.08-.17.04-.31-.02-.43-.06-.11-.56-1.35-.77-1.84-.2-.48-.4-.42-.56-.43-.14 0-.3-.01-.47-.01"/></svg>Share directly on WhatsApp</button><a class="btn" id="tell" href="/achievers#share">{icon("share", 22)}Go to the Share page</a><button class="btn light" id="save" type="button" disabled>Save as a picture</button></div><p class="note" id="c-msg" role="status"></p><img id="cert" alt="" width="1240" height="1754" hidden><p class="note">On a phone you can also press and hold the certificate to save it to your photos.</p></div>
<fieldset class="days"><legend>How many days?</legend><div>{opts}</div></fieldset>
<div id="ticks" class="ticks" role="group" aria-label="Your days"></div></div>
<div id="info" class="mid" hidden><h2 id="m-tr"></h2><p class="en" id="m-en"></p><p id="m-how"></p><p><a id="m-more" href="/inspiration">Ideas for reflecting this Name</a></p></div>
<p class="mid"><button class="linkish" id="restart" type="button" hidden>Clear these ticks and start again</button></p>
<section class="all open" id="choose"><h2>Choose your badge</h2><p class="sub">Your ticks are remembered on this phone or computer only. You can work on more than one badge.</p>{allnames()}</section></div></section>''', ["common.js", "names.js", "certificate.js", "mybadge.js"], bg="lake")

def world(path="/global"):
    g = json.loads((R / "global.json").read_text(encoding="utf8")); order = [c for c, _ in json.loads((R / "countries.json").read_text(encoding="utf8"))]; rows = -(-len(order) // 16)
    wait = g["waiting"]; total = sum(map(len, g["regions"].values())); n = total - len(wait); d = datetime.date.fromisoformat(g["counted"]); secs = ""
    def flag(c): k = order.index(c); return f'<i style="background-position:{k % 16 / 15 * 100:.2f}% {k // 16 / (rows - 1) * 100:.2f}%"></i>'   # every flag is in one picture, img/flags.webp
    for r, cs in g["regions"].items():
        on = [x for x in cs if x[1] not in wait]
        secs += f'<section class="reg"><h3>{r} <span>{len(on)}</span></h3><ul>{"".join(f"<li>{flag(c)}{e(x)}</li>" for c, x in on)}</ul></section>'
    page(path, "Global village · Tazkiyah Village", f"People from {n} of the world's {total} countries have signed up to join us in Tazkiyah Village.",
      head("A global village", "They say it takes a village to raise a child.") + f'''<section class="sec"><div class="wrap glob"><div class="gp mid">
<p>Through Tazkiyah Village, we are creating a <b>global village</b>, where people all over the world purify themselves and encourage one another.</p>
<p class="num"><b>{n}</b> <span>of {total} countries</span></p><p>People from {n} of the world’s {total} countries have signed up to join us.</p>
<img class="map" src="/img/world.svg" width="1000" height="432" alt="World map. The countries we have people from are purple, which is almost the whole world."></div>
<div class="gp mid"><h2>Which country will be the strongest in tazkiyah?</h2><p>With time, we want more and more people to join from different countries, and to see which country becomes the strongest in its tazkiyah.</p><p>Represent yours: complete a badge, put your country’s flag on your certificate and share it with the village.</p>
<div class="btns"><a class="btn" href="/challenge">Start a challenge</a><a class="btn light" href="/achievers#share">Share your badge</a></div></div>
<div class="gp"><h2 class="mid">Our {n} countries</h2>{secs}
<p class="mid wait">We are still waiting for our first person from {", ".join(wait[:-1])} and {wait[-1]}.</p><p class="mid note">Counted on {d.day} {d:%B %Y}.</p></div></div></section>''', bg="summit")

MAIL = "info@tazkiyahvillage.com"
ASK = ["Name:", "Which badge I have completed:", "I have attached the photo of me pointing to my certificate, or to the poster on my phone (yes or no):", "A few words of reflection on my experience:"]   # static/js/achievers.js fills in the first two
def achievers(entries, path="/achievers"):
    mail = f"mailto:{MAIL}?subject={quote('My badge submission')}&body={quote((chr(13) + chr(10)).join(x + ' ' + chr(13) + chr(10) for x in ASK))}"
    li = ""
    for a in sorted(entries, key=lambda a: a["date"], reverse=True):
        n = BY[a["badge"]]; d = datetime.date.fromisoformat(a["date"])
        ph = f'<img src="/photos/{e(a["photo"])}" alt="{e(a["name"])} with the {e(n["tr"])} badge" loading="lazy" width="600" height="600">' if a.get("photo") else ""
        li += f'<li>{ph}<div class="abadge{" on" if ph else ""}">{badge(n)}</div><h2>{e(a["name"])}</h2><p class="for">earned {e(n["tr"])}, {e(n["en"])}</p>{f"<blockquote>“{e(a["words"])}”</blockquote>" if a.get("words") else ""}<time datetime="{a["date"]}">{d.day} {d:%B %Y}</time></li>'
    wall = f'<ul class="wall">{li}</ul>' if li else f'''<div class="empty"><svg class="star" viewBox="0 0 260 260" aria-hidden="true"><use href="#so" fill="#d3e8d8"/><use href="#si" fill="#fff" stroke="#6b2c91" stroke-width="2.500" stroke-dasharray="7 7"/><text x="130" y="142" class="st" font-size="30" fill="#5a2487" style="fill:#5a2487">Your name</text></svg>
<h2>The first badge here could be yours</h2><p>When someone in the village finishes their challenge, we celebrate it on this page.</p><a class="btn" href="/badges">Choose your badge</a></div>'''
    page(path, "Share your badge · Tazkiyah Village", "Celebrating the people of Tazkiyah Village as they earn the badges of the Names of Allah.",
      head("Share your badge", "Celebrating everyone who has earned a badge of the Names of Allah.") + f'''<section class="sec" id="share"><div class="wrap narrow"><div class="empty send"><h2>Completed a badge? Get on this page</h2>
<ol class="plain"><li>Take a photo of you pointing to your certificate, or to the poster on your phone.</li><li>Email it to us with a few words on your experience.</li></ol>
<a class="btn xl" id="send" href="{e(mail)}">Click here to email my progress</a><p class="addr">or tap <a id="send-2" href="{e(mail)}">{MAIL}</a></p>
<div class="tmpl"><p>Your email needs to include this. Tap the button or the address and these lines will be ready for you to complete.</p><p><b>Subject:</b> My badge submission</p><ul>{"".join(f"<li>{e(x)}</li>" for x in ASK)}</ul></div>
<p class="note">Please attach your photo before you send it. We will share your name, photo and words on this page. For a child, a parent should send it.</p></div></div></section>
<section class="sec"><div class="wrap">{wall}</div></section>''', ["achievers.js"], bg="summit")

def about(path="/about"):
    page(path, "About us · Tazkiyah Village", "Tazkiyah Village was founded by Ustadha Muna Al-Rawi, alongside her husband, Ustadh Marwan Ghannam.",
      head("About us", "Tazkiyah Village was founded by Ustadha <span class=nb>Muna Al-Rawi</span>, alongside her husband, <span class=nb>Ustadh Marwan Ghannam.</span>") + '''<section class="sec"><div class="wrap bios">
<article class="bio"><h2>Our story</h2>
<p>Tazkiyah Village began as a small gathering in Solihull, in the United Kingdom. Every week, a group of sisters would come together, led by Ustadha Muna Al-Rawi, to help one another progress in their tazkiyah. Her husband, Ustadh Marwan Ghannam, then came on board to help take it global. Together they created Tazkiyah Village online, and it has now reached people <a href="/global">all over the world</a>.</p></article>
<article class="bio"><h2>Ustadh Marwan Ghannam</h2><p class="role">Director</p>
<p>Ustadh Marwan Ghannam completed his six-year Alimiyyah programme, through which he obtained ijazah (authorisation) to teach all the Islamic sciences.</p>
<p>He holds an ijazah in the Qur’an and currently serves as Headteacher at Edgbaston Arabic School. He also helps to run Hafidh Al-Qur’an Academy. Together, the two have taught Quran to several thousand students over 15 years.</p>
<p>In addition, he is a Chartered Accountant and runs the Life Coaching Diploma at <a href="https://lifecoachingdiploma.com" rel="noopener">lifecoachingdiploma.com</a>.</p>
<p>Professionally, he co-founded Diet Specialist, which has taught nutrition science to over 30,000 students over 15 years.</p></article>
<article class="bio"><h2>Ustadha Muna Al-Rawi</h2><p class="role">Founder</p>
<p>Ustadha Muna Al-Rawi completed her six-year Alimiyyah programme, through which she obtained ijazah (authorisation) to teach all the Islamic sciences.</p>
<p>She also holds an ijazah in Qur’anic recitation and currently serves as Headteacher at Edgbaston Arabic School and Hafidh Al-Qur’an Academy, which has taught Quran to several thousand students over 15 years.</p>
<p>In addition, she is a registered dietitian and nutritionist, as well as being a neuro-linguistic programming (NLP) practitioner, with 16 years of experience as a self development and transformation coach.</p>
<p>Professionally, she set up Diet Specialist with her husband, where she has taught nutrition science to over 30,000 students over 15 years.</p></article></div></section>''', bg="garden")

def write():
    OUT.mkdir(exist_ok=True)   # empty the folder but keep it, so a running preview does not block the build
    for x in OUT.iterdir(): shutil.rmtree(x) if x.is_dir() else x.unlink()
    shutil.copytree(R / "static", OUT, dirs_exist_ok=True); shutil.copytree(R / "photos", OUT / "photos")
    (OUT / "img/brush1.svg").write_text(brush(3)); (OUT / "img/brush2.svg").write_text(brush(11)); (OUT / "img/brush3.svg").write_text(brush(8, 300, 100, 26))
    (OUT / "img/icon.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 260"><polygon points="{star(128, 106)}" fill="#c9962e"/><polygon points="{star(112, 94)}" fill="#5a2487"/><g transform="translate(62 72) scale(1.150)" fill="none" stroke="#f4d58d" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"><path d="M60 10v14M60 24c5 14 34 20 34 42v14M60 24c-5 14-34 20-34 42v14"/></g></svg>')
    ways = [WAYS[n["w"]] for n in N]
    slim = [{**{k: n[k] for k in ("id", "ar", "tr", "en", "c", "say", "e", "ea", "r", "p", "rt", "how")}, **({"sin": SIN[n["id"]], "ev": EV["ev"][n["id"]]} if n["id"] in SIN else {}), "bg": certificate.picture(n["tr"]), "n": n["w"], "w": [["Work or school" if a == "Work" else a, b] for a, b in w]} for n, w in zip(N, ways)]
    (OUT / "js/names.js").write_text("window.NAMES=" + json.dumps(slim, ensure_ascii=False, separators=(",", ":")), encoding="utf8", newline="\n")
    tv = lambda u: u.replace("Friend-of-Allah-", "Tazkiyah-Village-")   # this site's own copies, made by brand_pdf.py
    sheets = [[{**x, "u": tv(x["u"]), "tl": [[l, tv(u)] for l, u in x.get("tl", [])]} for x in p] for p in SHEETS]
    (OUT / "js/sheets.js").write_text("window.SHEETS=" + json.dumps(sheets, ensure_ascii=False, separators=(",", ":")), encoding="utf8", newline="\n")
    shutil.copy2(OUT / PROG[1:], OUT / "downloads/Friend-of-Allah-Full-Programme.pdf")   # first address given out; same branded PDF
    (OUT / "roots").mkdir()
    for r in {n["rt"] for n in N if n["rt"]}: shutil.copy2(FOA / f"js/roots/{r}.json", OUT / f"roots/{r}.json")
    for f in ["css/site.css", *("js/" + p.name for p in (OUT / "js").iterdir())]: VER[f] = hashlib.md5((OUT / f).read_bytes()).hexdigest()[:8]
    home(); badges(); inspiration(); mybadge(); world(); achievers(json.loads((R / "achievers.json").read_text(encoding="utf8")))
    about()
    page("/404", "Page not found · Tazkiyah Village", "This page does not exist.", head("Page not found", "That address isn't on this website.") + '<section class="sec"><div class="wrap btns"><a class="btn" href="/">Go to the home page</a><a class="btn light" href="/badges">See all the badges</a></div></section>', bg="lavender")
    (OUT / "CNAME").write_text("tazkiyahvillage.com"); (OUT / ".nojekyll").write_text("")
    (OUT / "my-badge.html").write_text('<!doctype html><meta charset="utf-8"><title>My challenge</title><meta name="robots" content="noindex"><link rel="canonical" href="' + SITE + '/challenge"><script>location.replace("/challenge" + location.hash)</script><p><a href="/challenge">My challenge</a></p>', encoding="utf8")   # its first address
    (OUT / "angel.html").write_text('<!doctype html><meta charset="utf-8"><title>Global village</title><meta name="robots" content="noindex"><link rel="canonical" href="' + SITE + '/global"><meta http-equiv="refresh" content="0;url=/global"><p><a href="/global">Global village</a></p>', encoding="utf8")   # the Angels page until 2 January 2027
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}{'' if h == '/' else h}</loc></url>" for h, _, _ in NAV) + "</urlset>")
if __name__ == "__main__": write(); print("Built", len(N), "badges")

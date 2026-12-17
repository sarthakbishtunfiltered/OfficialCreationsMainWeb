#!/usr/bin/env python3
"""Builds the Official Creations site into plain HTML files next to this script.

Edit copy in this file, details in site.config.json, styles in assets/css/oc.css.
Run:  python3 build.py
"""
import html
import json
import re
import pathlib

ROOT = pathlib.Path(__file__).parent
CFG = json.loads((ROOT / "site.config.json").read_text(encoding="utf-8"))
esc = html.escape

RECIPIENTS = ",".join([CFG["contact_email"]] + [e for e in CFG.get("also_send_to", []) if e])
WA = ("https://wa.me/" + CFG["whatsapp"]) if CFG.get("whatsapp") else ""

FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
    "family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&"
    "family=Instrument+Serif:ital@1&"
    "family=Outfit:wght@800&"
    'family=Instrument+Sans:wght@400;500;600;700&display=swap">'
)

# ---------- Icon family: one stroke weight, rounded, slightly hand-drawn ----------
SPRITE = """<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>
<symbol id="i-site" viewBox="0 0 24 24"><path d="M4 6.5c0-1 .8-2 2-2h12c1.2 0 2 1 2 2v11c0 1-.8 2-2 2H6c-1.2 0-2-1-2-2z"/><path d="M4.2 9.6c5.2.4 10.5.3 15.6-.1"/><path d="M7 7.2h.01M9.4 7.2h.01"/></symbol>
<symbol id="i-search" viewBox="0 0 24 24"><path d="M10.5 4.5a6 6 0 1 0 .1 12 6 6 0 0 0-.1-12z"/><path d="M15.2 15.4l4.6 4.4"/></symbol>
<symbol id="i-identity" viewBox="0 0 24 24"><path d="M5 19l1-4.2L16.6 4.3a1.8 1.8 0 0 1 2.6 2.5L8.7 17.6z"/><path d="M14.8 6.2l2.9 2.8"/></symbol>
<symbol id="i-eye" viewBox="0 0 24 24"><path d="M2.8 12.2C5 8 8.3 6 12 6s7 2.1 9.2 6.1C19 16 15.7 18 12 18s-7-2-9.2-5.8z"/><path d="M12 9.6a2.6 2.6 0 1 0 .1 5.2 2.6 2.6 0 0 0-.1-5.2z"/></symbol>
<symbol id="i-social" viewBox="0 0 24 24"><path d="M5 5.5h14c.8 0 1.5.7 1.5 1.5v8c0 .8-.7 1.5-1.5 1.5h-6l-4 3v-3H5c-.8 0-1.5-.7-1.5-1.5V7c0-.8.7-1.5 1.5-1.5z"/></symbol>
<symbol id="i-flow" viewBox="0 0 24 24"><path d="M4.5 5h5.5v4.2H4.5z"/><path d="M14 14.8h5.5V19H14z"/><path d="M7.3 9.2v2.6c0 1.3.8 3 2.6 3H14"/></symbol>
<symbol id="i-system" viewBox="0 0 24 24"><path d="M12 4l8 4-8 4-8-4z"/><path d="M4 12.2l8 4 8-4"/><path d="M4 16l8 4 8-4"/></symbol>
<symbol id="i-funnel" viewBox="0 0 24 24"><path d="M4 5.5h16l-6 7.2v5.3l-4 1.8v-7.1z"/></symbol>
<symbol id="i-loop" viewBox="0 0 24 24"><path d="M19 12a7 7 0 1 1-2.2-5.1"/><path d="M19.2 4.6v3.8h-3.8"/></symbol>
<symbol id="i-arrow" viewBox="0 0 24 24"><path d="M4 12h15M13.5 6.5L19 12l-5.5 5.5"/></symbol>
<symbol id="i-chat" viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/></symbol>
<symbol id="i-cal" viewBox="0 0 24 24"><path d="M4 7.5c0-1 .8-2 2-2h12c1.2 0 2 1 2 2v11c0 1-.8 2-2 2H6c-1.2 0-2-1-2-2z"/><path d="M4.2 10.4h15.6M8 3.8v3M16 3.8v3"/></symbol>
<symbol id="i-clock" viewBox="0 0 24 24"><path d="M12 4.5a7.5 7.5 0 1 0 .1 15 7.5 7.5 0 0 0-.1-15z"/><path d="M12 8.2V12l2.8 1.8"/></symbol>
<symbol id="i-close" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></symbol>
<filter id="grain" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="7" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 3.4 -1.62" result="light"/><feComposite in="light" in2="SourceAlpha" operator="in" result="lit"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -3.4 1.7" result="dark"/><feComposite in="dark" in2="SourceAlpha" operator="in" result="dk"/><feComponentTransfer in="dk" result="dk2"><feFuncA type="linear" slope=".32"/></feComponentTransfer><feComponentTransfer in="lit" result="lit2"><feFuncA type="linear" slope=".55"/></feComponentTransfer><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="dk2"/><feMergeNode in="lit2"/></feMerge></filter>
</defs></svg>"""


def ico(name, cls=""):
    c = f"ico {cls}".strip()
    return f'<svg class="{c}" aria-hidden="true"><use href="#i-{name}"/></svg>'


EDGE_PATH = "M0 34C120 8 260 56 420 30S720 4 900 32s300 22 540-10V60H0z"


def edge(pos):
    return (f'<svg class="edge {pos}" viewBox="0 0 1440 60" preserveAspectRatio="none" aria-hidden="true">'
            f'<path d="{EDGE_PATH}"/></svg>')


def btn(label, href="book-consultation.html", ghost=False):
    cls = "btn ghost" if ghost else "btn"
    book = " data-book" if href == "book-consultation.html" else ""
    return f'<a class="{cls}" href="{href}"{book}><span>{label}</span>{ico("arrow")}</a>'


# ---------- Grainy shapes (shared by the homepage and the footer) ----------
SHAPE_PATHS = {
    "tri": ("0 0 100 100", '<path d="M0 0H100L0 100Z"/>'),
    "semi": ("0 0 200 100", '<path d="M0 100A100 100 0 0 1 200 100Z"/>'),
    "circ": ("0 0 100 100", '<circle cx="50" cy="50" r="50"/>'),
    "quarter": ("0 0 100 100", '<path d="M0 100V0A100 100 0 0 1 100 100Z"/>'),
    "diamond": ("0 0 100 100", '<path d="M50 0L100 50L50 100L0 50Z"/>'),
    "arch": ("0 0 100 130", '<path d="M0 130V50A50 50 0 0 1 100 50V130Z"/>'),
    "wedge": ("0 0 100 100", '<path d="M0 0L100 38L38 100Z"/>'),
}


def shp(kind, color, rot=0, cls=""):
    vb, path = SHAPE_PATHS[kind]
    return (f'<svg class="shp {cls}" viewBox="{vb}" aria-hidden="true" focusable="false" '
            f'style="color:var(--{color});transform:rotate({rot}deg)">{path}</svg>')


def par(kind, color, pos, width, rot=0, speed=None, cls=""):
    data = f' data-par="{speed}"' if speed is not None else ""
    return f'<div class="par {cls}"{data} style="{pos};width:{width}">{shp(kind, color, rot)}</div>'


# ---------- Shared chrome ----------
NAV = [
    ("index.html", "Home", "home"),
    ("ecosystem.html", "Our Ecosystem", "ecosystem"),
    ("services.html", "Pricing", "pricing"),
    ("about.html", "About", "about"),
]


def header(key):
    items = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if k == key else ""}>{t}</a>' for h, t, k in NAV
    )
    chat = (f'<a class="nav-chat" href="{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">'
            f'{ico("chat")}<span>Chat</span></a>') if WA else ""
    cta_cur = ' aria-current="page"' if key == "book" else ""
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="nav">
  <div class="nav-bar">
    <a class="logo" href="index.html" aria-label="Official Creations, home"><img src="assets/img/oc-logo.png" alt="" width="280" height="336"><small>Official Creations</small></a>
    <div class="nav-right">
      <a class="nav-book" href="book-consultation.html" data-book>Book</a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-links" aria-label="Open menu"><span></span><span></span></button>
    </div>
    <nav id="nav-links" class="nav-links" aria-label="Main">
      {items}
      {chat}
      <a class="nav-cta" href="book-consultation.html" data-book{cta_cur}>Book a Consultation</a>
    </nav>
  </div>
</header>"""


def footer():
    pub = CFG["contact_email"]
    email_li = "" if "REPLACE_ME" in pub else f'<li><a href="mailto:{esc(pub)}">Email us</a></li>'
    wa_li = f'<li><a href="{WA}" target="_blank" rel="noopener">Chat on WhatsApp</a></li>' if WA else ""
    socials = "".join(
        f'<li><a href="{esc(u)}" rel="noopener">{esc(n)}</a></li>' for n, u in CFG["socials"].items() if u
    )
    contact = f'<li><a href="book-consultation.html" data-book>Book a Free Consultation</a></li>{wa_li}{email_li}{socials}'
    deco = (par("diamond", "sun", "right:-1.6rem;top:-1.6rem", "clamp(5rem,12vw,9rem)")
            + par("circ", "coral", "right:9%;bottom:-1.2rem", "clamp(2.6rem,5vw,4rem)"))
    return f"""<footer class="foot">
  <div class="wrap"><div class="foot-panel">
    <div aria-hidden="true">{deco}</div>
    <div class="foot-grid">
      <div><img class="foot-logo" src="assets/img/oc-logo.png" alt="Official Creations" width="280" height="336"><p class="foot-tag">From Offline to Online. Beyond.</p></div>
      <div><h4>Explore</h4><ul>
        <li><a href="index.html">Home</a></li><li><a href="ecosystem.html">Our Ecosystem</a></li>
        <li><a href="products.html">Products</a></li><li><a href="about.html">About</a></li></ul></div>
      <div><h4>Services</h4><ul>
        <li><a href="digital-presence.html">Digital Presence</a></li>
        <li><a href="business-operations.html">Business Operations</a></li>
        <li><a href="services.html">Pricing</a></li></ul></div>
      <div><h4>Contact</h4><ul>{contact}</ul></div>
    </div>
    <div class="foot-legal"><span>&copy; <span id="yr">2026</span> Official Creations &middot; All rights reserved</span><nav class="foot-legal-links" aria-label="Legal"><span>Legal</span><a href="privacy.html">Privacy Policy</a><a href="terms.html">Terms of Service</a></nav></div>
  </div></div>
</footer>"""


def pick_link(ghost=False):
    url = CFG["booking_url"].strip()
    if not url:
        return ""
    cls = "btn ghost" if ghost else "btn"
    return f'<a class="{cls}" href="{esc(url)}" target="_blank" rel="noopener"><span>Pick a time</span>{ico("cal")}</a>'


def chat_link(ghost=True):
    if not WA:
        return ""
    cls = "btn ghost" if ghost else "btn"
    return f'<a class="{cls}" href="{WA}" target="_blank" rel="noopener"><span>Chat on WhatsApp</span>{ico("chat")}</a>'


def cat_options():
    opts = "".join(f'<option value="{esc(c["id"])}">{esc(c.get("short", c["name"]))}</option>' for c in CFG["catalogue"]["categories"])
    return opts + '<option value="not-sure">Not sure yet</option>'


def consult_form(p, mini=False):
    pub = CFG["contact_email"]
    name_email = (
        f'<div class="field-row">'
        f'<div class="field"><label for="{p}-name">Full name</label><input id="{p}-name" name="name" required autocomplete="name"></div>'
        f'<div class="field"><label for="{p}-email">Email</label><input id="{p}-email" name="email" type="email" required autocomplete="email"></div>'
        f'</div>'
    )
    full = "" if mini else (
        f'<div class="field-row"><div class="field"><label for="{p}-phone">Phone number</label><input id="{p}-phone" name="phone" type="tel" inputmode="tel" required autocomplete="tel"></div>'
        f'<div class="field"><label for="{p}-business">Business or brand</label><input id="{p}-business" name="business" required autocomplete="organization"></div></div>'
        f'<div class="field-row"><div class="field"><label for="{p}-site">Website <span>(optional)</span></label><input id="{p}-site" name="site" autocomplete="url"></div>'
        f'<div class="field"><label for="{p}-interest">Interested category</label>'
        f'<select id="{p}-interest" name="interest">{cat_options()}</select></div></div>'
    )
    suggest = (f'<div class="field"><label for="{p}-suggest">Preferred date and time <span>(optional, your local time)</span></label>'
               f'<input id="{p}-suggest" name="suggest" type="datetime-local"></div>')
    return f"""<form class="consult{" mini" if mini else ""}" id="{p}-form" data-to="{esc(RECIPIENTS)}" data-public="{esc(pub)}">
      {name_email}
      {full}
      {suggest}
      <div class="field"><label for="{p}-challenge">What do you need help with?</label><textarea id="{p}-challenge" name="challenge" required></textarea></div>
      <input type="hidden" name="intent" value="consultation">
      <button class="btn" type="submit"><span>Book my free consultation</span>{ico("arrow")}</button>
      <p class="form-msg" role="status"></p>
      <p class="form-note">Free. No payment and no obligation to buy.</p>
    </form>"""


def booking_sheet():
    quick = pick_link() + chat_link()
    quick_html = f'<div class="sheet-quick">{quick}</div><p class="sheet-or">Or suggest a time and we will confirm by email.</p>' if quick else ""
    return f"""<dialog id="book-sheet" class="sheet" aria-labelledby="sheet-title">
  <div class="sheet-in">
    <button class="sheet-x" type="button" aria-label="Close" data-close>{ico("close")}</button>
    <h2 id="sheet-title">Book a Free Consultation</h2>
    <p class="muted">A conversation about where your business is and where it could go. Not a pitch.</p>
    {quick_html}
    {consult_form("s")}
  </div>
</dialog>"""


API_URL = CFG.get("api", {}).get("base_url", "").strip().rstrip("/")
API_META = f'<meta name="oc-api" content="{esc(API_URL)}">' if API_URL else ""


def page(fname, key, title, desc, body, home=False, shop=False):
    sheet = "" if key in ("book", "checkout") else booking_sheet()
    extra_css = '<link rel="stylesheet" href="assets/css/home.css">\n<link rel="stylesheet" href="assets/css/how.css">\n' if home else ""
    extra_js = '<script src="assets/js/home.js" defer></script>\n<script src="assets/js/how.js" defer></script>\n' if home else ""
    shop_js = '<script src="assets/js/shop.js" defer></script>\n' if shop else ""
    doc = f"""<!doctype html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#FCF9F2">
{API_META}
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<link rel="icon" type="image/png" sizes="192x192" href="assets/img/oc-favicon-192.png">
<link rel="icon" type="image/png" sizes="512x512" href="assets/img/oc-favicon-circle.png">
<link rel="shortcut icon" href="favicon.ico">
<link rel="apple-touch-icon" href="assets/img/oc-favicon-circle.png">
{FONTS}
<link rel="stylesheet" href="assets/css/oc.css">
{extra_css}</head>
<body data-page="{key}">
{SPRITE}
{header(key)}
<main id="main">
{body}
</main>
{footer()}
{sheet}
<script src="assets/js/oc.js" defer></script>
{extra_js}{shop_js}</body>
</html>
"""
    (ROOT / fname).write_text(doc, encoding="utf-8")


def final_cta(text="Tell us about your business."):
    return f"""<section class="section dark final">{edge("top")}
  <div class="wrap">
    <h2>{text}</h2>
    <p class="lede">A first conversation to understand where your business is and where it could go. Not a sales pitch.</p>
    <div class="cta-row">{btn("Book a Free Consultation")}</div>
  </div>
</section>"""


# ---------- Ecosystem map (shared by home + ecosystem page) ----------
MAP_NODES = [
    ("Digital Presence", "How people find, judge and contact your business.", "digital-presence.html", "See Digital Presence", 150, 82, "Websites, search, identity"),
    ("Business Operations", "How the work gets done behind the scenes, with connected systems.", "business-operations.html", "See Business Operations", 450, 82, "Systems, automation, leads"),
    ("Products", "Software and SaaS products shaped around real business problems.", "products.html", "See Products", 450, 378, "Software and SaaS"),
    ("Internal tools", "The automation systems OC builds and runs itself, and builds on.", "products.html#internal", "See the systems", 150, 378, "Built and run by OC"),
]
# Small 20x20 line icons, drawn for OC.
MAP_ICONS = [
    '<rect x="2" y="4" width="16" height="12" rx="2"/><path d="M2 8h16M5 6h.01M7.5 6h.01"/>',
    '<circle cx="10" cy="10" r="2.6"/><path d="M10 2.5v3M10 14.5v3M2.5 10h3M14.5 10h3M4.7 4.7l2.1 2.1M13.2 13.2l2.1 2.1M15.3 4.7l-2.1 2.1M6.8 13.2l-2.1 2.1"/>',
    '<path d="M10 2.5l7 3.5v8l-7 3.5-7-3.5V6z"/><path d="M3 6l7 3.5L17 6M10 9.5V17.5"/>',
    '<path d="M3 5.5l4 4.5-4 4.5M9.5 15h7"/>',
]


def eco_map():
    cx, cy = 300, 230
    W, H = 256, 84
    lines, cross, marks, nodes = [], [], [], []

    def diamond(x, y):
        return f'<path class="dia" d="M{x} {y - 6}L{x + 6} {y}L{x} {y + 6}L{x - 6} {y}Z"/>'

    def bez(p0, p1, p2, p3):
        return tuple(round(.125 * p0[k] + .375 * p1[k] + .375 * p2[k] + .125 * p3[k]) for k in (0, 1))

    def curve(cls, p0, p1, p2, p3):
        lines.append(f'<path class="link-line{cls}" d="M{p0[0]} {p0[1]} C{p1[0]} {p1[1]} {p2[0]} {p2[1]} {p3[0]} {p3[1]}"/>')
        m = bez(p0, p1, p2, p3)
        marks.append(diamond(m[0], m[1]))

    # Spokes: smooth S-curves from the hub to the inner edge of each card.
    for _t, _p, _h, _l, x, y, _s in MAP_NODES:
        ex = 215 if x < cx else 385
        if y < cy:
            curve("", (cx, cy), (cx, 175), (ex, 185), (ex, y + 42))
        else:
            curve("", (cx, cy), (cx, 285), (ex, 275), (ex, y - 42))
    # Outer loop: gentle arcs joining neighbouring cards.
    curve(" cross", (200, 40), (200, -2), (400, -2), (400, 40))
    curve(" cross", (530, 124), (592, 190), (592, 270), (530, 336))
    curve(" cross", (400, 420), (400, 462), (200, 462), (200, 420))
    curve(" cross", (70, 336), (8, 270), (8, 190), (70, 124))
    for i, (t, p, h, l, x, y, sub) in enumerate(MAP_NODES):
        x0, y0 = x - W // 2, y - H // 2
        nodes.append(
            f'<a class="node n{i}" href="{h}" data-title="{esc(t)}" data-text="{esc(p)}" data-href="{h}" data-link="{esc(l)}" '
            f'aria-label="{esc(t)}: {esc(p)}">'
            f'<rect class="sh" x="{x0 + 7}" y="{y0 + 7}" width="{W}" height="{H}" rx="18"/>'
            f'<g class="face"><rect class="card" x="{x0}" y="{y0}" width="{W}" height="{H}" rx="18"/>'
            f'<rect class="tile" x="{x0 + 16}" y="{y0 + 22}" width="40" height="40" rx="11"/>'
            f'<g class="ico" transform="translate({x0 + 26} {y0 + 32})">{MAP_ICONS[i]}</g>'
            f'<text class="t1" x="{x0 + 68}" y="{y0 + 40}">{esc(t)}</text>'
            f'<text class="t2" x="{x0 + 68}" y="{y0 + 60}">{esc(sub)}</text></g></a>'
        )
    return f"""<div class="map" data-map>
  <svg viewBox="0 0 600 460" role="group" aria-label="Official Creations ecosystem: four connected layers around a shared centre">
    {''.join(lines)}{''.join(marks)}
    <g class="hub"><rect class="sh" x="{cx - 40 + 6}" y="{cy - 40 + 6}" width="80" height="80" rx="22"/><rect class="tile" x="{cx - 40}" y="{cy - 40}" width="80" height="80" rx="22"/><image href="assets/img/oc-mark-white.png" x="{cx - 17.4}" y="{cy - 21}" width="34.7" height="42" aria-hidden="true"/></g>
    {''.join(nodes)}
  </svg>
  <div class="map-panel" aria-live="polite">
    <h3>Four layers, one system</h3>
    <p>Each layer works alone and gets stronger connected to the others.</p>
    <a class="link" href="ecosystem.html">Open the ecosystem {ico("arrow")}</a>
  </div>
  <p class="map-hint">Hover, focus or tap a layer to explore it.</p>
</div>"""


# ---------- Home ----------
def work_rows():
    out = []
    for w in CFG["work"]:
        out.append(
            f'<div class="row"><h3>{esc(w["name"])}</h3><p>{esc(w["text"])}</p>'
            f'<span class="tag">{esc(w["status"])}</span></div>'
        )
    return "".join(out)


def founder_block():
    name = CFG["founder_name"].strip()
    if not name:
        return ""
    note = esc(CFG["founder_note"].strip())
    return f'<div class="founder"><p><strong>{esc(name)}</strong></p>' + (f"<p>{note}</p>" if note else "") + "</div>"


def faq(items):
    return '<div class="faq">' + "".join(
        f'<details><summary>{q}</summary><div class="ans">{a}</div></details>' for q, a in items
    ) + "</div>"


FAQ_HOME = [
    ("What does Official Creations do?",
     "<p>We help businesses move from traditional operations to modern, technology-driven ones. That means websites and a stronger online presence, plus the systems that run behind the scenes: automation, lead management and custom business tools.</p>"),
    ("Who is OC for?",
     "<p>Today, mainly offline businesses and small and medium-sized businesses getting serious about digital. The foundations we build are meant to grow with startups and larger organisations too.</p>"),
    ("What happens in a consultation?",
     "<p>We talk through how your business works today, what's getting in the way, how you currently show up online, and where the opportunities are. If we can help, we'll say what we'd do first and why.</p>"),
    ("Do I have to buy something afterwards?",
     "<p>The consultation is built around understanding your business. Any recommendation follows from that, and what you do with it is up to you.</p>"),
    ("Is OC just a website company?",
     "<p>Websites are where many businesses start, and we put real craft into them. But OC is building a connected ecosystem: digital presence, business operations, software products and internal tools that work together.</p>"),
    ("Are your products available?",
     "<p>Some systems are in use internally, and others are planned. The Products page labels each one by its real status.</p>"),
]


# ---------- Ecosystem ----------
def ecosystem():
    body = f"""
<section class="page-hero"><div class="wrap">
  <h1>Not isolated services. An ecosystem.</h1>
  <p class="lede">Every layer of OC is designed to hand off to the next, so your business doesn't end up with tools that don't talk to each other.</p>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap"><div class="map-card">{eco_map()}</div></div></section>

<section class="section dark">{edge("top")}
  <div class="wrap">
    <h2 class="h2" style="max-width:16ch">How the layers work together</h2>
    <div class="cols two">
      <div><h3>Digital Presence</h3><p>Your website and online identity bring people in. It's where enquiries start.</p></div>
      <div><h3>Business Operations</h3><p>Lead systems, workflows and management tools catch what comes in and keep the work moving.</p></div>
      <div><h3>Products</h3><p>Software and SaaS products package what works, so it can be used again instead of rebuilt.</p></div>
      <div id="internal"><h3>Internal tools</h3><p>The automation systems OC builds for itself. They are the proving ground for what later becomes a product.</p></div>
    </div>
    <p class="handoff">A website captures an enquiry. A lead system keeps track of it. A workflow follows it up.</p>
  </div>
  {edge("bottom")}
</section>

<section class="section"><div class="wrap split">
  <h2 class="h2">Room to grow</h2>
  <div>
    <p class="lede">New products slot into an existing layer rather than forcing a restructure.</p>
    <p>That's the point of building an ecosystem: each addition connects to what's already there. Where things stand today is listed honestly on the Products page.</p>
    <p><a class="link" href="products.html">See Products {ico("arrow")}</a></p>
  </div>
</div></section>
{final_cta()}
"""
    page("ecosystem.html", "ecosystem", "Our Ecosystem | Official Creations",
         "How Official Creations' digital presence, business operations, products and internal tools connect into one scalable system.", body)


# ---------- Digital Presence ----------
def digital():
    body = f"""
<section class="page-hero"><div class="wrap">
  <h1>A digital presence that earns trust before the first call.</h1>
  <p class="lede">For businesses that are good at what they do and ready to be found, understood and chosen online.</p>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">
  <h2 class="h2">Where businesses get stuck</h2>
  <ul class="problems">
    <li><h3>Hard to find</h3><p>Customers search for what you do and land on someone else.</p></li>
    <li><h3>The site doesn't match the business</h3><p>The quality of the work isn't reflected in how you look online.</p></li>
    <li><h3>Visitors, but few enquiries</h3><p>People arrive and don't know what to do next.</p></li>
    <li><h3>No time for social</h3><p>Accounts go quiet because nobody owns them.</p></li>
  </ul>
</div></section>

<section class="section dark">{edge("top")}
  <div class="wrap">
    <h2 class="h2">What we do</h2>
    <div class="caps">
      <div class="cap main">{ico("site")}<div><h3>Website design and development</h3><p>Our main craft. Sites designed around how your business actually wins customers, built to be fast, clear and easy to grow.</p></div></div>
      <div class="cap">{ico("search")}<div><h3>Search engine optimisation</h3><p>So the right people find you when they look.</p></div></div>
      <div class="cap">{ico("identity")}<div><h3>Digital identity</h3><p>A look and voice that feel consistent everywhere you appear.</p></div></div>
      <div class="cap">{ico("eye")}<div><h3>Online visibility</h3><p>Making sure your business shows up where it should.</p></div></div>
      <div class="cap">{ico("social")}<div><h3>Social media management</h3><p>Keeping your accounts active without it becoming another job.</p></div></div>
    </div>
  </div>
  {edge("bottom")}
</section>

<section class="section"><div class="wrap split">
  <div><h2 class="h2">How we approach it</h2></div>
  <div>
    <p class="lede">We look at how you present today before we design anything.</p>
    <p>We review your current presence, work out what customers need to see and do, then build in stages. The site is designed to connect with your lead and workflow systems from the start, even if you add them later.</p>
  </div>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">
  <h2 class="h2">What it can mean for you</h2>
  <ul class="value-list">
    <li>A business that looks as good as it is.</li>
    <li>Clearer paths from first visit to first conversation.</li>
    <li>A foundation you can add to, not replace.</li>
  </ul>
</div></section>
{final_cta("Let's look at how you show up.")}
"""
    page("digital-presence.html", "digital", "Digital Presence | Official Creations",
         "Website design and development, SEO, digital identity and online visibility for businesses ready to be found and trusted online.", body)


# ---------- Business Operations ----------
def ops():
    body = f"""
<section class="page-hero"><div class="wrap">
  <h1>The systems behind the work.</h1>
  <p class="lede">For businesses that run on phone calls, spreadsheets and memory, and are ready to run on something that holds together.</p>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">
  <h2 class="h2">Where businesses get stuck</h2>
  <ul class="problems">
    <li><h3>Enquiries slip through</h3><p>They arrive by phone, chat and email, and some are never followed up.</p></li>
    <li><h3>The same tasks, by hand</h3><p>Hours go to work a system could do.</p></li>
    <li><h3>Information everywhere</h3><p>Customers, orders and notes live in different places.</p></li>
    <li><h3>No clear view</h3><p>It's hard to see what's happening in the business this week.</p></li>
  </ul>
</div></section>

<section class="section dark">{edge("top")}
  <div class="wrap">
    <h2 class="h2" style="max-width:18ch">Four capabilities that work as one.</h2>
    <div class="chain" aria-label="How the capabilities connect">
      <span>Lead systems</span>{ico("arrow")}<span>Workflow automation</span>{ico("arrow")}<span>Management systems</span>{ico("arrow")}<span>Process optimisation</span>
    </div>
    <div class="caps">
      <div class="cap">{ico("funnel")}<div><h3>Lead generation and management</h3><p>Capture enquiries in one place and keep track of every one.</p></div></div>
      <div class="cap">{ico("flow")}<div><h3>Workflow automation</h3><p>Hand repetitive steps to a system so people can do the work that needs them.</p></div></div>
      <div class="cap">{ico("system")}<div><h3>Custom business management systems</h3><p>Tools shaped around how your business runs, not the other way round.</p></div></div>
      <div class="cap">{ico("loop")}<div><h3>Operational process optimisation</h3><p>Reviewing how work flows and tightening it, again and again as you grow.</p></div></div>
    </div>
  </div>
  {edge("bottom")}
</section>

<section class="section"><div class="wrap split">
  <div><h2 class="h2">How we approach it</h2></div>
  <div>
    <p class="lede">We map how work moves before we automate any of it.</p>
    <p>Automating a broken process only makes it break faster. So we start with how things run today, decide what to simplify, then build systems that connect to your website and to each other.</p>
  </div>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">
  <h2 class="h2">What it can mean for you</h2>
  <ul class="value-list">
    <li>Fewer enquiries lost and less manual repetition.</li>
    <li>One clearer picture of the business.</li>
    <li>Operations that can take on more without more chaos.</li>
  </ul>
</div></section>
{final_cta("Let's look at how you run.")}
"""
    page("business-operations.html", "ops", "Business Operations | Official Creations",
         "Workflow automation, custom business systems, lead management and process optimisation as connected capabilities.", body)


# ---------- Products ----------
def products():
    cfg = CFG["products"]
    internal = "".join(
        f'<div class="prod"><h3>{esc(w["name"])}</h3><p>{esc(w["text"])}</p><span class="tag">{esc(w["status"])}</span></div>'
        for w in CFG["work"]
    )
    planned = "".join(
        f'<div class="prod planned"><h3>{esc(p["name"])}</h3><div><p>{esc(p["text"])}</p>'
        f'<p class="tie">{esc(p["tie"])}</p></div><span class="tag">{esc(p["status"])}</span></div>'
        for p in cfg
    )
    body = f"""
<section class="page-hero"><div class="wrap">
  <h1>Software built to be reused.</h1>
  <p class="lede">What starts as an internal system can become a product. Everything here is labelled with where it really stands.</p>
</div></section>

<section class="section" style="padding-top:0" id="internal"><div class="wrap">
  <h2 class="h2">Systems we've built</h2>
  <p class="lede" style="margin:1.2rem 0 2rem">Internal tools and automation systems. They connect to Business Operations.</p>
  {internal}
  <div style="border-top:1.5px solid var(--ink)"></div>
</div></section>

<section class="section dark">{edge("top")}
  <div class="wrap">
    <h2 class="h2">On the roadmap</h2>
    <p class="lede" style="margin:1.2rem 0 2rem">Planned products. Not released, and details may change.</p>
    <div class="cols three">
      {''.join(f'<div><h3>{esc(p["name"])}</h3><p>{esc(p["text"])}</p><p class="muted">{esc(p["tie"])}</p><span class="tag">{esc(p["status"])}</span></div>' for p in cfg)}
    </div>
  </div>
  {edge("bottom")}
</section>

<section class="section"><div class="wrap split">
  <h2 class="h2">Room for what comes next</h2>
  <div>
    <p class="lede">Each product plugs into an existing layer of the ecosystem.</p>
    <p>New SaaS products and software solutions will be added here as they're ready, with their status stated plainly.</p>
    <p><a class="link" href="ecosystem.html">See how it connects {ico("arrow")}</a></p>
  </div>
</div></section>
{final_cta("Need something like this for your business?")}
"""
    page("products.html", "products", "Products | Official Creations",
         "Software and SaaS products from Official Creations, labelled by their actual status.", body)


# ---------- About ----------
def about():
    body = f"""
<section class="page-hero"><div class="wrap">
  <h1>A technology partner that grows with you.</h1>
  <p class="lede">Official Creations helps businesses move from traditional operations to modern, technology-driven ones.</p>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap split">
  <div><h2 class="h2">What we're building toward</h2>{founder_block()}</div>
  <div>
    <p class="lede">One partner that can solve a specific problem now and support the next ones as they appear.</p>
    <p>We start small and specific, like a website or a lead system, then grow alongside the business. That's why we build connected foundations instead of one-off projects.</p>
    <p>Scalability is the idea behind everything we do: digital transformation, market reach, operational efficiency and growth.</p>
  </div>
</div></section>

<section class="section dark">{edge("top")}
  <div class="wrap">
    <h2 class="h2">How we work</h2>
    <div class="why">
      <div>{ico("chat")}<h3>Business-first</h3><p>We understand the business before recommending a solution.</p></div>
      <div>{ico("loop")}<h3>Scalability-first</h3><p>We build foundations for long-term growth.</p></div>
      <div>{ico("system")}<h3>Connected solutions</h3><p>We create systems and services that work together.</p></div>
      <div>{ico("eye")}<h3>Long-term partnership</h3><p>We support businesses as their requirements evolve.</p></div>
    </div>
  </div>
  {edge("bottom")}
</section>
{final_cta()}
"""
    page("about.html", "about", "About | Official Creations",
         "Official Creations is a growing technology company helping businesses build scalable digital and operational foundations.", body)


# ---------- Book ----------
def book():
    sched = ""
    if CFG["booking_url"].strip():
        sched = f'<div class="cta-row" style="margin-bottom:1.2rem">{pick_link()}{chat_link()}</div><p class="form-note" style="margin-bottom:1.2rem">Or suggest a time below and we will confirm by email.</p>'
    elif WA:
        sched = f'<div class="cta-row" style="margin-bottom:1.2rem">{chat_link()}</div>'
    body = f"""
<section class="page-hero"><div class="wrap">
  <h1>Book a free consultation.</h1>
  <p class="lede">A conversation about where you are and where you could go. Free, with no obligation to buy.</p>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap book">
  <div>
    <h2 class="h3" style="margin-bottom:1rem">What we'll cover</h2>
    <ul class="agenda">
      <li>{ico("chat")}<span>How your business works today</span></li>
      <li>{ico("search")}<span>The challenges you're facing right now</span></li>
      <li>{ico("site")}<span>A review of your digital presence</span></li>
      <li>{ico("eye")}<span>Opportunities for growth</span></li>
      <li>{ico("loop")}<span>Where scalability could improve</span></li>
      <li>{ico("system")}<span>Solutions that suit you, if any do</span></li>
    </ul>
  </div>
  <div>
    {sched}
    {consult_form("b")}
  </div>
</div></section>
"""
    page("book-consultation.html", "book", "Book a Free Consultation | Official Creations",
         "Book a free consultation with Official Creations to review your business, your digital presence and where you could scale.", body)



# ---------- Services & pricing, checkout ----------
CAT = CFG["catalogue"]
CATS = CAT["categories"]


def money(n):
    return f"\u20b9{int(n):,}"


def billing_text():
    return CAT.get("billing", "").strip()


def catalogue_json():
    data = {
        "currency": CAT["currency"], "billing": billing_text(),
        "payments": bool(CFG.get("payments", {}).get("enabled")) and bool(API_URL),
        "pay_origin": CFG.get("payments", {}).get("pay_url", ""),
        "api": API_URL, "to": RECIPIENTS, "public": CFG["contact_email"],
        "categories": [{k: c[k] for k in ("id", "name", "price", "services")} | {"short": c.get("short", c["name"])} for c in CATS],
    }
    return '<script type="application/json" id="oc-catalogue">' + json.dumps(data).replace("</", "<\\/") + "</script>"


def services():
    bill = billing_text()
    cards = []
    for c in CATS:
        items = "".join(f"<li>{esc(s)}</li>" for s in c["services"])
        per = f'<span class="per">{esc(bill)}</span>' if bill else ""
        cards.append(f"""<article class="cat {c["tone"]}" id="{c["id"]}">
      <div class="cat-top"><span class="cat-ico">{ico(c["icon"])}</span><div><h3>{esc(c["name"])}</h3><p class="cat-desc">{esc(c["description"])}</p></div></div>
      <p class="price"><span class="price-l">Category price</span><strong>{money(c["price"])}</strong>{per}</p>
      <details class="cat-list"><summary>What's included in this category</summary><ul>{items}</ul></details>
      <div class="cat-cta">
        <a class="btn" href="book-consultation.html?category={c["id"]}"><span>Book a Free Consultation</span>{ico("arrow")}</a>
        <a class="btn ghost" href="checkout.html?category={c["id"]}"><span>Get Started</span>{ico("arrow")}</a>
      </div></article>""")
    body = f"""
<section class="page-hero"><div class="wrap">
  <h1>Explore freely. Pay only when you decide to buy.</h1>
  <p class="lede">Four categories, one connected system. Talk to us for free first, or get started when you already know what you need.</p>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">
  <div class="lanes">
    <div class="lane free"><span class="lane-tag">Free consultation</span><strong class="lane-price">{money(0)}</strong>
      <p>Tell us about your business and we'll talk it through. No booking fee, no payment, no obligation to buy.</p>
      <a class="link" href="book-consultation.html">Book a Free Consultation {ico("arrow")}</a></div>
    <div class="lane paid"><span class="lane-tag">Paid purchase</span><strong class="lane-price">Only when you buy</strong>
      <p>Choose a category and service, review the price and your order, then continue. No account is needed.</p>
      <a class="link" href="checkout.html">Get Started {ico("arrow")}</a></div>
  </div>
  <div class="cat-grid">{''.join(cards)}</div>
  <p class="note">These are the current category prices. Custom projects are quoted individually: <a class="link" href="book-consultation.html?intent=quote">Request a quotation {ico("arrow")}</a></p>
</div></section>
{final_cta("Not sure which category fits?")}
"""
    page("services.html", "pricing", "Services and Pricing | Official Creations",
         "Official Creations service categories and prices. Free consultations, and guest checkout when you decide to buy.", body)


def checkout():
    cat_radios = "".join(
        f'<label class="choice {c["tone"]}"><input type="radio" name="category" value="{c["id"]}" required>'
        f'<span><strong>{esc(c.get("short", c["name"]))}</strong><em>{money(c["price"])}</em></span></label>'
        for c in CATS
    )
    pol = CFG.get("policies", {})
    refund = pol.get("refund", "").strip()
    cancel = pol.get("cancellation", "").strip()
    if refund or cancel:
        policy = "".join(f"<h4>{t}</h4><p>{esc(x)}</p>" for t, x in (("Refund policy", refund), ("Cancellation policy", cancel)) if x)
    else:
        policy = '<p><strong>Refund and cancellation policy: to be published before payments open.</strong></p>'
    live = bool(CFG.get("payments", {}).get("enabled")) and bool(API_URL)
    note = ("" if live else '<p class="pay-note">Online payment is not open yet. For now this sends us your order details by email so we can confirm everything with you. Nothing is charged.</p>')
    cta = "Proceed to payment" if live else "Send my order request"
    body = f"""
<section class="page-hero"><div class="wrap">
  <h1>Get started.</h1>
  <p class="lede">Choose a category and service, check the price, and continue. No account needed. Want to talk first? <a class="link" href="book-consultation.html">Book a free consultation {ico("arrow")}</a></p>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap checkout">
  <form class="consult co-form" id="co-form" novalidate>
    <fieldset class="co-step"><legend>1. Category</legend><div class="choices" id="co-cats">{cat_radios}</div></fieldset>
    <fieldset class="co-step"><legend>2. Service</legend><div class="choices services" id="co-services" aria-live="polite"><p class="muted">Choose a category first.</p></div></fieldset>
    <fieldset class="co-step"><legend>3. Your details</legend>
      <div class="field-row"><div class="field"><label for="co-name">Full name</label><input id="co-name" name="name" required autocomplete="name"></div>
      <div class="field"><label for="co-email">Email</label><input id="co-email" name="email" type="email" required autocomplete="email"></div></div>
      <div class="field-row"><div class="field"><label for="co-phone">Phone number</label><input id="co-phone" name="phone" type="tel" inputmode="tel" required autocomplete="tel"></div>
      <div class="field"><label for="co-business">Business name</label><input id="co-business" name="business" required autocomplete="organization"></div></div>
      <div class="field"><label for="co-req">Project requirements</label><textarea id="co-req" name="requirements" required></textarea></div>
    </fieldset>
    <div class="policy"><h3>Before you continue</h3>{policy}</div>
    <label class="agree"><input type="checkbox" name="terms" required><span>I accept the <a href="terms.html" target="_blank" rel="noopener">Terms of Service</a>, the <a href="privacy.html" target="_blank" rel="noopener">Privacy Policy</a> and the refund and cancellation policy above.</span></label>
    {note}
    <button class="btn" type="submit" id="co-submit"><span>{cta}</span>{ico("arrow")}</button>
    <p class="form-msg" role="status"></p>
  </form>
  <aside class="summary" aria-label="Order summary"><h2 class="h3">Order summary</h2>
    <dl>
      <div><dt>Category</dt><dd id="sum-cat">Not chosen</dd></div>
      <div><dt>Service</dt><dd id="sum-svc">Not chosen</dd></div>
      <div><dt>Price</dt><dd id="sum-price">&ndash;</dd></div>
      <div class="total"><dt>Total payable</dt><dd id="sum-total">&ndash;</dd></div>
    </dl>
    <p class="sum-note" id="sum-note">Prices are confirmed against our catalogue when your order is processed. Custom projects are quoted individually.</p>
    <p class="sum-free">Just exploring? <a class="link" href="book-consultation.html">A consultation is free {ico("arrow")}</a></p>
  </aside>
  {catalogue_json()}
</div></section>
"""
    page("checkout.html", "checkout", "Get Started | Official Creations",
         "Guest checkout for Official Creations services. No account needed.", body, shop=True)


def redirect_stub():
    (ROOT / "book.html").write_text(
        '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Book a Free Consultation | Official Creations</title>'
        '<meta http-equiv="refresh" content="0; url=book-consultation.html"><link rel="canonical" href="book-consultation.html">'
        '<meta name="robots" content="noindex"></head><body><p><a href="book-consultation.html">Book a free consultation</a></p></body></html>',
        encoding="utf-8")


# ---------- Legal: Terms of Service (content/terms-of-service.md) ----------
def _inline(t):
    t = esc(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', t)
    return re.sub(r'(?<![">])(https?://[^\s<]+)', r'<a href="\1">\1</a>', t)


def _fill(t):
    L = CFG.get("legal", {})
    pairs = {"[DATE]": L.get("last_updated", ""), "[LEGAL OPERATOR NAME]": L.get("legal_operator", ""),
             "[REGISTERED BUSINESS NAME]": L.get("registered_name", ""), "[BUSINESS ADDRESS]": L.get("business_address", ""),
             "[OFFICIAL CONTACT EMAIL]": CFG["contact_email"]}
    for k, v in pairs.items():
        t = t.replace(k, v.strip() if v.strip() else "\u2063" + k)
    return t


def _md_legal(src):
    out, toc, ul, para = [], [], False, []

    def flush():
        nonlocal para
        if para:
            out.append("<p>" + "<br>".join(para) + "</p>")
            para = []

    def mark(h):
        return re.sub(r"(\u2063)(\[[^\]]+\])", r'<mark class="ph">\2</mark>', h)

    for raw in src.splitlines():
        line = _fill(raw.rstrip())
        if line.startswith("- "):
            flush()
            if not ul:
                out.append("<ul>"); ul = True
            out.append("<li>" + mark(_inline(line[2:])) + "</li>")
            continue
        if ul:
            out.append("</ul>"); ul = False
        if not line.strip():
            flush(); continue
        if line.startswith("## "):
            flush()
            title = line[3:]
            m = re.match(r"(\d+)\.\s*(.*)", title)
            slug = "s" + (m.group(1) if m else str(len(toc) + 1))
            toc.append((slug, title))
            out.append(f'<h2 id="{slug}">{mark(_inline(title))}</h2>')
        elif line.startswith("# "):
            flush()
        elif line.strip() == "---":
            flush(); out.append("<hr>")
        else:
            para.append(mark(_inline(line)))
    flush()
    if ul:
        out.append("</ul>")
    return "\n".join(out), toc


def _legal(fname, key, title, mdfile, desc, prep=None):
    src = (ROOT / "content" / mdfile).read_text(encoding="utf-8").replace("\\@", "@")
    if prep:
        src = prep(src)
    src = re.sub(r"^#\s.*\n", "", src, count=1)
    stamp = ""
    m = re.search(r"\*\*Last [Uu]pdated:?\*?\*?\s*(.*?)\*{0,2}\s*$", src, flags=re.M)
    if m:
        stamp = _fill(m.group(1).strip("* "))
        src = src.replace(m.group(0), "", 1)
    html_body, toc = _md_legal(src)
    stamp_html = re.sub(r"(\u2063)(\[[^\]]+\])", r'<mark class="ph">\2</mark>', stamp)
    toc_html = "".join(f'<li><a href="#{s}">{esc(t)}</a></li>' for s, t in toc)
    status = ""
    if key == "terms":
        status = ('<aside class="legal-status" aria-label="Status of Official Creations"><h2>Status of Official Creations</h2>'
                  '<p>Official Creations (&ldquo;OC&rdquo;) is a trading name. It is not currently a registered company, limited liability '
                  'partnership or other separate legal entity. This page will be updated if that changes.</p></aside>')
    body = f"""
<section class="page-hero"><div class="wrap">
  <h1>{title}</h1>
  <p class="lede">Last updated: {stamp_html}</p>
</div></section>
<section class="section" style="padding-top:0"><div class="wrap legal">
  <nav class="legal-toc" aria-label="Contents"><h2>Contents</h2><ol>{toc_html}</ol></nav>
  <div><article class="legal-doc">{html_body}</article>{status}</div>
</div></section>
"""
    page(fname, key, f"{title} | Official Creations", desc, body)


def terms():
    _legal("terms.html", "terms", "Terms of Service", "terms-of-service.md",
           "The terms that govern use of the Official Creations website, platforms and services.")


def privacy():
    # The public contact address is the business email only; the source text also lists a personal address.
    def prep(s):
        return re.sub(r"Email:\s*officialcreations\.online@gmail\.com,\s*\S+@\S+", "Email: " + CFG["contact_email"], s)
    _legal("privacy.html", "privacy", "Privacy Policy", "privacy-policy.md",
           "How Official Creations collects, uses, stores and protects personal information.", prep)


if __name__ == "__main__":
    import sys
    import homepage
    homepage.build(sys.modules[__name__])
    for fn in (ecosystem, digital, ops, products, services, about, book, checkout, terms, privacy, redirect_stub):
        fn()
    print("Built 12 pages.")

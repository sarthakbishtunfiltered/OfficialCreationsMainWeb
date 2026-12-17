"""How We Work: cinematic scroll story. Markup only; motion lives in assets/js/how.js, look in assets/css/how.css."""

STEPS = [
    ("Discover", "We start with how your business earns, where it's stuck and what your customers actually do."),
    ("Strategise", "We decide what to fix first, what can wait, and how the pieces will connect."),
    ("Build", "We build in working stages, so you see progress along the way."),
    ("Evolve", "As your business changes, the foundations change with it."),
]

IC = {
    "site": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M3 9.5h18"/>',
    "mkt": '<path d="M4 10v4h3l7 4V6L7 10z"/><path d="M17.5 9.5a3.5 3.5 0 0 1 0 5"/>',
    "ops": '<circle cx="12" cy="12" r="3.2"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/>',
    "auto": '<path d="M13 3 5 14h6l-1 7 8-11h-6z"/>',
    "cx": '<circle cx="12" cy="12" r="9"/><path d="M8 14c1 1.6 2.4 2.4 4 2.4s3-.8 4-2.4M9 9.5h.01M15 9.5h.01"/>',
}


def A(i, w, h, cls="", inner="", style=""):
    return (f'<div class="a {cls}" data-a="{i}" style="width:{w}px;height:{h}px;'
            f'margin:{-h / 2:g}px 0 0 {-w / 2:g}px;{style}">{inner}</div>')


def card(label, icon, tone, n):
    return (f'<div class="card" style="--tone:{tone}"><span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true">{IC[icon]}</svg></span>'
            f'<b>{label}</b><i class="num">{n}</i></div>')


def _shop():
    wall = A("pw", 250, 140, "part", '<div class="art wall"></div>' + card("Operations", "ops", "#D9F0E3", 3))
    win = A("pwi", 104, 66, "part", '<div class="art win"><i class="sh"></i><i class="pot"></i><i class="jar"></i><i class="gift"></i><i class="glare"></i></div>'
            + card("Website", "site", "#E6DEF7", 1))
    door = A("pd", 56, 86, "part", '<div class="art door"><i class="gl"></i><i class="kn"></i></div>' + card("Automation", "auto", "#DDE7F6", 4))
    awn = A("pa", 280, 40, "part", '<div class="art awn"></div>' + card("Customer experience", "cx", "#F8DCE0", 5))
    sign = A("ps", 150, 34, "part", '<div class="art sign"><b>OPEN</b></div>' + card("Marketing", "mkt", "#FDE3A0", 2))
    shadow = A("shd", 330, 90, "shadow")
    return shadow + wall + win + door + awn + sign


def _panels():
    cust = ('<div class="pan-h"><b>Customers</b><i></i></div>'
            '<div class="rw"><i class="av"></i><u></u></div><div class="rw"><i class="av"></i><u></u></div>'
            '<div class="rw bad"><i class="av"></i><u></u></div>'
            '<span class="flag bad">Not followed up</span>')
    rev = ('<div class="pan-h"><b>Revenue</b><i></i></div>'
           '<svg viewBox="0 0 100 44" class="spark"><path d="M3 34 L20 26 L36 30 L52 14 L66 36 L82 20 L97 8" fill="none"/>'
           '<circle cx="66" cy="36" r="4.5" class="dip"/></svg><span class="flag bad">A dip</span>')
    ops = ('<div class="pan-h"><b>Operations</b><i></i></div>'
           '<div class="rw ck"><i class="bx on"></i><u></u></div><div class="rw ck"><i class="bx"></i><u></u></div>'
           '<div class="rw ck"><i class="bx"></i><u></u></div><span class="flag bad">Manual work</span>')
    ana = ('<div class="pan-h"><b>Analytics</b><i></i></div>'
           '<div class="bars"><i style="--h:34%"></i><i style="--h:52%"></i><i style="--h:40%"></i><i style="--h:78%" class="hi"></i><i style="--h:60%"></i></div>'
           '<span class="flag ok">Opportunity</span>')
    return (A("c1", 128, 92, "pan", cust) + A("c2", 128, 92, "pan", rev) + A("c3", 128, 92, "pan", ops) + A("c4", 128, 92, "pan", ana)
            + A("beam", 3, 230, "beam"))


def _net():
    ring = "M -190 0 A 190 130 0 1 1 190 0 A 190 130 0 1 1 -190 0"
    spokes = [(0, -130), (181, -40), (112, 105), (-112, 105), (-181, -40)]
    s2 = "".join(f'<path pathLength="1" class="dr" style="--d:var(--s{i})" d="M0 0 L{x} {y}"/>' for i, (x, y) in enumerate(spokes))
    road = "M -225 118 L -200 70 L -100 30 L 0 -10 L 100 -50 L 200 -90"
    l3 = ["M-150 78 C-150 110 -180 110 -180 144", "M-90 78 C-90 110 -60 110 -60 144",
          "M-30 78 C-30 120 60 100 60 144", "M30 78 C30 120 180 100 180 144",
          "M120 40 C120 100 60 100 60 144", "M180 40 C180 100 180 110 180 144"]
    s3 = "".join(f'<path id="l3p{i}" pathLength="1" class="dr" d="{d}"/>' for i, d in enumerate(l3))
    r4 = [(0, -112), (157, -35), (97, 91), (-97, 91), (-157, -35)]
    outer = [(191, -112), (191, 112), (-191, 112), (-191, -112)]
    s4 = "".join(f'<path pathLength="1" class="dr" style="--d:var(--s{i})" d="M0 0 L{x} {y}"/>' for i, (x, y) in enumerate(r4))
    s4 += "".join(f'<path pathLength="1" class="dr thin" style="--d:var(--s{i + 5})" d="M0 0 L{x} {y}"/>' for i, (x, y) in enumerate(outer))
    loop = "M -250 0 A 250 175 0 1 1 250 0 A 250 175 0 1 1 -250 0"
    return f"""<svg class="net" viewBox="-380 -260 760 520" aria-hidden="true">
<g data-a="l2"><path class="base" d="{ring}"/><path pathLength="1" class="dr" style="--d:var(--r)" d="{ring}"/>{s2}</g>
<g data-a="rm"><path class="base" d="{road}"/><path pathLength="1" class="dr road" style="--d:var(--rd)" d="{road}"/></g>
<g data-a="l3">{s3}</g>
<g data-a="l4"><path class="base" d="{loop}"/><path pathLength="1" class="dr" style="--d:var(--r)" d="{loop}"/>{s4}</g></svg>"""


def _browser():
    kids = (
        '<div class="k kn" data-a="kn"><div class="fin"><i></i><u></u><u></u><u></u><b></b></div><div class="wf"></div></div>'
        '<div class="k kc" data-a="kc"><div class="fin"><h4></h4><h4 class="s"></h4><p></p><p class="s"></p><span></span></div><div class="wf"></div></div>'
        '<div class="k ki" data-a="ki"><div class="fin"><svg viewBox="0 0 118 74"><circle cx="86" cy="24" r="14" fill="#FBB72D"/>'
        '<path d="M0 74 L38 30 L66 58 L84 44 L118 74z" fill="#6A5CE8"/><path d="M0 74 L26 52 L50 74z" fill="#12B76A"/></svg></div><div class="wf"></div></div>'
        '<div class="k kk k1" data-a="k1"><div class="fin"><i></i><u></u><u></u></div><div class="wf"></div></div>'
        '<div class="k kk k2" data-a="k2"><div class="fin"><i></i><u></u><u></u></div><div class="wf"></div></div>'
        '<div class="k kk k3" data-a="k3"><div class="fin"><i></i><u></u><u></u></div><div class="wf"></div></div>')
    br = A("br", 280, 196, "br", '<div class="bar"><i></i><i></i><i></i><u></u></div>' + kids)
    dash = A("db", 190, 140, "dboard",
             '<div class="bar"><i></i><i></i><i></i><u></u></div>'
             '<div class="kp"><i></i><i></i></div>'
             '<div class="chart"><div class="bs"><i style="--i:0"></i><i style="--i:1"></i><i style="--i:2"></i><i style="--i:3"></i><i style="--i:4"></i><i style="--i:5"></i></div>'
             '<svg viewBox="0 0 100 40" preserveAspectRatio="none"><path pathLength="1" class="ln" d="M0 34 L18 28 L34 31 L52 16 L70 20 L100 4"/></svg></div>')
    return br + dash


def _evolve():
    graph = A("o1", 120, 84, "card o card-g",
              '<b>Analytics</b><div class="bs"><i style="--i:0"></i><i style="--i:1"></i><i style="--i:2"></i><i style="--i:3"></i><i style="--i:4"></i><i style="--i:5"></i></div>'
              '<svg viewBox="0 0 100 30" preserveAspectRatio="none"><path pathLength="1" class="ln" d="M0 26 L20 20 L38 22 L58 10 L78 13 L100 2"/></svg>')
    small = "".join(A(f"o{i}", 100, 40, "card o card-s", f'<b>{t}</b>') for i, t in ((2, "New channel"), (3, "New workflow"), (4, "New market")))
    import math
    dots = ""
    for i, a in enumerate((0, 90, 180, 270, 15, 75, 105, 165, 195, 255, 285, 345)):
        x, y = 250 * math.cos(math.radians(a)), 175 * math.sin(math.radians(a))
        dots += f'<i style="--i:{i};left:{x:.0f}px;top:{y:.0f}px"></i>'
    hub = A("hub", 120, 120, "hub", '<b>Your<br>business</b>')
    hub2 = A("hb2", 124, 124, "hub2", '')
    return hub + hub2 + graph + small + f'<div class="a dots" data-a="dots">{dots}</div>'


def render(h):
    caps = "".join(
        f'<div class="hcap" data-cap="{i}"><span class="cap-n">0{i + 1}</span><h3>{t}</h3><p>{d}</p></div>'
        for i, (t, d) in enumerate(STEPS))
    rail = "".join(f'<button type="button" class="tick" data-go="{i}"><i>0{i + 1}</i><span>{t}</span></button>' for i, (t, _) in enumerate(STEPS))
    fallback = "".join(f'<li><span class="cap-n">0{i + 1}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(STEPS))
    world = (A("pl", 760, 760, "plane") + _net() + _shop() + _panels() + _browser() + _evolve()
             + "".join(A(f"pk{i}", 12, 12, "pkt") for i in range(3)))
    return f"""
<section class="sec s-how" data-how id="how-we-work"><div class="wrap">
  <h2 class="h2 how-h" data-kinetic>We understand the business before we build anything.</h2>
  <ol class="how-list">{fallback}</ol>
  <div class="how-track">
    <div class="how-pin">
      <div class="how-panel">
        <div class="how-side">
          <div class="hcaps">{caps}</div>
          <div class="rail" role="group" aria-label="Jump to a stage">{rail}<span class="rail-fill" aria-hidden="true"></span></div>
        </div>
        <div class="how-stage" role="img" aria-label="An animated story: a shopfront is analysed, becomes a connected strategy, is built into a website and dashboard, then grows into a connected business ecosystem.">
          <div class="cam" data-a="cam"><div class="world">{world}</div></div>
          <span class="how-note" aria-hidden="true">Illustration</span>
        </div>
      </div>
    </div>
  </div>
</div></section>"""

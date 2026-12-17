/* Official Creations: How We Work. One scroll position drives one timeline.
   Vanilla JS, no libraries. The page scrolls natively (position: sticky); scroll only scrubs the animation. */
(function () {
  "use strict";
  var sec = document.querySelector("[data-how]");
  if (!sec) return;
  if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  sec.classList.add("is-live");

  var track = sec.querySelector(".how-track"), pin = sec.querySelector(".how-pin"), stage = sec.querySelector(".how-stage");
  var caps = [].slice.call(sec.querySelectorAll(".hcap")), ticks = [].slice.call(sec.querySelectorAll(".tick"));
  var clamp = function (v, a, b) { return Math.max(a === undefined ? 0 : a, Math.min(b === undefined ? 1 : b, v)); };

  /* ---------- easing and tracks ---------- */
  var EASE = {
    io: function (t) { return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; },
    o: function (t) { return 1 - Math.pow(1 - t, 3); },
    b: function (t) { var c = 1.4; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); },
    l: function (t) { return t; }
  };
  var XF = { x: 1, y: 1, z: 1, rx: 1, ry: 1, rz: 1, s: 1, bb: 1 };
  var DEF = { x: 0, y: 0, z: 0, rx: 0, ry: 0, rz: 0, s: 1, bb: 0, o: 1 };
  var tracks = [];

  /* T(id, keys): keys = [[t, {prop: value, e: "io"}], ...]. A prop only moves between keys that mention it. */
  function T(id, keys) {
    var el = sec.querySelector('[data-a="' + id + '"]');
    if (!el) return;
    var props = {}, hasX = false;
    keys.forEach(function (k) {
      for (var n in k[1]) {
        if (n === "e") continue;
        (props[n] = props[n] || []).push([k[0], k[1][n], EASE[k[1].e || "io"]]);
        if (XF[n]) hasX = true;
      }
    });
    tracks.push({ id: id, el: el, props: props, hasX: hasX, svg: el instanceof SVGElement, cur: {} });
  }
  function val(list, t, def) {
    if (!list) return def;
    if (t <= list[0][0]) return list[0][1];
    var n = list.length - 1;
    if (t >= list[n][0]) return list[n][1];
    for (var i = 0; i < n; i++) {
      if (t < list[i + 1][0]) {
        var a = list[i], b = list[i + 1], u = (t - a[0]) / (b[0] - a[0]);
        return a[1] + (b[1] - a[1]) * b[2](u);
      }
    }
    return def;
  }

  /* ---------- the story ---------- */
  T("cam", [
    [0, { s: .8, rx: 16, ry: -28, rz: 0, fx: 0, fy: 0 }], [.07, { s: .92, rx: 10, ry: -18 }], [.17, { s: 1.12, rx: 6, ry: -8, fy: -8 }],
    [.24, { s: 1, rx: 8, ry: 0, fy: 0 }], [.31, { s: .9, rx: 34, ry: 0 }], [.4, { s: .94, rx: 34 }], [.48, { s: .96, rx: 3 }],
    [.52, { s: .98, rx: 3, ry: 0, fx: 0 }], [.58, { s: 1, rx: 10, ry: -26, fx: -30, fy: -10 }], [.66, { s: 1.12, rx: 6, ry: -12, fx: 0, fy: -5 }],
    [.73, { s: 1, rx: 3, ry: 8, fx: 40, fy: 10 }], [.78, { s: .9, rx: 0, ry: 0, fx: 0, fy: 0 }], [.9, { s: .82, rx: 6 }], [1, { s: .8, rx: 6, ry: 0 }]
  ]);

  T("shd", [[0, { rx: 90, y: 98, o: 0 }], [.06, { o: .9 }], [.24, { o: .9 }], [.29, { o: 0 }]]);
  T("pl", [[0, { rx: 90, y: 104, z: 0, o: 0 }], [.05, { o: .8 }], [.24, { rx: 90, y: 104, o: .8 }], [.31, { rx: 0, y: 0, z: -6, o: .7 }],
    [.46, { o: .7 }], [.52, { o: 0 }]]);

  /* shop pieces become the five nodes: enter, rest, ring, roadmap, dock, ring again */
  function node(id, c) {
    var k = [
      [c.e0, { x: c.ex, y: c.ey, z: c.ez, ry: c.ery || 0, rz: c.erz || 0, o: 0, s: 1, mm: 0, bb: 0, n: 0 }],
      [c.e0 + .012, { o: 1 }],
      [c.e1, { x: c.rest[0], y: c.rest[1], z: c.rest[2] || 0, ry: 0, rz: 0, e: "o" }],
      [.19, { o: 1 }], [.245, { o: .25 }], [.27, { o: 1, x: c.rest[0], y: c.rest[1], z: c.rest[2] || 0, s: 1, mm: 0, bb: 0 }],
      [.31, { x: c.ring[0], y: c.ring[1], z: 0, mm: 1, bb: 1 }],
      [.4, { x: c.ring[0], y: c.ring[1], s: 1 }],
      [.48, { x: c.road[0], y: c.road[1], s: .72 }],
      [.5, { x: c.road[0], y: c.road[1] }],
      [c.nn, { n: 0 }], [c.nn + .03, { n: 1 }], [.57, { n: 1 }], [.6, { n: 0 }]
    ];
    if (c.dock) {
      k.push([.57, { x: c.dock[0], y: c.dock[1], s: .6 }], [.77, { x: c.dock[0], y: c.dock[1], s: .6 }], [.9, { x: c.ring4[0], y: c.ring4[1], s: .62 }]);
    } else { /* the website node turns into the browser, then returns as a ring node */
      k.push([.5, { o: 1 }], [.54, { o: 0, x: 0, y: -112, s: .62 }], [.8, { o: 0, s: .3 }], [.86, { o: 1, s: .62 }]);
    }
    T(id, k);
  }
  node("ps", { e0: 0, e1: .055, ex: 0, ey: -340, ez: 0, rest: [0, -112, 6], ring: [181, -40], road: [-100, 30], dock: [-180, 172], ring4: [157, -35], nn: .455 });
  node("pw", { e0: 0, e1: .06, ex: 0, ey: 340, ez: 0, rest: [0, 10, 0], ring: [112, 105], road: [0, -10], dock: [-60, 172], ring4: [97, 91], nn: .465 });
  node("pwi", { e0: .02, e1: .07, ex: 460, ey: 18, ez: 0, erz: 20, rest: [60, 18, 4], ring: [0, -130], road: [-200, 70], nn: .445 });
  node("pd", { e0: .03, e1: .08, ex: -70, ey: 210, ez: 380, rest: [-66, 37, 4], ring: [-112, 105], road: [100, -50], dock: [60, 172], ring4: [-97, 91], nn: .475 });
  node("pa", { e0: .01, e1: .06, ex: -460, ey: -72, ez: 0, ery: 40, rest: [0, -72, 8], ring: [-181, -40], road: [200, -90], dock: [180, 172], ring4: [-157, -35], nn: .485 });

  /* data panels: enter from different sides, tilt into place, get flagged, then line up as an analysis board */
  function panel(id, c) {
    T(id, [
      [0, { x: c.ex, y: c.ey, z: -150, ry: c.ry * 4, o: 0, s: 1, bb: 0, f: 0 }], [c.e0, { o: 0 }], [c.e0 + .015, { o: 1 }],
      [c.e0 + .07, { x: c.rest[0], y: c.rest[1], z: 30, ry: c.ry, e: "o" }], [.19, { x: c.rest[0], y: c.rest[1], z: 30, ry: c.ry, s: 1 }],
      [.245, { x: c.grid[0], y: c.grid[1], z: 60, ry: 0, s: .8 }], [.265, { x: c.grid[0], y: c.grid[1], s: .8, o: 1 }],
      [.31, { x: 0, y: 0, z: 0, s: 0, bb: 1 }], [.315, { o: 0 }],
      [c.f0, { f: 0 }], [c.f0 + .035, { f: 1, e: "b" }]
    ]);
  }
  panel("c1", { ex: -440, ey: -130, e0: .05, ry: 18, rest: [-198, -80], grid: [-70, -52], f0: .13 });
  panel("c2", { ex: 300, ey: -330, e0: .07, ry: -18, rest: [198, -80], grid: [70, -52], f0: .145 });
  panel("c3", { ex: -300, ey: 330, e0: .09, ry: 18, rest: [-198, 70], grid: [-70, 52], f0: .16 });
  panel("c4", { ex: 460, ey: 150, e0: .11, ry: -18, rest: [198, 70], grid: [70, 52], f0: .175 });
  T("beam", [[0, { x: -140, y: 0, z: 90, o: 0 }], [.19, { o: 0 }], [.2, { o: 1 }], [.245, { x: 140, o: 1 }], [.255, { o: 0 }]]);

  /* strategy: hub, lines that draw themselves, then the roadmap */
  T("hub", [[0, { x: 0, y: 0, s: 0, o: 0, bb: 1 }], [.27, { s: 0, o: 1 }], [.3, { s: 1.15 }], [.32, { s: 1 }], [.4, { x: 0, y: 0 }],
    [.48, { x: -225, y: 118, s: .4 }], [.5, { o: 1 }], [.55, { o: 0 }]]);
  T("l2", [[0, { o: 0, r: 0, s0: 0, s1: 0, s2: 0, s3: 0, s4: 0 }], [.3, { o: 1 }], [.3, { r: 0 }], [.38, { r: 1 }],
    [.32, { s0: 0 }], [.37, { s0: 1 }], [.33, { s1: 0 }], [.38, { s1: 1 }], [.34, { s2: 0 }], [.39, { s2: 1 }], [.35, { s3: 0 }], [.4, { s3: 1 }],
    [.36, { s4: 0 }], [.41, { s4: 1 }], [.4, { o: 1 }], [.445, { o: 0 }]]);
  T("rm", [[0, { o: 0, rd: 0 }], [.42, { o: 0 }], [.43, { o: 1 }], [.42, { rd: 0 }], [.49, { rd: 1 }], [.54, { o: 1 }], [.58, { o: 0 }]]);

  /* build: browser assembles in layers, dashboard appears, automation links connect */
  T("br", [[0, { o: 0, s: .25, x: -200, y: 70, z: 0, ry: 0, bb: 0 }], [.5, { o: 0 }], [.52, { o: 1 }], [.58, { x: -60, y: -20, s: 1 }],
    [.77, { x: -60, y: -20, s: 1 }], [.88, { x: 0, y: -4, z: 5, s: .3 }]]);
  function kid(id, c) {
    T(id, [[0, { x: c.x, y: c.y, z: c.z, o: 0, w: 0 }], [.5, { o: 0 }], [.54, { o: 1 }], [.58, { x: 0, y: 0, z: c.z }], [.64, { z: c.z }], [.69, { z: 0 }],
      [c.w, { w: 0 }], [c.w + .045, { w: 1 }]]);
  }
  kid("kn", { x: 0, y: -80, z: 100, w: .6 }); kid("kc", { x: -130, y: 0, z: 70, w: .61 }); kid("ki", { x: 130, y: 0, z: 85, w: .62 });
  kid("k1", { x: 0, y: 100, z: 50, w: .63 }); kid("k2", { x: 0, y: 130, z: 70, w: .64 }); kid("k3", { x: 0, y: 160, z: 90, w: .65 });
  T("db", [[0, { o: 0, x: 260, y: 20, z: -250, s: .9, g: 0, d: 0 }], [.6, { o: 0 }], [.64, { o: 1 }], [.69, { x: 150, y: -30, z: -40, s: 1 }],
    [.77, { x: 150, y: -30, z: -40, s: 1 }], [.88, { x: 24, y: 12, z: 8, s: .22 }], [.66, { g: 0 }], [.72, { g: 1 }], [.7, { d: 0 }], [.76, { d: 1 }]]);
  T("l3", [[0, { o: 0, d: 0 }], [.64, { o: 0 }], [.65, { o: 1 }], [.64, { d: 0 }], [.73, { d: 1 }], [.76, { o: 1 }], [.8, { o: 0 }]]);
  [["pk0", "l3p0"], ["pk1", "l3p2"], ["pk2", "l3p5"]].forEach(function (p, i) {
    T(p[0], [[0, { o: 0, od: 0, bb: 0 }], [.7 + i * .01, { o: 0 }], [.71 + i * .01, { o: 1 }], [.7 + i * .01, { od: 0 }], [.76, { od: 1 }], [.765, { o: 0 }]]);
    tracks[tracks.length - 1].path = sec.querySelector("#" + p[1]);
  });

  /* evolve: foundation in the middle, systems multiply, graphs grow, everything connects */
  T("hb2", [[0, { s: 0, o: 0, x: 0, y: 0, z: -60, bb: 1 }], [.74, { o: 0 }], [.8, { s: 1.1, o: 1 }], [.84, { s: 1 }]]);
  T("l4", [[0, { o: 0, r: 0, s0: 0, s1: 0, s2: 0, s3: 0, s4: 0, s5: 0, s6: 0, s7: 0, s8: 0 }], [.8, { o: 0 }], [.82, { o: 1 }],
    [.86, { r: 0 }], [.95, { r: 1 }],
    [.82, { s0: 0 }], [.88, { s0: 1 }], [.83, { s1: 0 }], [.89, { s1: 1 }], [.84, { s2: 0 }], [.9, { s2: 1 }], [.85, { s3: 0 }], [.91, { s3: 1 }], [.86, { s4: 0 }], [.92, { s4: 1 }],
    [.88, { s5: 0 }], [.95, { s5: 1 }], [.89, { s6: 0 }], [.96, { s6: 1 }], [.9, { s7: 0 }], [.97, { s7: 1 }], [.91, { s8: 0 }], [.98, { s8: 1 }]]);
  function outer(id, x, y, t0) {
    T(id, [[0, { x: 0, y: 0, z: 0, s: 0, o: 0, bb: 1 }], [t0, { x: 0, y: 0, s: 0, o: 0 }], [t0 + .01, { o: 1 }], [t0 + .08, { x: x, y: y, s: 1, e: "b" }]]);
  }
  outer("o1", 191, -112, .84); outer("o2", 191, 112, .87); outer("o3", -191, 112, .89); outer("o4", -191, -112, .91);
  T("o1", [[.88, { g: 0, d: 0 }], [.97, { g: 1 }], [.92, { d: 0 }], [1, { d: 1 }]]);
  T("dots", [[0, { k: 0 }], [.9, { k: 0 }], [.99, { k: 1 }]]);

  /* ---------- engine ---------- */
  var cam = tracks[0];
  var base = 1, phone = false, kx = 1, net = sec.querySelector(".net");
  function fit() {
    var w = stage.clientWidth, h = stage.clientHeight;
    phone = window.innerWidth < 700;
    kx = phone ? .7 : 1;
    base = phone ? Math.min(w / 416, h / 470) : Math.min(w / 640, h / 480);
    if (net) net.style.transform = "translateZ(-2px) scaleX(" + kx + ")";
  }
  function apply(p) {
    var cs = val(cam.props.s, p, 1), crx = val(cam.props.rx, p, 0);
    if (phone) cs = Math.min(cs, p < .26 ? .86 : 1);
    cam.el.style.transform = "rotateX(" + crx.toFixed(2) + "deg) rotateY(" + val(cam.props.ry, p, 0).toFixed(2) + "deg) rotateZ(" + val(cam.props.rz, p, 0).toFixed(2) +
      "deg) scale(" + (cs * base).toFixed(4) + ") translate3d(" + (-val(cam.props.fx, p, 0) * kx).toFixed(1) + "px," + (-val(cam.props.fy, p, 0)).toFixed(1) + "px,0)";
    for (var i = 1; i < tracks.length; i++) {
      var tr = tracks[i], el = tr.el, P = tr.props, v = {};
      for (var n in P) v[n] = val(P[n], p, DEF[n] === undefined ? 0 : DEF[n]);
      if (tr.path && v.od !== undefined) {
        var L = tr.path.getTotalLength(), pt = tr.path.getPointAtLength(L * v.od);
        v.x = pt.x; v.y = pt.y; v.z = -1; tr.hasX = true;
      }
      if (v.mm !== undefined) el.classList.toggle("mph", v.mm > .97);
      if (v.o !== undefined) el.style.opacity = v.o < .01 ? 0 : v.o.toFixed(3);
      if (tr.hasX && !tr.svg) {
        /* Billboards stand off the plane by 30px; y compensates so they still sit on their plane position. */
        var zb = v.bb ? 30 * v.bb : 0, yb = zb * Math.tan(crx * Math.PI / 180);
        el.style.transform = "translate3d(" + ((v.x || 0) * kx).toFixed(1) + "px," + ((v.y || 0) + yb).toFixed(1) + "px," + ((v.z || 0) + zb).toFixed(1) + "px)" +
          (v.bb ? " rotateX(" + (-crx * v.bb).toFixed(2) + "deg)" : "") +
          " rotateX(" + (v.rx || 0).toFixed(2) + "deg) rotateY(" + (v.ry || 0).toFixed(2) + "deg) rotateZ(" + (v.rz || 0).toFixed(2) + "deg) scale(" + (v.s === undefined ? 1 : Math.max(0, v.s)).toFixed(3) + ")";
      }
      for (var q in v) if (!XF[q] && q !== "o" && q !== "od") el.style.setProperty("--" + q, v[q].toFixed(4));
    }
    /* captions and the stage rail */
    var cur = Math.min(3, Math.floor(p / .25));
    caps.forEach(function (c, i) {
      var a = i === 0 ? 1 : clamp((p - i * .25) / .025), b = i === 3 ? 1 : clamp(((i + 1) * .25 - p) / .025);
      c.style.setProperty("--o", (a * b).toFixed(3));
    });
    ticks.forEach(function (t, i) { t.classList.toggle("on", i === cur); });
  }

  var target = 0, shown = 0, raf = 0, last = 0;
  function range() { return Math.max(1, track.offsetHeight - pin.offsetHeight); }
  function pinTop() { return parseFloat(getComputedStyle(pin).top) || 0; }
  /* The story starts as the panel rises into view (a lead-in), so the shop is already assembling when it pins. */
  function measure() { var lead = window.innerHeight * .4; return clamp((pinTop() - track.getBoundingClientRect().top + lead) / (range() + lead) / .96); }
  function frame(t) {
    var dt = Math.min(.1, (t - last) / 1000 || .016); last = t;
    shown += (target - shown) * (1 - Math.exp(-dt * 9));
    if (Math.abs(target - shown) < .0004) shown = target;
    apply(shown);
    raf = shown === target ? 0 : requestAnimationFrame(frame);
  }
  function kick() { target = measure(); if (!raf) { last = performance.now(); raf = requestAnimationFrame(frame); } }
  window.addEventListener("scroll", kick, { passive: true });
  window.addEventListener("resize", function () { fit(); kick(); });
  ticks.forEach(function (t) {
    t.addEventListener("click", function () {
      var i = +t.getAttribute("data-go");
      var top = track.getBoundingClientRect().top + window.pageYOffset - pinTop() + (i * .25 + .12) * .96 * range();
      window.scrollTo({ top: top, behavior: "smooth" });
    });
  });
  fit(); shown = target = measure(); apply(shown);
  window.__how = { set: function (p) { shown = target = p; apply(p); } };
})();

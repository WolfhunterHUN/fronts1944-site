/* FRONTS 1944: the landing page as an operations map.
   - The advance: an attack arrow drawn down the page as you scroll, weaving between the sections. Crossing into a
     section stamps it "Objective N · Taken"; the last one is the call to action.
   - Reveals: headings stamp in, eyebrows type out, cards drop onto the table, the roadmap tally counts up.
   - The hero drifts away as you scroll, and a thin progress bar sits under the top bar.
   Everything is decoration: without JS, or with reduced motion, the page reads the same, only still. */
(function () {
  "use strict";
  var doc = document.documentElement;
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var main = document.querySelector("main");
  var hero = document.querySelector(".hero");
  var bands = Array.prototype.slice.call(document.querySelectorAll("main > section.band"));
  if (!main || !hero || !bands.length) return;

  var NS = "http://www.w3.org/2000/svg";
  function el(tag, attrs, parent) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }

  /* ------------------------------------------------------------------ the stamps on the sections */
  var stamps = bands.map(function (band, i) {
    var s = document.createElement("span");
    var last = i === bands.length - 1;
    s.className = "obj-stamp" + (last ? " final" : "");
    s.setAttribute("aria-hidden", "true");
    s.innerHTML = last ? "Front reached" : "Objective " + (i + 1) + " <b>&middot;</b> Taken";
    band.querySelector(".wrap").appendChild(s);
    return s;
  });

  /* ------------------------------------------------------------------ the route */
  var svg = el("svg", { "class": "advance", "aria-hidden": "true", focusable: "false" });
  var planned = el("path", { "class": "planned" }, svg);
  var taken = el("path", { "class": "taken" }, svg);
  var objs = el("g", { "class": "objs" }, svg);
  var tip = el("g", { "class": "tip" }, svg);
  el("path", { d: "M-15 -11 L4 0 L-15 11 L-9 0 Z" }, tip);
  main.insertBefore(svg, main.firstChild);

  var pts = [], cum = [], total = 0, marks = [], W = 0;

  function layout() {
    W = main.clientWidth;
    var mainTop = main.getBoundingClientRect().top + window.scrollY;
    var wrapW = Math.min(W, 1120);
    var margin = (W - wrapW) / 2;
    // wide screens: the lanes run down the middle of the empty margins; narrow ones: inside the 16 px gutter
    var left = margin > 70 ? margin / 2 : 7;
    var right = W - left;
    var top = function (n) { return n.getBoundingClientRect().top + window.scrollY - mainTop; };
    var heroBottom = top(hero) + hero.offsetHeight;
    var height = main.scrollHeight;
    svg.setAttribute("width", W);
    svg.setAttribute("height", height);
    svg.setAttribute("viewBox", "0 0 " + W + " " + height);

    pts = [[left, heroBottom + 8]];
    marks = [];
    bands.forEach(function (b, i) {
      var t = top(b), bottom = t + b.offsetHeight;
      var x = i % 2 ? right : left;
      if (i > 0) {
        // cross over to this section's lane through the gap between the sections (their padding)
        var prevX = i % 2 ? left : right;
        pts.push([prevX, t - 36]);
        pts.push([x, t + 36]);
        marks.push({ x: x, y: t + 36, i: i });
      } else {
        pts.push([x, t + 36]);
        marks.push({ x: x, y: t + 36, i: 0 });
      }
      pts.push([x, i === bands.length - 1 ? bottom - 64 : bottom - 36]);
    });

    cum = [0]; total = 0;
    for (var k = 1; k < pts.length; k++) {
      total += Math.hypot(pts[k][0] - pts[k - 1][0], pts[k][1] - pts[k - 1][1]);
      cum.push(total);
    }
    var d = "M" + pts.map(function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); }).join(" L");
    planned.setAttribute("d", d);
    taken.setAttribute("d", d);
    taken.style.strokeDasharray = total + " " + total;

    while (objs.firstChild) objs.removeChild(objs.firstChild);
    marks.forEach(function (m) {
      m.node = el("g", { "class": "obj", transform: "translate(" + m.x + " " + m.y + ")" }, objs);
      el("circle", { r: 9 }, m.node);
      el("path", { d: "M-4 0 L-1 3.5 L5 -4", "class": "tick" }, m.node);
    });
    update(true);
  }

  // the length along the route at a given height (the route only ever goes down)
  function lengthAt(y) {
    if (y <= pts[0][1]) return 0;
    for (var k = 1; k < pts.length; k++) {
      var a = pts[k - 1], b = pts[k];
      if (y <= b[1]) {
        var f = b[1] === a[1] ? 1 : (y - a[1]) / (b[1] - a[1]);
        return cum[k - 1] + f * (cum[k] - cum[k - 1]);
      }
    }
    return total;
  }
  function pointAt(len) {
    for (var k = 1; k < pts.length; k++) {
      if (len <= cum[k] || k === pts.length - 1) {
        var a = pts[k - 1], b = pts[k], seg = cum[k] - cum[k - 1] || 1;
        var f = Math.max(0, Math.min(1, (len - cum[k - 1]) / seg));
        return { x: a[0] + f * (b[0] - a[0]), y: a[1] + f * (b[1] - a[1]), ang: Math.atan2(b[1] - a[1], b[0] - a[0]) };
      }
    }
    return { x: 0, y: 0, ang: 0 };
  }

  /* ------------------------------------------------------------------ the progress bar under the top bar */
  var bar = document.createElement("div");
  bar.className = "advance-bar";
  bar.setAttribute("aria-hidden", "true");
  bar.innerHTML = "<i></i>";
  var top = document.querySelector(".site-top");
  if (top) top.appendChild(bar);

  var heroWrap = hero.querySelector(".wrap");
  var heroBg = hero.querySelectorAll(".bg");
  var ticking = false;

  function update(force) {
    ticking = false;
    var sy = window.scrollY, vh = window.innerHeight;
    var max = Math.max(1, doc.scrollHeight - vh);
    bar.firstChild.style.transform = "scaleX(" + Math.min(1, sy / max).toFixed(4) + ")";
    if (!pts.length) return;

    var mainTop = main.getBoundingClientRect().top + sy;
    var y = reduce ? Infinity : sy + vh * 0.62 - mainTop;
    if (sy >= max - 2) y = Infinity; // at the very bottom the advance always arrives
    var len = lengthAt(y);
    taken.style.strokeDashoffset = (total - len).toFixed(1);
    var p = pointAt(len);
    tip.setAttribute("transform", "translate(" + p.x.toFixed(1) + " " + p.y.toFixed(1) + ") rotate(" + (p.ang * 180 / Math.PI).toFixed(1) + ")");
    tip.style.opacity = len > 4 && len < total - 1 ? 1 : 0;

    marks.forEach(function (m) {
      var hit = y >= m.y;
      if (m.node) m.node.classList.toggle("hit", hit);
      if (!reduce) stamps[m.i].classList.toggle("hit", hit);
    });

    if (!reduce) {
      // the hero drifts away: its words rise and fade, the picture leans in
      var hp = Math.max(0, Math.min(1, sy / hero.offsetHeight));
      if (heroWrap) {
        heroWrap.style.transform = "translateY(" + (-hp * 90).toFixed(1) + "px)";
        heroWrap.style.opacity = (1 - hp * 1.3).toFixed(3);
      }
      for (var i = 0; i < heroBg.length; i++) heroBg[i].style.setProperty("--lean", (1 + hp * 0.08).toFixed(4));
    }
  }
  function onScroll() { if (!ticking) { ticking = true; window.requestAnimationFrame(function () { update(); }); } }

  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", layout);
  if ("ResizeObserver" in window) new ResizeObserver(function () { layout(); }).observe(main);
  window.addEventListener("load", layout);
  layout();

  /* ------------------------------------------------------------------ the reveals */
  if (reduce || !("IntersectionObserver" in window)) return;
  doc.classList.add("js-motion");

  function mark(sel, kind, stagger) {
    Array.prototype.forEach.call(document.querySelectorAll(sel), function (n, i) {
      n.classList.add("rv", "rv-" + kind);
      if (stagger) n.style.setProperty("--i", i % stagger);
    });
  }
  mark("main .band h2", "stamp");
  mark("main .band .eyebrow", "type");
  mark("main .band .lede", "rise");
  mark(".grid3 .card", "drop", 3);
  mark(".dossier .card", "drop");
  mark(".dossier li", "rise", 4);
  mark(".modes > div", "rise", 4);
  mark(".next li", "rise", 4);
  mark(".posts .card", "drop", 3);
  mark(".front > .card", "drop");
  mark(".last .ctas", "rise");

  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      e.target.classList.add("in");
      io.unobserve(e.target);
    });
  }, { threshold: 0.18, rootMargin: "0px 0px -6% 0px" });
  Array.prototype.forEach.call(document.querySelectorAll(".rv"), function (n) { io.observe(n); });

  // the roadmap tally counts up and its bar fills when it comes into view
  var tally = document.querySelector(".tally");
  if (tally) {
    var nums = Array.prototype.map.call(tally.querySelectorAll("b"), function (b) { return { b: b, n: +b.textContent }; });
    var segs = document.querySelectorAll(".front .bar i");
    Array.prototype.forEach.call(segs, function (s) { s.classList.add("grow"); });
    nums.forEach(function (o) { o.b.textContent = "0"; });
    var tio = new IntersectionObserver(function (es) {
      if (!es[0].isIntersecting) return;
      tio.disconnect();
      Array.prototype.forEach.call(segs, function (s) { s.classList.add("in"); });
      var t0 = performance.now();
      (function step(t) {
        var f = Math.min(1, (t - t0) / 1100), ease = 1 - Math.pow(1 - f, 3);
        nums.forEach(function (o) { o.b.textContent = Math.round(o.n * ease); });
        if (f < 1) window.requestAnimationFrame(step);
      })(t0);
    }, { threshold: 0.6 });
    tio.observe(tally);
  }
})();

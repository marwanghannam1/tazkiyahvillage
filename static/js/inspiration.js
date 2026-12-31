// Inspiration page, matching friendofallah.com/inspiration: a button flips through FLIPS badges and settles on a Name.
// Addresses like /inspiration#name open that Name; /inspiration#reflected opens the list of Names ticked on this device.
(function () {
  var N = window.NAMES, SH = window.SHEETS, FLIPS = 7, KEY = "tv_reflected_v1", cur = -1, busy = false, shown = {};
  var $ = function (id) { return document.getElementById(id); }, card = $("card"), list = $("list"), page = $("page");
  var calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var el = TV.el, badge = TV.badge, celebrate = TV.celebrate;
  function add(p) { for (var i = 1; i < arguments.length; i++) p.appendChild(typeof arguments[i] === "string" ? document.createTextNode(arguments[i]) : arguments[i]); return p; }
  function rtl(n) { n.lang = "ar"; n.dir = "rtl"; return n; }
  function link(c, x, h) { var a = el("a", c, x); a.href = h; a.target = "_blank"; a.rel = "noopener"; return a; }
  function copy(txt, btn, label) {
    var ok = function () { btn.textContent = "Copied ✓"; setTimeout(function () { btn.textContent = label; }, 2000); };
    var old = function () { var t = el("textarea"); t.value = txt; t.style.cssText = "position:fixed;opacity:0"; document.body.appendChild(t); t.select(); try { document.execCommand("copy"); ok(); } catch (e) {} t.remove(); };
    if (navigator.clipboard && isSecureContext) navigator.clipboard.writeText(txt).then(ok, old); else old();
  }

  // ---- one Name ----
  function face(b) { $("big").innerHTML = badge(b, "en"); $("tr").textContent = b.tr; $("en-t").textContent = b.en; }   // the part that flips
  function show(i) {
    cur = i; var b = N[i], sh = SH[b.n] || [], box = $("tasks"), ul = $("ways");
    face(b); $("say").textContent = "“" + b.say + "”";
    $("ayah").hidden = !b.e; $("ayah-ar").textContent = b.ea || ""; $("ayah-ar").hidden = !b.ea; $("ayah-en").textContent = b.e; $("ayah-r").textContent = b.r;
    $("major").hidden = !b.ev; $("ev").innerHTML = "";
    if (b.ev) {   // a starter Name: the major sin it guards against, and the evidences
      $("major-p").innerHTML = ""; add($("major-p"), b.tr + " guards against a major sin: ", el("b", null, b.sin.charAt(0).toLowerCase() + b.sin.slice(1)), ". Allah promises that if we avoid the major sins, He will forgive our lesser ones.");
      b.ev.forEach(function (x) { var d = add(el("div", "evi"), rtl(el("p", null, x[1])), el("p", null, x[2])); if (x[3]) d.appendChild(el("p", "evn", x[3])); d.appendChild(el("p", "src", x[0])); $("ev").appendChild(d); });
    }
    $("ways-h").textContent = b.tr === "Dhikr" ? "5 ways to remember Allah today" : "5 ways to reflect " + b.tr + " (" + b.en + ") today";
    ul.innerHTML = ""; b.w.forEach(function (w) { ul.appendChild(add(el("li"), el("b", "iw-" + w[0].toLowerCase().split(" ")[0], w[0]), el("p", null, w[1]))); });
    $("ways-box").hidden = !b.w.length; $("sheets").hidden = !sh.length; box.innerHTML = "";
    sh.forEach(function (s) {   // one box per tick sheet, worded exactly as on the sheet
      var d = add(el("section", "task"), el("p", "stg", s.st === s.h ? s.k : s.st + ": " + s.k), el("h4", null, s.h));
      s.t.forEach(function (t) { var w = add(el("div", "item"), el("b", null, t[0])); t[1].forEach(function (x) { w.appendChild(el("p", null, x)); }); d.appendChild(w); });
      if (s.w) { var y = add(el("div", "why"), el("b", null, s.w[0]), el("p", null, s.w[1])); if (s.w[2]) y.appendChild(el("p", "q", "“" + s.w[2] + "”")); d.appendChild(y); }
      var ls = el("p", "langs"); ls.appendChild(link(null, "Open this sheet (page " + s.pg + ")", s.u));
      (s.tl || []).forEach(function (x) { ls.appendChild(link(null, x[0], x[1])); }); d.appendChild(ls); box.appendChild(d);
    });
    $("print").href = b.p; $("fill").href = "/challenge#" + b.id; $("print").setAttribute("aria-label", "Print the " + b.tr + " poster (PDF)");
    paint(); root(b);
    try { history.replaceState(null, "", "#" + b.id); } catch (e) {}
  }
  function pick(not) { var k; do { k = Math.floor(Math.random() * N.length); } while (not.indexOf(N[k].tr) >= 0); not.push(N[k].tr); return k; }
  function toCard() { card.scrollIntoView({ behavior: calm ? "auto" : "smooth", block: "start" }); }
  $("go").addEventListener("click", function () {
    if (busy) return;
    var used = cur < 0 ? [] : [N[cur].tr], n = 0, go = this;
    if (calm) { show(pick(used)); return; }
    busy = true; go.setAttribute("aria-disabled", "true"); card.setAttribute("aria-busy", "true"); card.classList.remove("landed"); card.classList.add("flipping");
    (function flip() {   // seven quick Names, each a little slower, then the final one
      if (n++ < FLIPS) { face(N[pick(used)]); card.dataset.flips = n; setTimeout(flip, 90 + n * 30); return; }
      show(pick(used)); card.classList.remove("flipping"); card.classList.add("landed"); card.removeAttribute("aria-busy"); go.removeAttribute("aria-disabled"); busy = false;
      var top = card.getBoundingClientRect().top; if (top < 0 || top > innerHeight * .6) toCard();
    })();
  });
  $("share").addEventListener("click", function () { copy(location.href, this, "Copy a link to this Name"); });

  // ---- the Name's root in the Qur'an ----
  var RC = {};
  function root(b) {
    var box = $("root"), body = $("root-b"), rt = b.rt || ""; box.dataset.rt = rt; box.hidden = $("root-t").hidden = !rt; body.innerHTML = ""; if (!rt) return;
    $("root-h").textContent = "The root of " + b.tr + " in the Qur'an";
    var put = function (d) { if (box.dataset.rt === rt) { body.innerHTML = ""; fill(body, d, b); } };
    if (RC[rt]) return put(RC[rt]);
    body.textContent = "Loading…";
    fetch("/roots/" + rt + ".json").then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) { RC[rt] = d; put(d); })
      .catch(function () { if (box.dataset.rt === rt) body.textContent = "The ayahs didn't load. Check your connection, then choose this Name again."; });
  }
  function words(v) { var p = rtl(el("p", "q-ar")); v.w.forEach(function (w, i) { add(p, el("span", v.h.indexOf(i + 1) >= 0 ? "hl" : "", w), " "); }); return p; }
  function full(p, v) {   // Arabic, English and a copy button
    var c = el("button", "cp", "Copy ayah"); c.type = "button"; c.setAttribute("aria-label", "Copy ayah " + v.k + " in Arabic and English");
    c.addEventListener("click", function () { copy(v.w.join(" ") + " \uFD3F" + v.k.split(":")[1] + "\uFD3E\n" + v.t + "\n(Qur'an " + v.k + ", Saheeh International)", c, "Copy ayah"); });
    return add(p, words(v), el("p", null, v.t), c);
  }
  function pill(v, pans) {
    var b = el("button", "pill", v.k), pan; b.type = "button"; b.setAttribute("aria-expanded", "false"); b.setAttribute("aria-label", "Show ayah " + v.k);
    b.addEventListener("click", function () { if (!pan) { pan = full(el("div", "pan"), v); pan.hidden = true; pans.appendChild(pan); } pan.hidden = !pan.hidden; b.setAttribute("aria-expanded", String(!pan.hidden)); });
    return b;
  }
  function fill(box, d, b) {
    var times = d.n === 1 ? "once" : d.n === 2 ? "twice" : d.n + " times", VK = {}, ul = el("ul", "themes");
    d.forms.forEach(function (f) { f.v.forEach(function (v) { VK[v.k] = v; }); });
    box.appendChild(el("p", null, (d.intro || "").replace(/^(The root [^A-Za-z]+?)( is | means )/, "$1, which appears " + times + " in the Qur'an,$2")));
    (d.themes || []).forEach(function (x, i) {   // each meaning, with its ayahs as small buttons in the sentence
      var pans = el("div"), li = add(el("li"), el("b", null, x[0]), ": "), s = x[1], marks = [], at = 0;
      ((d.tk || [])[i] || []).forEach(function (r) {
        if (r[1] === "ref") { var m = new RegExp("(^|[^\\d:])" + r[0] + "(?![\\d:])").exec(s); if (m) { var p = m.index + m[1].length, l = r[0].length; if (s.charAt(p - 1) === "(" && s.charAt(p + l) === ")") { p--; l += 2; } marks.push([p, r[0], l]); return; } }
        if (r[1] === "quote" && r[2]) { var q = s.indexOf(r[2]); if (q >= 0) { var e = q + r[2].length; if (/['"\u201d\u2019]/.test(s.charAt(e))) e++; marks.push([e, r[0], 0]); return; } }
        marks.push([s.length, r[0], 0]);
      });
      marks.sort(function (a, c) { return a[0] - c[0]; }).forEach(function (m) { add(li, s.slice(at, m[0]) + (m[2] ? "" : " ")); at = m[0] + m[2]; if (VK[m[1]]) li.appendChild(pill(VK[m[1]], pans)); });
      ul.appendChild(add(li, s.slice(at), pans));
    });
    box.appendChild(ul);
    box.appendChild(add(el("h3", null, "Every ayah with the root of " + b.tr + " "), rtl(el("span", "rt", d.root))));
    var a = Object.keys(VK).length;
    box.appendChild(el("p", null, "This is the complete list, not a selection: " + (d.n === 1 ? "the only time" : "all " + d.n + " times") + " this root appears in the Qur'an" + (a !== d.n ? " (in " + a + " ayah" + (a === 1 ? "" : "s") + ")" : "") + (d.forms.length > 1 ? ", grouped by word form" : "") + ". Tap a heading to see its ayahs, then tap an ayah to read it in full."));
    d.forms.forEach(function (f) {
      var fd = el("details", "form"), sm = add(el("summary"), el("b", null, f.l || (f.m ? f.m.charAt(0).toUpperCase() + f.m.slice(1) : f.f)), el("span", "cnt", f.v.length === 1 ? "1 ayah" : f.v.length + " ayahs"));
      if (f.r) sm.appendChild(el("span", "life", "In your life: " + f.r));
      sm.appendChild(el("small", null, f.f.replace(/\s*\((form [IVX]+)\)/, " $1") + ", " + f.x)); fd.appendChild(sm);
      fd.addEventListener("toggle", function () {   // ayahs are only built when opened, so long lists stay quick
        if (!fd.open || fd.children.length > 1) return;
        f.v.forEach(function (v) {
          var it = el("details", "one"), s2 = el("summary"), g = v.g || v.s || "";
          if (v.a && v.a.length) { var sa = rtl(el("span", "q-ar")); v.a.forEach(function (w) { add(sa, el("span", w[1] ? "hl" : "", w[0]), " "); }); s2.appendChild(sa); }
          add(s2, el("b", null, v.k), el("span", null, g.charAt(0).toUpperCase() + g.slice(1))); it.appendChild(s2); fd.appendChild(full(it, v));
        });
      });
      box.appendChild(fd);
    });
    box.appendChild(el("p", "src", "Root list from corpus.quran.com. Translation: " + d.tr + "."));
  }

  // ---- "Reflected for a day" ticks, kept on this device ----
  var ids = {}, done; N.forEach(function (b) { ids[b.id] = 1; });
  try { done = new Set(JSON.parse(localStorage.getItem(KEY) || "[]").filter(function (x) { return ids[x]; })); } catch (e) { done = new Set(); }
  function toggle(b) { if (done.has(b.id)) done.delete(b.id); else { done.add(b.id); celebrate(); } try { localStorage.setItem(KEY, JSON.stringify(Array.from(done))); } catch (e) {} }
  function paint() { $("tick").setAttribute("aria-checked", String(done.has(N[cur].id))); $("count").textContent = done.size; }
  $("tick").addEventListener("click", function () { if (!busy) { toggle(N[cur]); paint(); } });
  function rows() {
    var ul = $("list-ul"); ul.innerHTML = ""; $("list-n").textContent = done.size;
    N.forEach(function (b, i) {
      if (!done.has(b.id) && !shown[b.id]) return; shown[b.id] = 1;   // an unticked Name stays until you leave, so it can be ticked again
      var t = el("button", "tick", "✓"), a = el("a"), li = el("li"); t.type = "button"; t.setAttribute("role", "checkbox"); t.setAttribute("aria-checked", String(done.has(b.id))); t.setAttribute("aria-label", "Reflected " + b.tr + " for a day");
      t.addEventListener("click", function () { toggle(b); t.setAttribute("aria-checked", String(done.has(b.id))); $("list-n").textContent = done.size; });
      a.href = "#" + b.id; a.innerHTML = badge(b, "l" + i); add(a, add(el("span"), el("b", null, b.tr), el("small", null, b.en)));
      a.addEventListener("click", function (e) { e.preventDefault(); close(i); }); ul.appendChild(add(li, t, a));
    });
    $("list-0").hidden = !!ul.children.length;
  }
  function open() { if (busy) return; shown = {}; rows(); page.hidden = true; list.hidden = false; try { history.replaceState(null, "", "#reflected"); } catch (e) {} list.scrollIntoView({ block: "start" }); $("list-h").focus({ preventScroll: true }); }
  function close(i) { list.hidden = true; page.hidden = false; show(typeof i === "number" ? i : cur); card.scrollIntoView({ block: "start" }); }
  $("count-b").addEventListener("click", open); document.querySelectorAll(".back").forEach(function (b) { b.addEventListener("click", function () { close(); }); });
  // ---- start ----
  $("names-b").addEventListener("click", function () { var n = $("names"); n.hidden = !n.hidden; this.setAttribute("aria-expanded", String(!n.hidden)); this.textContent = n.hidden ? "Show all the Names" : "Hide the Names"; });
  document.querySelectorAll(".all button").forEach(function (b) { b.addEventListener("click", function () { if (!busy) { show(+b.dataset.i); toCard(); } }); });
  function hash() { var h; try { h = decodeURIComponent(location.hash.slice(1)); } catch (e) { h = ""; } return h; }
  function find(h) { return h ? N.findIndex(function (b) { return b.id === h; }) : -1; }
  var h = hash(), i = find(h); show(i >= 0 ? i : pick([])); page.hidden = false; if (h === "reflected") open();
  addEventListener("hashchange", function () { var h = hash(), k = find(h); if (busy) return; if (h === "reflected") open(); else if (k >= 0) { close(k); } });
})();

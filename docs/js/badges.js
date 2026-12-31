// Badges page: search box, the list of badges achieved, and earned badges remembered on this device only.
(function () {
  var KEY = "tv_badges", items = [].slice.call(document.querySelectorAll(".stage li")), got;
  try { got = new Set(JSON.parse(localStorage.getItem(KEY) || "[]")); } catch (e) { got = new Set(); }
  function count() {
    var all = new Set(items.map(function (li) { return li.dataset.id; })), n = 0; all.forEach(function (id) { if (got.has(id)) n++; });   // a starter Name is on the page twice but counts once
    document.getElementById("n").textContent = n;
    document.getElementById("bar").style.width = n / all.size * 100 + "%";
  }
  function title(li) { return li.querySelector(".open").getAttribute("aria-label").replace(/: open this Name$/, ""); }
  function share(li, extra) { try { localStorage.setItem("tv_share", title(li) + extra); } catch (e) {} }   // fills in the achievers page email
  var wonB = document.getElementById("won-b"), won = document.getElementById("won");
  function add(p, tag, text) { var x = document.createElement(tag); if (text) x.textContent = text; p.appendChild(x); return x; }
  function wonList() {   // every badge achieved, newest first, with the days and date when it came from a challenge
    var ul = document.getElementById("won-ul"), fill = {}; ul.innerHTML = "";
    try { fill = (JSON.parse(localStorage.getItem("tv_fill_v1")) || {}).b || {}; } catch (e) {}
    Array.from(got).reverse().forEach(function (id) {
      var src = items.find(function (li) { return li.dataset.id === id; }); if (!src) return;
      var r = fill[id], t = title(src), i = t.indexOf(", "), li = add(ul, "li"), a = add(li, "a"), s, m;
      a.href = "/inspiration#" + id; a.appendChild(src.querySelector("svg").cloneNode(true));
      s = add(a, "span"); add(s, "b", t.slice(0, i)); add(s, "small", t.slice(i + 2)); if (r && r.f) add(s, "small", r.d + " days, completed " + r.f);
      m = add(li, "a", "Share it"); m.className = "won-s"; m.href = "/achievers#share"; m.setAttribute("aria-label", "Share " + t);
      m.addEventListener("click", function () { share(src, r && r.f ? " (" + r.d + " days)" : ""); });
    });
    document.getElementById("won-0").hidden = !!ul.children.length;
  }
  wonB.addEventListener("click", function () {
    var open = won.hidden; if (open) wonList(); won.hidden = !open; wonB.setAttribute("aria-expanded", open); wonB.textContent = open ? "Hide my badges" : "See the badges I’ve achieved";
  });
  function paint(li) {
    var on = got.has(li.dataset.id), b = li.querySelector(".earn");
    li.classList.toggle("on", on); b.setAttribute("aria-pressed", on); b.textContent = on ? "✓ Earned" : "I've earned this";
    var a = li.querySelector(".tell");
    if (on && !a) {
      a = document.createElement("a"); a.className = "print tell"; a.href = "/achievers#share"; a.textContent = "Share it"; li.appendChild(a);
      a.addEventListener("click", function () { share(li, ""); });
    } else if (!on && a) a.remove();
  }
  items.forEach(function (li) {
    paint(li);
    li.querySelector(".earn").addEventListener("click", function () {
      var id = li.dataset.id;
      if (got.has(id)) got.delete(id); else { got.add(id); li.classList.remove("pop"); void li.offsetWidth; li.classList.add("pop"); }
      try { localStorage.setItem(KEY, JSON.stringify(Array.from(got))); } catch (e) {}
      items.forEach(function (x) { if (x.dataset.id === id) paint(x); }); count(); if (!won.hidden) wonList();
    });
  });
  count();
  var plain = function (s) { return s.normalize("NFD").replace(/[\u0300-\u036f'’ʿʾ\s-]/g, "").toLowerCase(); };
  items.forEach(function (li) { li._q = plain(li.dataset.q + " " + ((li.closest(".grp").querySelector("h3") || {}).textContent || "") + " " + li.closest(".stage").id); });
  document.getElementById("q").addEventListener("input", function () {
    var q = plain(this.value.trim()), any = false;
    items.forEach(function (li) { li.hidden = li._q.indexOf(q) < 0; any = any || !li.hidden; });
    document.querySelectorAll(".grp, .stage").forEach(function (g) { g.hidden = !g.querySelector("li:not([hidden])"); });
    document.getElementById("none").hidden = any;
  });
})();

// Badges page: search box, and earned badges remembered on this device only.
(function () {
  var KEY = "tv_badges", items = [].slice.call(document.querySelectorAll(".stage li")), got;
  try { got = new Set(JSON.parse(localStorage.getItem(KEY) || "[]")); } catch (e) { got = new Set(); }
  function count() {
    var n = items.filter(function (li) { return got.has(li.dataset.id); }).length;
    document.getElementById("n").textContent = n;
    document.getElementById("bar").style.width = n / items.length * 100 + "%";
  }
  function paint(li) {
    var on = got.has(li.dataset.id), b = li.querySelector(".earn");
    li.classList.toggle("on", on); b.setAttribute("aria-pressed", on); b.textContent = on ? "✓ Earned" : "I've earned this";
    var a = li.querySelector(".tell");
    if (on && !a) {
      a = document.createElement("a"); a.className = "print tell"; a.href = "/achievers#share"; a.textContent = "Share it"; li.appendChild(a);
      a.addEventListener("click", function () { try { localStorage.setItem("tv_share", li.querySelector(".open").getAttribute("aria-label").replace(/: open this Name$/, "")); } catch (e) {} });
    } else if (!on && a) a.remove();
  }
  items.forEach(function (li) {
    paint(li);
    li.querySelector(".earn").addEventListener("click", function () {
      var id = li.dataset.id;
      if (got.has(id)) got.delete(id); else { got.add(id); li.classList.remove("pop"); void li.offsetWidth; li.classList.add("pop"); }
      try { localStorage.setItem(KEY, JSON.stringify(Array.from(got))); } catch (e) {}
      paint(li); count();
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

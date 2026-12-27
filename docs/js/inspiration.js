// Inspiration page: one Name for today (the same for everyone that day), a button for another, and links like /inspiration#name.
(function () {
  var N = window.NAMES, card = document.getElementById("card"), cur = -1;
  function el(t, c, x) { var n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return "&#" + c.charCodeAt(0) + ";"; }); }
  function badge(b) {
    var L = b.ar.replace(/[\u064b-\u065f\u0670\u06e1]/g, "").length, T = b.tr.length;
    var a = L <= 7 ? 44 : L <= 9 ? 38 : L <= 12 ? 31 : L <= 16 ? 25 : 19, t = T <= 11 ? 18 : T <= 15 ? 15 : T <= 20 ? 12.5 : 10.5;
    return '<svg class="star" viewBox="0 0 260 260" aria-hidden="true"><radialGradient id="en" cx="45%" cy="35%"><stop offset="0" stop-color="' + b.c[0] + '"/><stop offset="1" stop-color="' + b.c[1] + '"/></radialGradient>' +
      '<use href="#so" fill="url(#gold)"/><use href="#si" fill="url(#en)"/><use href="#si" fill="url(#girih)"/><circle cx="130" cy="130" r="76" fill="none" stroke="url(#gold)" stroke-width="2.5"/><circle cx="130" cy="130" r="70" fill="rgba(0,0,0,.25)"/>' +
      '<text x="130" y="129" class="sa" font-size="' + a + '" fill="url(#gold)">' + esc(b.ar) + '</text><text x="130" y="178" class="st" font-size="' + t + '">' + esc(b.tr) + "</text></svg>";
  }
  function show(i, move) {
    cur = i; var b = N[i], d = b.tr === "Dhikr"; card.innerHTML = "";
    var big = el("div", "big"); big.innerHTML = badge(b); card.appendChild(big);
    card.appendChild(el("h2", null, b.tr)); card.appendChild(el("p", "en", b.en));
    card.appendChild(el("p", "say", "“" + b.say + "”"));
    var go = el("button", "btn", "Show me another Name"); go.type = "button";
    go.addEventListener("click", function () { var k; do { k = Math.floor(Math.random() * N.length); } while (k === cur || N[k].tr === b.tr); show(k); card.querySelector("button").focus({ preventScroll: true }); });
    card.appendChild(go);
    if (b.e) {
      var f = el("figure", "ayah"); if (b.ea) { var ar = el("p", null, b.ea); ar.lang = "ar"; ar.dir = "rtl"; f.appendChild(ar); }
      f.appendChild(el("blockquote", null, b.e)); f.appendChild(el("figcaption", null, b.r)); card.appendChild(f);
    }
    if (b.w.length) {
      card.appendChild(el("h3", null, d ? "Five ways to remember Allah today" : "Five ways to reflect " + b.tr + " today"));
      var ul = el("ul", "ways"); b.w.forEach(function (w) { var li = el("li"); li.appendChild(el("b", null, w[0])); li.appendChild(el("p", null, w[1])); ul.appendChild(li); }); card.appendChild(ul);
    }
    var bt = el("div", "btns"), p = el("a", "btn", "Print the badge poster"), m = el("a", "btn light", "Study this Name in depth");
    p.href = b.p; m.href = "https://friendofallah.com/inspiration#" + b.id; p.target = m.target = "_blank"; p.rel = m.rel = "noopener";
    bt.appendChild(p); bt.appendChild(m); card.appendChild(bt);
    try { history.replaceState(null, "", "#" + b.id); } catch (e) {}
    if (move) card.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
  }
  function fromHash() { var h = decodeURIComponent(location.hash.slice(1)); return h ? N.findIndex(function (b) { return b.id === h; }) : -1; }
  var now = new Date(), day = Math.floor(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()) / 864e5), i = fromHash();
  show(i >= 0 ? i : day * 47 % N.length);
  addEventListener("hashchange", function () { var k = fromHash(); if (k >= 0 && k !== cur) show(k, true); });
  document.querySelectorAll(".all button").forEach(function (b) { b.addEventListener("click", function () { show(+b.dataset.i, true); }); });
})();

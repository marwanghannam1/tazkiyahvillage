// Shared by the inspiration and challenge pages: small element helper, badge drawing, confetti.
window.TV = (function () {
  function el(t, c, x) { var n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return "&#" + c.charCodeAt(0) + ";"; }); }
  function badge(b, id, blank) {   // blank = the uncoloured badge that fills up
    var L = b.ar.replace(/[\u064b-\u065f\u0670\u06e1]/g, "").length, T = b.tr.length;
    var a = L <= 7 ? 44 : L <= 9 ? 38 : L <= 12 ? 31 : L <= 16 ? 25 : 19, t = T <= 11 ? 18 : T <= 15 ? 15 : T <= 20 ? 12.5 : 10.5;
    return '<svg class="star" viewBox="0 0 260 260" aria-hidden="true"><radialGradient id="' + id + '" cx="45%" cy="35%"><stop offset="0" stop-color="' + b.c[0] + '"/><stop offset="1" stop-color="' + b.c[1] + '"/></radialGradient>' +
      '<use href="#so" fill="' + (blank ? "#d9cde4" : "url(#gold)") + '"/><use href="#si" fill="' + (blank ? "#fff" : "url(#" + id + ")") + '"/><use href="#si" fill="url(#girih)"/><circle cx="130" cy="130" r="76" fill="none" stroke="url(#gold)" stroke-width="2.5"/><circle cx="130" cy="130" r="70" fill="' + (blank ? "#f6f0fb" : "rgba(0,0,0,.25)") + '"/>' +
      '<text x="130" y="129" class="sa" font-size="' + a + '" fill="url(#gold)">' + esc(b.ar) + '</text><text x="130" y="178" class="st" font-size="' + t + '">' + esc(b.tr) + "</text></svg>";
  }
  function celebrate() {
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    var cv = el("canvas", "conf"); cv.setAttribute("aria-hidden", "true"); document.body.appendChild(cv);
    var W = cv.width = innerWidth, H = cv.height = innerHeight, x = cv.getContext("2d"), P = [], C = ["#5a2487", "#7a3bb0", "#e9bf62", "#b9822f", "#f1d184"], t0 = performance.now();
    for (var i = 0; i < Math.min(140, W / 3); i++) P.push({ x: Math.random() * W, y: -20 - Math.random() * H * .6, s: 2 + Math.random() * 3, r: 7 + Math.random() * 6, a: Math.random() * 6, c: C[i % 5] });
    (function f(t) {
      t = Math.max(0, t - t0); x.clearRect(0, 0, W, H); x.globalAlpha = Math.max(0, Math.min(1, (2600 - t) / 600));
      P.forEach(function (p) { p.y += p.s; p.a += .06; x.save(); x.translate(p.x + Math.sin(p.a) * 12, p.y); x.rotate(p.a); x.fillStyle = p.c; x.fillRect(-p.r / 2, -p.r / 3, p.r, p.r * .66); x.restore(); });
      if (t < 2600) requestAnimationFrame(f); else cv.remove();
    })(t0);
  }
  return { el: el, badge: badge, celebrate: celebrate };
})();

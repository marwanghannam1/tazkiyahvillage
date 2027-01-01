// Draws the certificate as one portrait picture (1240 x 1754, A4 shape). Everything happens on the visitor's own device.
window.CERT = (function () {
  var W = 1240, H = 1754, SERIF = '"Source Serif 4", Georgia, serif', SCRIPT = '"Kaushan Script", cursive', cache = {};
  function load(src) {
    return cache[src] || (cache[src] = new Promise(function (ok, no) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = function () { delete cache[src]; no(new Error(src)); }; i.src = src; }));
  }
  function gold(x, a, b, c, d) { var g = x.createLinearGradient(a, b, c, d);[[0, "#fff3c4"], [.35, "#e9bf62"], [.6, "#b9822f"], [.85, "#f1d184"], [1, "#9b6a24"]].forEach(function (s) { g.addColorStop(s[0], s[1]); }); return g; }
  function poly(x, id) { var p = document.getElementById(id).getAttribute("points").trim().split(/[\s,]+/).map(Number); x.beginPath(); for (var i = 0; i < p.length; i += 2) x[i ? "lineTo" : "moveTo"](p[i], p[i + 1]); x.closePath(); }
  function star(x, b, cx, cy, size, words) {   // same badge as TV.badge, drawn on the picture
    var k = size / 260, g; x.save(); x.translate(cx - size / 2, cy - size / 2); x.scale(k, k); x.shadowColor = "transparent"; g = gold(x, 6, 6, 254, 254);
    x.save(); x.shadowColor = "rgba(40,20,60,.4)"; x.shadowBlur = 14 * k; x.shadowOffsetY = 6 * k; poly(x, "so"); x.fillStyle = g; x.fill(); x.restore();
    var r = x.createRadialGradient(119, 96, 0, 130, 130, 114); r.addColorStop(0, b.c[0]); r.addColorStop(1, b.c[1]); poly(x, "si"); x.fillStyle = r; x.fill();
    if (words) {
      x.save(); x.clip(); x.strokeStyle = "rgba(244,213,141,.14)"; x.lineWidth = 1;
      for (var i = 0; i < 260; i += 20) for (var j = 0; j < 260; j += 20) { x.beginPath();[[10, 0], [13, 7], [20, 10], [13, 13], [10, 20], [7, 13], [0, 10], [7, 7]].forEach(function (p, n) { x[n ? "lineTo" : "moveTo"](i + p[0], j + p[1]); }); x.closePath(); x.stroke(); }
      x.restore();
      x.beginPath(); x.arc(130, 130, 86, 0, 7); x.fillStyle = "rgba(0,0,0,.34)"; x.fill(); x.strokeStyle = g; x.lineWidth = 2.5; x.stroke();
      // the writing is as large as the circle allows: Arabic in the upper part, English below it
      var z = 76, m; x.textAlign = "center"; x.textBaseline = "alphabetic"; x.direction = "rtl";
      do { x.font = "700 " + z + "px Amiri, serif"; m = x.measureText(b.ar); } while ((m.width > 148 || m.actualBoundingBoxAscent + m.actualBoundingBoxDescent > 88) && --z > 16);
      m.g = x.createLinearGradient(60, 66, 200, 152); m.g.addColorStop(0, "#fff6d6"); m.g.addColorStop(.5, "#f7d27c"); m.g.addColorStop(1, "#ffecb0"); x.fillStyle = m.g; x.fillText(b.ar, 130, 109 + (m.actualBoundingBoxAscent - m.actualBoundingBoxDescent) / 2);
      z = 25; x.direction = "ltr"; do x.font = "700 " + z + "px " + SERIF; while (x.measureText(b.tr).width > 126 && (z -= .5) > 9);
      x.fillStyle = "#fff4d2"; x.fillText(b.tr, 130, 180);
    }
    x.restore();
  }
  function wrap(x, t, max) { var out = [], l = ""; t.split(" ").forEach(function (w) { var n = l ? l + " " + w : w; if (l && x.measureText(n).width > max) { out.push(l); l = w; } else l = n; }); out.push(l); return out; }
  function from(c) { return "from " + (/^(United |British Virgin|US Virgin|Netherlands|Philippines|Maldives|Bahamas|Gambia|Comoros|Seychelles|Dominican|Central African|Democratic|Republic|Federated|Isle of)|Islands$|^Vatican/.test(c) && !/^The /i.test(c) ? "the " : "") + c; }
  // d: { b: Name, who, flag: country code or "", country, days, date } -> JPEG blob
  function draw(d) {
    var b = d.b, fonts = ['700 44px Amiri', '400 90px "Kaushan Script"', '400 40px "Source Serif 4"', '700 40px "Source Serif 4"', 'italic 400 40px "Source Serif 4"'];
    var safe = function (p) { return p.catch(function () { return null; }); };   // a missing picture or font must not stop the certificate
    return Promise.all([safe(load("/img/" + b.bg)), d.flag ? safe(load("/flags/" + d.flag + ".svg")) : null].concat(fonts.map(function (f) { return safe(document.fonts.load(f, f.indexOf("Amiri") > 0 ? b.ar : d.who + "Aā")); }))).then(function (r) {
      var c = document.createElement("canvas"), x = c.getContext("2d"), bg = r[0], flag = r[1], dark = b.c[1], g, s; c.width = W; c.height = H;
      x.fillStyle = "#eef6ef"; x.fillRect(0, 0, W, H);
      if (bg) { s = Math.max(W / bg.width, H / bg.height); x.drawImage(bg, (W - bg.width * s) / 2, (H - bg.height * s) / 2, bg.width * s, bg.height * s); }
      g = x.createLinearGradient(0, 0, 0, H);[[0, .22], [.18, .3], [.56, .34], [.63, .62], [.76, .7], [.92, .7], [1, .4]].forEach(function (p) { g.addColorStop(p[0], "rgba(255,255,255," + p[1] + ")"); }); x.fillStyle = g; x.fillRect(0, 0, W, H);
      // border in the badge's own colours
      g = x.createLinearGradient(0, 0, W, H); g.addColorStop(0, b.c[0]); g.addColorStop(.5, dark); g.addColorStop(1, b.c[0]);
      x.strokeStyle = g; x.lineWidth = 44; x.strokeRect(22, 22, W - 44, H - 44); x.strokeStyle = gold(x, 0, 0, W, H); x.lineWidth = 7; x.strokeRect(47, 47, W - 94, H - 94); x.strokeStyle = b.c[0]; x.lineWidth = 3; x.strokeRect(64, 64, W - 128, H - 128);
      [[62, 62], [W - 62, 62], [62, H - 62], [W - 62, H - 62]].forEach(function (p) { star(x, b, p[0], p[1], 104); });
      x.textAlign = "center"; x.textBaseline = "alphabetic"; x.shadowColor = "rgba(255,255,255,.95)"; x.shadowBlur = 16;
      function fit(t, style, size, fam, max) { do x.font = style + " " + size + "px " + fam; while (x.measureText(t).width > max && (size -= 2) > 20); return size; }
      function line(t, y, style, size, fam, col, max) { fit(t, style, size, fam, max || 980); x.fillStyle = col; x.fillText(t, W / 2, y); }
      line("Tazkiyah Village", 116, "400", 34, SCRIPT, "#0f3b2e"); line("Certificate", 206, "400", 100, SCRIPT, dark);
      star(x, b, W / 2, 622, 784, true);
      // the words below the badge, spread evenly over the space that is left
      var A = [], ink = "#21392f", say; function add(h, f) { A.push([h, f]); }
      add(40, function (y) { line("This certifies that", y, "400", 38, SERIF, ink); });
      add(100, function (y) { if (d.who) line(d.who, y - (d.country ? 28 : 12), "400", 96, SCRIPT, dark, 940); if (!d.country) { x.fillStyle = gold(x, 300, 0, 940, 0); x.fillRect(300, y + 10, 640, 4); } });
      if (d.country) add(168, function (y) {   // a large flag with "from Jamaica" beside it, on two lines when the country is long
        var place = from(d.country), fw = flag ? 212 : 0, fh = 159, gp = flag ? 34 : 0, max = 960 - fw - gp, size = fit(place, "700", 56, SERIF, max), L = [place], w, l, m = y - 6 - fh / 2;
        if (size < 50) { size = 50; do { x.font = "700 " + size + "px " + SERIF; L = wrap(x, place, max); } while (L.length > 2 && (size -= 2) > 24); }
        w = Math.max.apply(null, L.map(function (t) { return x.measureText(t).width; })); l = (W - fw - gp - w) / 2;
        if (flag) { x.save(); x.shadowColor = "rgba(0,0,0,.35)"; x.shadowBlur = 12; x.fillStyle = "#fff"; x.fillRect(l - 4, m - fh / 2 - 4, fw + 8, fh + 8); x.restore(); x.save(); x.shadowColor = "transparent"; x.drawImage(flag, l, m - fh / 2, fw, fh); x.restore(); }
        x.textAlign = "left"; x.fillStyle = ink; L.forEach(function (t, i) { x.fillText(t, l + fw + gp, m + size * .34 + (i - (L.length - 1) / 2) * size * 1.18); }); x.textAlign = "center";
      });
      add(44, function (y) { line("reflected this Name of Allah for " + d.days + " days", y, "700", 40, SERIF, "#000"); });
      add(58, function (y) { line(b.tr + ", " + b.en, y, "700", 56, SERIF, "#000"); });
      x.font = "italic 400 38px " + SERIF; say = wrap(x, "“" + b.say + "”", 900);
      add(46 * say.length, function (y) { say.forEach(function (t, i) { line(t, y - 46 * (say.length - 1 - i), "italic 400", 38, SERIF, "#000"); }); });
      add(36, function (y) { line("Completed " + d.date, y, "400", 34, SERIF, "#000"); });
      var top = 1018, end = 1616, used = A.reduce(function (n, a) { return n + a[0]; }, 0), gap = Math.min(44, (end - top - used) / (A.length - 1)), y = top + (end - top - used - gap * (A.length - 1)) / 2;
      A.forEach(function (a) { y += a[0]; a[1](y); y += gap; });
      line("tazkiyahvillage.com", 1668, "700", 32, SERIF, dark);
      return new Promise(function (ok, no) { c.toBlob(function (o) { o ? ok(o) : no(new Error("picture")); }, "image/jpeg", .92); });
    });
  }
  return { draw: draw, from: from };
})();

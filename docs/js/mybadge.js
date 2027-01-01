// My challenge: pick a Name and a number of days; each day ticked uncovers more of the coloured badge. Kept on this device only.
(function () {
  var N = window.NAMES, KEY = "tv_fill_v1", EARNED = "tv_badges", el = TV.el, $ = function (id) { return document.getElementById(id); }, S, cur = null;
  try { S = JSON.parse(localStorage.getItem(KEY)); } catch (e) {}
  if (!S || typeof S !== "object" || !S.b) S = { b: {}, last: "", who: "", days: 0 };   // b: { badge id: { d: days chosen, t: [days ticked], f: finish date } }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
  function rec() { return cur && S.b[cur.id]; }
  function got(r) { return r ? r.t.filter(function (x) { return x <= r.d; }).length : 0; }
  function today() { return new Date().toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" }); }
  function earned(id) { try { var a = JSON.parse(localStorage.getItem(EARNED) || "[]"); if (a.indexOf(id) < 0) { a.push(id); localStorage.setItem(EARNED, JSON.stringify(a)); } } catch (e) {} }
  function share() { var r = rec(); try { localStorage.setItem("tv_share", cur.tr + ", " + cur.en + " (" + r.d + " days)"); } catch (e) {} }   // fills in the achievers page email
  var blank = { ar: "", tr: "", c: ["#7a3bb0", "#5a2487"] };

  function draw() {   // badge, words and certificate for the chosen Name
    var b = cur || blank; $("under").innerHTML = TV.badge(b, "u", true); $("over").innerHTML = cur ? TV.badge(b, "o") : "";
    $("info").hidden = !cur; if (!cur) return;
    $("m-tr").textContent = b.tr; $("m-en").textContent = b.en; $("m-how").textContent = b.how; $("m-more").href = "/inspiration#" + b.id;
      }
  // the certificate picture is made ahead of time, because phones only open the share menu straight after a tap
  var pic = null, made = "", timer = 0, turn = 0;
  function keep() { var a = el("a"); a.href = $("cert").src; a.download = pic.name; document.body.appendChild(a); a.click(); a.remove(); }
  function byHand() { keep(); $("c-msg").textContent = "Your certificate has been saved as a picture. Open WhatsApp, choose a chat and attach it from your photos or downloads."; }
  function cert(wait) {
    var r = rec(); if (!r || !r.f) return; var land = $("land"), name = land.value ? land.options[land.selectedIndex].text : "", b = cur, k = [b.id, S.who, land.value, r.d, r.f].join("|");
    if (k === made) return; made = k; pic = null; $("send").disabled = $("save").disabled = true; $("c-msg").textContent = land.value ? "" : "Choose your country above to add its flag to your certificate."; clearTimeout(timer); var me = ++turn;
    timer = setTimeout(function () {
      CERT.draw({ b: b, who: S.who, flag: land.value, country: name, days: r.d, date: r.f }).then(function (o) {
        if (me !== turn) return; pic = new File([o], "Tazkiyah-Village-" + b.tr.normalize("NFD").replace(/[^A-Za-z-]/g, "") + ".jpg", { type: "image/jpeg" });
        var i = $("cert"); if (i.src) URL.revokeObjectURL(i.src); i.src = URL.createObjectURL(pic); i.alt = "Certificate: " + (S.who ? S.who + " " : "") + (name ? CERT.from(name) + " " : "") + "reflected " + b.tr + ", " + b.en + ", for " + r.d + " days"; i.hidden = false; $("send").disabled = $("save").disabled = false;
      }).catch(function () { if (me === turn) { made = ""; $("c-msg").textContent = "The certificate could not be made. Please check your internet connection and refresh the page."; } });
    }, wait || 0);
  }
  function paint() {
    var r = rec(), n = got(r), d = r ? r.d : S.days, full = !!r && r.d > 0 && n === r.d;
    // the star fills 2.3% to 97.7% of the picture height
    $("over").style.clipPath = "inset(" + (n ? full ? 0 : 97.7 - 95.4 * n / r.d : 100) + "% 0 0 0)";
    $("state").textContent = !cur ? "Your badge is empty. Choose a badge from the list below." : !d ? cur.tr + ": now choose how many days" : full ? cur.tr + ": all " + d + " days done!" : cur.tr + ": " + n + " of " + d + " days ticked";
    document.querySelectorAll("[name=days]").forEach(function (x) { x.checked = +x.value === d; });
    var box = $("ticks"), want = r ? r.d : 0;
    if (box.children.length !== want) { box.innerHTML = ""; for (var i = 1; i <= want; i++) { var t = el("button"); t.type = "button"; t.dataset.d = i; box.appendChild(t); } }
    [].forEach.call(box.children, function (t) { var on = r.t.indexOf(+t.dataset.d) >= 0; t.setAttribute("aria-pressed", on); t.setAttribute("aria-label", "Day " + t.dataset.d); t.textContent = on ? "✓" : t.dataset.d; });
    $("done").hidden = $("done-h").hidden = !full; $("you-n").hidden = full; $("state").hidden = full; $("restart").hidden = !n;
    if (full) cert(); else { made = ""; pic = null; }
    document.querySelectorAll("#choose button").forEach(function (x) {
      var b = N[+x.dataset.i], q = S.b[b.id], k = got(q), m = x.querySelector("em"); if (m) m.remove();
      if (k) x.appendChild(el("em", null, k === q.d ? "✓ Complete" : k + " of " + q.d + " days"));
      if (b === cur) x.setAttribute("aria-current", "true"); else x.removeAttribute("aria-current");
    });
  }
  function finish(r) { if (r.d && got(r) === r.d) { if (!r.f) { r.f = today(); earned(cur.id); share(); TV.celebrate(); } } else r.f = ""; }
  function reveal() {   // once the badge has finished filling, bring the badge and the certificate button into view
    var c = cur; setTimeout(function () { if (c !== cur || $("done").hidden) return; $("work").scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" }); $("done-h").focus({ preventScroll: true }); }, 1500);
  }
  function choose(b, move) {
    cur = b; S.last = b.id; if (!S.b[b.id] && S.days) S.b[b.id] = { d: S.days, t: [], f: "" };
    save(); draw(); paint(); try { history.replaceState(null, "", "#" + b.id); } catch (e) {}
    if (move) $("work").scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
  }
  document.querySelectorAll("[name=days]").forEach(function (x) { x.addEventListener("change", function () {
    S.days = +x.value; if (cur) { var r = rec() || (S.b[cur.id] = { d: 0, t: [], f: "" }); r.d = S.days; r.f = got(r) === r.d ? r.f : ""; finish(r); } save(); paint();
  }); });
  $("ticks").addEventListener("click", function (e) {
    var t = e.target.closest("button"), r = rec(); if (!t || !r) return; var d = +t.dataset.d, i = r.t.indexOf(d);
    if (i < 0) r.t.push(d); else r.t.splice(i, 1); finish(r); save(); paint(); if (i < 0 && r.f) reveal();
  });
  $("restart").addEventListener("click", function () { if (confirm("Clear every tick for " + cur.tr + "?")) { var r = rec(); r.t = []; r.f = ""; save(); paint(); } });
  $("who").value = S.who; $("who").addEventListener("input", function () { S.who = this.value.trim(); save(); cert(400); });
  $("land").value = S.land || ""; $("land").addEventListener("change", function () { S.land = this.value; save(); cert(); });
  $("save").addEventListener("click", function () { if (pic) { keep(); $("c-msg").textContent = "Saved. Look in your photos or downloads."; } });
  $("send").addEventListener("click", function () {   // the phone's own share menu, with the picture attached; otherwise save it and say what to do
    if (!pic) return; share(); var d = { files: [pic], text: "I reflected " + cur.tr + ", " + cur.en + ", for " + rec().d + " days with Tazkiyah Village. https://tazkiyahvillage.com" };
    if (navigator.canShare && navigator.canShare(d)) navigator.share(d).catch(function (e) { if (e.name !== "AbortError") byHand(); }); else byHand();
  });
  $("tell").addEventListener("click", share);
  document.querySelectorAll("#choose button").forEach(function (x) { x.addEventListener("click", function () { choose(N[+x.dataset.i], true); }); });
  function find(id) { return N.find(function (b) { return b.id === id; }); }
  function hash() { try { return find(decodeURIComponent(location.hash.slice(1))); } catch (e) {} }
  var b = hash() || find(S.last); if (b) choose(b); else { draw(); paint(); }
  addEventListener("hashchange", function () { var b = hash(); if (b && b !== cur) choose(b, true); });
})();

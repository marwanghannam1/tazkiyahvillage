// Achievers page: fills in the visitor's name and latest finished badge in the email, from what this device remembers.
(function () {
  var who = "", badge = "";
  try { badge = localStorage.getItem("tv_share") || ""; who = (JSON.parse(localStorage.getItem("tv_fill_v1")) || {}).who || ""; } catch (e) {}
  ["send", "send-2"].forEach(function (id) {
    var a = document.getElementById(id), p = a.getAttribute("href").split("&body="), t = decodeURIComponent(p[1]);
    t = t.replace("Name: ", function () { return "Name: " + who; }).replace("completed: ", function () { return "completed: " + badge; });
    a.setAttribute("href", p[0] + "&body=" + encodeURIComponent(t));
  });
})();

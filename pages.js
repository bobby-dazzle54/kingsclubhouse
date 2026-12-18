/* King's Clubhouse · script for the event landing pages (wakes, birthdays, kids' parties…).
   The homepage uses site.js; these pages only need the menu, the header and the sticky bar. */
(function () {
  var burger = document.getElementById("burger"), mnav = document.getElementById("mnav");
  function shut() {
    mnav.classList.remove("open"); burger.classList.remove("x");
    document.body.classList.remove("lock"); burger.setAttribute("aria-expanded", "false");
  }
  if (burger && mnav) {
    burger.addEventListener("click", function () {
      var open = mnav.classList.toggle("open");
      burger.classList.toggle("x", open); document.body.classList.toggle("lock", open);
      burger.setAttribute("aria-expanded", open ? "true" : "false");
    });
    mnav.querySelectorAll("a").forEach(function (a) { a.addEventListener("click", shut); });
    window.addEventListener("resize", function () { if (window.innerWidth > 900) shut(); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") shut(); });
  }
  var header = document.querySelector("header"), bar = document.querySelector(".ctabar"),
      hero = document.getElementById("top"), last = 0, queued = false;
  function onScroll() {
    var y = window.scrollY;
    if (header) {
      header.classList.toggle("solid", y > 8);
      if (!document.body.classList.contains("lock")) header.classList.toggle("hide", y > last && y > 340);
    }
    if (bar && hero) bar.classList.toggle("show", y > hero.offsetHeight - 140);
    last = y; queued = false;
  }
  onScroll();
  window.addEventListener("scroll", function () { if (!queued) { requestAnimationFrame(onScroll); queued = true; } }, { passive: true });
})();

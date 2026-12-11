// Home page: the phone call bar shows only while no section Book button is on screen,
// so a parent never sees two call buttons at once (CJ, 10 Dec 2026). The Home Plan section has its own button, so the bar stays hidden over it.
(function () {
  var bar = document.querySelector(".h-bar");
  if (!bar || !("IntersectionObserver" in window)) { document.documentElement.classList.remove("h-js"); return; }
  var seen = [];
  var header = document.querySelector(".apc-site-header");
  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      var i = seen.indexOf(e.target);
      if (e.isIntersecting && i < 0) seen.push(e.target);
      if (!e.isIntersecting && i > -1) seen.splice(i, 1);
    });
    bar.classList.toggle("h-show", seen.length === 0);
  }, { rootMargin: "-" + (header ? header.offsetHeight : 0) + "px 0px 0px 0px" }); // a button hidden under the sticky header does not count
  [].forEach.call(document.querySelectorAll("main a.h-btn, #home-plan"), function (b) { observer.observe(b); });
})();

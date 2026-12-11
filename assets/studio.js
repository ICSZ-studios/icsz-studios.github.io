// The studio's home page. Its films play while they are on screen and rest when they are
// not; with "reduce motion" asked for nothing plays by itself and the stills stand.
(function () {
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // The opening film: the wide one, or the small one on a phone's screen and data.
  var open = document.querySelector('.s-open-film');
  if (open && !still) {
    var small = window.matchMedia && window.matchMedia('(max-width: 900px)').matches;
    open.src = open.getAttribute(small ? 'data-small' : 'data-wide');
  }

  var films = document.querySelectorAll('.feature video');
  films.forEach(function (v) {
    v.addEventListener('click', function () { if (v.paused) v.play().catch(function () {}); else v.pause(); });
  });
  if (still || !('IntersectionObserver' in window)) return;
  var io = new IntersectionObserver(function (seen) {
    seen.forEach(function (e) {
      if (e.isIntersecting) e.target.play().catch(function () {}); else e.target.pause();
    });
  }, { threshold: 0.3 });
  films.forEach(function (v) { io.observe(v); });
  if (open) io.observe(open);
})();

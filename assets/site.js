/* The RaptorDash page.
   1. The recordings: every <video data-clip> plays assets/clips/<game>-<clip>.mp4.
      Picking a game swaps them all and the page's colour, as the app does;
      a job's chips swap the clip beside them. A recording loads when it comes
      into view and plays only while it is there.
   2. The shift lights under the top bar, filled by how far the page is read.
   3. The games table's filters. */
(function () {
  'use strict';
  var root = document.documentElement;
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ── recordings ────────────────────────────────────────────────────────
  var game = root.getAttribute('data-game');
  var videos = Array.prototype.slice.call(document.querySelectorAll('video[data-clip]'));

  // a video may name its own game (head tracking is the truck sim's, whatever is picked)
  function file(v) { return '/assets/clips/' + (v.getAttribute('data-game') || game) + '-' + v.getAttribute('data-clip'); }

  function hold(v, on) {
    v._held = on;
    v.parentNode.classList.toggle('held', on);
  }

  // the build's stamp of the recordings: a clip cut again under the same name is fetched afresh
  var stamp = '?v=' + (root.getAttribute('data-clips-v') || '');

  function run(v) {
    var want = file(v) + '.mp4' + stamp;
    if (v.getAttribute('src') !== want) v.setAttribute('src', want);
    if (still || v._held) return;
    var p = v.play();
    if (p && p.catch) p.catch(function () {});
  }

  // Shows the clip the video now names: the poster at once, the film if it is in view.
  function point(v) {
    hold(v, false);
    v.poster = file(v) + '.jpg' + stamp;
    if (v._seen) run(v);
    else if (v.getAttribute('src')) { v.removeAttribute('src'); v.load(); }
  }

  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        var v = e.target;
        v._seen = e.isIntersecting;
        if (v._seen) run(v); else v.pause();
      });
    }, { threshold: 0.3 });
    videos.forEach(function (v) { io.observe(v); });
  } else {
    videos.forEach(function (v) { v._seen = true; run(v); });
  }

  videos.forEach(function (v) {
    if (still) { v.controls = true; return; }
    v.addEventListener('click', function () {
      if (v.paused) { hold(v, false); run(v); } else { v.pause(); hold(v, true); }
    });
  });

  // A game brings the clips it has (DiRT's box has no knobs): a chip with no clip
  // for this game is put away, and its job moves to the first chip that has one.
  function offer(has) {
    document.querySelectorAll('.chips:not([data-fixed])').forEach(function (group) {
      var first = null, pressed = null;
      group.querySelectorAll('[data-chip]').forEach(function (c) {
        c.hidden = has.indexOf(c.getAttribute('data-chip')) < 0;
        if (!c.hidden && !first) first = c;
        if (!c.hidden && c.getAttribute('aria-pressed') === 'true') pressed = c;
      });
      if (!pressed && first) first.click();
    });
  }

  var picks = document.querySelectorAll('[data-pick]');
  function pick(id) {
    var b = document.querySelector('[data-pick="' + id + '"]');
    if (!b) return;
    game = id;
    root.setAttribute('data-game', id);
    root.style.setProperty('--game', b.getAttribute('data-accent'));
    picks.forEach(function (o) { o.setAttribute('aria-pressed', o === b ? 'true' : 'false'); });
    offer((b.getAttribute('data-clips') || '').split(' '));
    // what only one game has (the film of a real desk is the truck sim's)
    document.querySelectorAll('[data-only]').forEach(function (e) { e.hidden = e.getAttribute('data-only') !== id; });
    // an aircraft has no wheel: the headline, its line and the drawing behind them follow the game
    var kind = b.getAttribute('data-kind') || 'car';
    document.querySelectorAll('[data-say]').forEach(function (e) { e.textContent = e.getAttribute('data-' + kind) || e.getAttribute('data-car'); });
    document.querySelectorAll('[data-motif]').forEach(function (e) {
      if (e.getAttribute('data-motif') === kind) e.removeAttribute('hidden'); else e.setAttribute('hidden', '');
    });
    // the line under the tablet: a flight sim's phone is a yoke, not a wheel
    var note = document.querySelector('.rig-note');
    if (note) note.textContent = b.getAttribute('data-note') || note.getAttribute('data-note-default');
    videos.forEach(point);
    try { sessionStorage.setItem('rd-game', id); } catch (e) { /* private window */ }
  }
  picks.forEach(function (b) {
    b.addEventListener('click', function () { pick(b.getAttribute('data-pick')); });
  });
  document.querySelectorAll('.chips').forEach(function (group) {
    var chips = group.querySelectorAll('[data-chip]');
    var v = group.closest('.role').querySelector('video');
    chips.forEach(function (b) {
      b.addEventListener('click', function () {
        chips.forEach(function (o) { o.setAttribute('aria-pressed', o === b ? 'true' : 'false'); });
        v.setAttribute('data-clip', b.getAttribute('data-chip'));
        point(v);
      });
    });
  });

  // (after the chips are wired, since a game may have to move one)
  // ?game=r3e opens the page on that game; otherwise the one picked last in this tab
  try {
    var asked = new URLSearchParams(location.search).get('game') || sessionStorage.getItem('rd-game');
    if (asked && asked !== game) pick(asked);
  } catch (e) { /* private window */ }

  // ── shift lights ──────────────────────────────────────────────────────
  var lights = document.querySelectorAll('[data-rev] i');
  var queued = false;
  function rev() {
    queued = false;
    var room = document.documentElement.scrollHeight - window.innerHeight;
    var lit = room > 0 ? Math.round(Math.min(1, window.scrollY / room) * lights.length) : 0;
    lights.forEach(function (l, i) { l.classList.toggle('on', i < lit); });
  }
  if (lights.length) {
    window.addEventListener('scroll', function () {
      if (!queued) { queued = true; window.requestAnimationFrame(rev); }
    }, { passive: true });
    rev();
  }

  // ── the games table's filters ─────────────────────────────────────────
  var filters = document.querySelectorAll('[data-filter]');
  var rows = document.querySelectorAll('tr[data-game]');
  var count = document.querySelector('[data-count]');
  function apply(id) {
    var shown = 0;
    rows.forEach(function (r) {
      var on = id === 'all' || r.getAttribute('data-' + id) === '1';
      r.hidden = !on;
      if (on) shown++;
    });
    if (count) count.textContent = count.getAttribute('data-tpl').replace('{shown}', shown).replace('{total}', rows.length);
  }
  filters.forEach(function (b) {
    b.addEventListener('click', function () {
      filters.forEach(function (o) { o.setAttribute('aria-pressed', o === b ? 'true' : 'false'); });
      apply(b.getAttribute('data-filter'));
    });
  });
  if (filters.length) apply('all');
})();

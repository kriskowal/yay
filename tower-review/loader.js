// Review controls on demand for the YAY 3.0.0 review surface. Nothing of the
// review plane loads until it is asked for: Shift+R, or ?review in the URL
// (the entry page links each section both ways, for a phone). Once on, it
// stays on for the tab's session across the surface's pages; ?review=off
// turns it off. The plane itself (review.js, review.css) is the tower's
// standard one, overlaid with no reflow.
(function () {
  'use strict';
  var me = document.currentScript;
  var base = me.src.replace(/loader\.js(?:[?#].*)?$/, '');
  var KEY = 'yay-3-review-on';
  function setOn(v) { try { if (v) sessionStorage.setItem(KEY, '1'); else sessionStorage.removeItem(KEY); } catch (e) { /* storage off */ } }
  function isOn() { try { return sessionStorage.getItem(KEY) === '1'; } catch (e) { return false; } }
  var q = new URLSearchParams(location.search);
  if (q.get('review') === 'off') setOn(false);
  function activate() {
    if (document.getElementById('rv-plane-css')) return;
    setOn(true);
    var l = document.createElement('link');
    l.rel = 'stylesheet';
    l.href = base + 'review.css';
    l.id = 'rv-plane-css';
    var x = document.createElement('link');
    x.rel = 'stylesheet';
    x.href = base + 'surface.css';
    l.onload = function () {
      var s = document.createElement('script');
      s.src = base + 'review.js';
      document.body.appendChild(s);
    };
    document.head.appendChild(l);
    document.head.appendChild(x);
  }
  if ((q.has('review') && q.get('review') !== 'off') || isOn()) activate();
  document.addEventListener('keydown', function (e) {
    if (!e.shiftKey || e.ctrlKey || e.metaKey || e.altKey || e.key !== 'R') return;
    var t = e.target;
    if (t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName))) return;
    activate();
  });
})();

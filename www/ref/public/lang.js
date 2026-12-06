// The language pages' target-language selector. Loaded in <head>, before the
// page paints, so the chosen port's values show from the first frame.
// The choice comes from ?lang= (a deep link), else from the last choice kept
// in localStorage, else JavaScript; it rides along on links between
// language pages, and the URL always says what is shown.
(function () {
  'use strict';
  var PORTS = ['rust', 'js', 'python', 'go', 'c', 'java', 'scheme'];
  var KEY = 'yay-3-ref-binding';
  var DEFAULT = 'js';
  var root = document.documentElement;
  function valid(p) { return PORTS.indexOf(p) >= 0 ? p : null; }
  function stored() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function keep(p) { try { localStorage.setItem(KEY, p); } catch (e) { /* private mode */ } }
  var url = new URL(location.href);
  var port = valid(url.searchParams.get('lang')) || valid(stored()) || DEFAULT;
  root.setAttribute('data-port', port);
  function isLanguage(href) { return /\/language(?:\/[^/]+)?\/?$/.test(href.pathname); }
  function choose(p, replace) {
    port = p;
    root.setAttribute('data-port', p);
    keep(p);
    if (replace && isLanguage(location)) {
      var u = new URL(location.href);
      u.searchParams.set('lang', p);
      history.replaceState(history.state, '', u);
    }
    var radios = document.querySelectorAll('input[name="yay-binding"]');
    for (var i = 0; i < radios.length; i++) radios[i].checked = radios[i].value === p;
  }
  document.addEventListener('DOMContentLoaded', function () {
    choose(port, url.searchParams.has('lang') || !!document.querySelector('input[name="yay-binding"]'));
    document.addEventListener('change', function (e) {
      var t = e.target;
      if (t && t.name === 'yay-binding' && t.checked && valid(t.value)) choose(t.value, true);
    });
    // Carry the choice on links to language pages.
    document.addEventListener('click', function (e) {
      var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
      if (!a || a.origin !== location.origin || !isLanguage(a)) return;
      var u = new URL(a.href);
      u.searchParams.set('lang', port);
      a.href = u.href;
    }, true);
  });
})();

/* Suggestions under the "Search all products" bar. The product list loads when the box is first used.
   Needs js/search.js. Without JavaScript the form still opens products.html?q=... */
(function () {
  'use strict';
  var form = document.querySelector('.site-search form');
  if (!form) return;
  var input = form.querySelector('input'), list = form.querySelector('ul'), MAX = 7;
  var index = null, loading = null, active = -1;

  function load() {
    if (!loading) {
      loading = fetch('/assets/data/search-index.json').then(function (r) { return r.json(); })
        .then(function (rows) { index = prepareProducts(rows); }, function () { loading = null; });
    }
    return loading;
  }

  function close() {
    list.hidden = true; active = -1;
    input.setAttribute('aria-expanded', 'false');
    input.removeAttribute('aria-activedescendant');
  }

  function option(href, id) {
    var li = document.createElement('li'), a = document.createElement('a');
    li.id = id; li.setAttribute('role', 'option');
    a.href = href; a.tabIndex = -1;
    li.appendChild(a);
    list.appendChild(li);
    return a;
  }

  function text(tag, value) {
    var el = document.createElement(tag);
    el.textContent = value;
    return el;
  }

  function show() {
    var typed = input.value.trim();
    close();
    if (!index || typed.length < 2) return;
    var hits = searchProducts(index, typed).hits;
    list.textContent = '';
    hits.slice(0, MAX).forEach(function (r, i) {
      var a = option('/' + r[1], 'ss-' + i), img = document.createElement('img'), span = document.createElement('span');
      img.src = '/' + r[4]; img.alt = ''; img.width = 56; img.height = 38;
      span.append(text('b', r[0]), text('small', r[2] + (r[3] ? ' · ' + r[3] : '')));
      a.append(img, span);
    });
    var all = option(hits.length ? form.action + '?q=' + encodeURIComponent(typed) : '/contact.html', 'ss-all');
    all.className = 'ss-all';
    all.textContent = hits.length ? 'See all results (' + hits.length + ')' : 'No product found. Ask us for it';
    list.hidden = false;
    input.setAttribute('aria-expanded', 'true');
  }

  function move(step) {
    var items = list.children;
    if (active > -1) items[active].removeAttribute('aria-selected');
    active = (active + step + items.length + (active < 0 && step < 0 ? 1 : 0)) % items.length;
    items[active].setAttribute('aria-selected', 'true');
    input.setAttribute('aria-activedescendant', items[active].id);
  }

  input.addEventListener('focus', load);
  input.addEventListener('input', function () { load().then(show); });
  input.addEventListener('click', function () { if (list.hidden) show(); });
  input.addEventListener('keydown', function (e) {
    if (list.hidden) return;
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); move(e.key === 'ArrowDown' ? 1 : -1); }
    else if (e.key === 'Escape') { e.preventDefault(); close(); }
    else if (e.key === 'Enter' && active > -1) { e.preventDefault(); list.children[active].firstChild.click(); }
  });
  document.addEventListener('click', function (e) { if (!form.contains(e.target)) close(); });
  form.addEventListener('focusout', function (e) { if (e.relatedTarget && !form.contains(e.relatedTarget)) close(); });
})();

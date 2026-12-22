/*
 * Product search for products.html: finds products by trade wording.
 * searchProducts(rows, query) -> { hits, exact }; exact is false when nothing matched every word and
 * the hits are only the closest ones. rows: [name, url, category, brands, image].
 */
(function (root) {
  'use strict';

  /* Query word -> other ways the catalogue writes it (each a word or a phrase). */
  var SAME = {
    armored: ['armoured'], aluminum: ['aluminium'], color: ['colour'], gray: ['grey'],
    twin: ['2 g', '2 gang', 'double socket'], double: ['2 g', '2 gang', 'twin'], single: ['1 g', '1 gang', 's core'],
    gang: ['g'], core: ['c'], wire: ['cable', 'cables'], cable: ['wire'], dp: ['double pole', '2 p'], sp: ['single pole'],
    mcb: ['miniature circuit breaker'], db: ['distribution board'], downlight: ['down light'], spur: ['fused connection unit'],
    gypsum: ['drywall'], drywall: ['gypsum'], glue: ['adhesive'], silicon: ['silicone'], silicone: ['silicon']
  };
  var SKIP = { mm: 1, sqmm: 1, sq: 1, the: 1, a: 1, of: 1, 'for': 1, and: 1, x: 1 };

  function words(text) {
    return String(text).toLowerCase()
      .replace(/mm²|mm2\b|sq\.? ?mm/g, 'mm')
      .replace(/["”″]/g, ' inch ')
      .replace(/(\d)([a-z])/g, '$1 $2').replace(/([a-z])(\d)/g, '$1 $2')
      .split(/[^a-z0-9./]+/)
      .map(function (w) { return w.replace(/^[./]+|[./]+$/g, ''); })
      .filter(Boolean);
  }

  /* 3 whole word, 2 start of a word, 1 inside a word, 0 no match. Numbers must match whole. */
  function wordScore(item, w) {
    if (item.text.indexOf(' ' + w + ' ') !== -1) return 3;
    if (/^\d/.test(w) || w.length < 2) return 0;
    if (item.text.indexOf(' ' + w) !== -1) return 2;
    return w.length > 2 && item.text.indexOf(w) !== -1 ? 1 : 0;
  }

  function score(item, w) {
    return (SAME[w] || []).reduce(function (best, alt) {
      return Math.max(best, item.text.indexOf(' ' + alt + ' ') !== -1 ? 2 : 0);
    }, wordScore(item, w));
  }

  /* One letter added, missing or changed, or two neighbours swapped ("schnieder"). */
  function near(a, b) {
    if (Math.abs(a.length - b.length) > 1) return false;
    var i = 0, j = 0;
    while (i < a.length && a[i] === b[i]) i++;
    while (j < a.length - i && j < b.length - i && a[a.length - 1 - j] === b[b.length - 1 - j]) j++;
    var ra = a.slice(i, a.length - j), rb = b.slice(i, b.length - j);
    return (ra.length <= 1 && rb.length <= 1) || (ra.length === 2 && ra[0] === rb[1] && ra[1] === rb[0]);
  }

  function prepare(rows) {
    var vocab = {};
    var items = rows.map(function (r) {
      var all = words(r[0] + ' ' + r[2] + ' ' + r[3]);
      all.forEach(function (w) { if (w.length > 3) vocab[w] = (vocab[w] || 0) + 1; });
      return { row: r, name: ' ' + words(r[0]).join(' ') + ' ', text: ' ' + all.join(' ') + ' ' };
    });
    return { items: items, vocab: vocab };
  }

  function searchProducts(rows, query) {
    var data = rows.items ? rows : prepare(rows);
    var all = words(query);
    var q = all.filter(function (w) { return !SKIP[w]; });
    if (!q.length) q = all;
    if (!q.length) return { hits: [], exact: true };
    q = q.map(function (w) {
      if (w.length < 5 || /\d/.test(w) || data.items.some(function (it) { return score(it, w); })) return w;
      return Object.keys(data.vocab).filter(function (v) { return near(w, v); })
        .sort(function (a, b) { return data.vocab[b] - data.vocab[a]; })[0] || w;
    });
    var phrase = ' ' + q.join(' ') + ' ';
    var found = data.items.map(function (it, i) {
      var n = 0, total = 0;
      q.forEach(function (w) {
        var s = score(it, w);
        if (s) n++;
        total += s + (it.name.indexOf(' ' + w + ' ') !== -1 ? 1 : 0);
      });
      /* neighbouring query words that are also neighbours in the name: "4 core", not "4 ... 2 core" */
      for (var k = 0; k < q.length - 1; k++) if (it.name.indexOf(' ' + q[k] + ' ' + q[k + 1] + ' ') !== -1) total += 2;
      if (it.name.indexOf(phrase) !== -1) total += 5;
      return { row: it.row, n: n, total: total, i: i };
    });
    var hits = found.filter(function (f) { return f.n === q.length; });
    var exact = hits.length > 0;
    if (!exact && q.length > 1) {
      var most = Math.max.apply(null, found.map(function (f) { return f.n; }));
      if (most >= Math.ceil(q.length / 2)) hits = found.filter(function (f) { return f.n === most; });
    }
    hits.sort(function (a, b) { return b.total - a.total || a.i - b.i; });
    return { hits: hits.map(function (f) { return f.row; }), exact: exact };
  }

  if (typeof module !== 'undefined') module.exports = { searchProducts: searchProducts, prepare: prepare };
  else { root.searchProducts = searchProducts; root.prepareProducts = prepare; }
})(this);

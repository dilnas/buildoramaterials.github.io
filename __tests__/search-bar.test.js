'use strict';
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..');
const list = d => fs.readdirSync(path.join(root, d)).filter(f => f.endsWith('.html')).map(f => path.join(d, f));

test('every page has one search bar and its styles', () => {
  const pages = ['.', 'blog', 'categories', 'products', 'technical-submittals'].flatMap(list);
  expect(pages.length).toBeGreaterThan(1000);
  const wrong = pages.filter(f => {
    const s = fs.readFileSync(path.join(root, f), 'utf8');
    if (s.includes('http-equiv="refresh"')) return false;            // forwarding pages show nothing
    return s.split('class="site-search"').length !== 2 || s.split('/assets/css/site-search.css').length !== 2;
  });
  expect(wrong).toEqual([]);
});

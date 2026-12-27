'use strict';
const fs = require('fs');
const path = require('path');
const root = path.join(__dirname, '..');
const read = file => fs.readFileSync(path.join(root, file), 'utf8');

test('every logo link opens a page that exists', () => {
  const links = [...read('brands.html').matchAll(/<div class="brand-badge"[^>]*><a href="\/([^"]+)"/g)].map(m => m[1]);
  expect(links.length).toBeGreaterThan(70);
  for (const l of links) expect(fs.existsSync(path.join(root, l))).toBe(true);
});

test('brand pages: product links work, and the sitemap has only the pages open to Google', () => {
  const sitemap = read('sitemap-pages.xml');
  const files = fs.readdirSync(root).filter(f => f.endsWith('-uae.html'));
  const titles = new Set();
  for (const f of files) {
    const html = read(f);
    for (const m of html.matchAll(/href="\/((?:products|assets\/submittals)\/[^"]+)"/g)) {
      expect(fs.existsSync(path.join(root, m[1]))).toBe(true);
    }
    expect(sitemap.includes(`/${f}<`)).toBe(!html.includes('noindex'));
    titles.add(html.match(/<title>(.*?)<\/title>/)[1]);
  }
  expect(titles.size).toBe(files.length);
});

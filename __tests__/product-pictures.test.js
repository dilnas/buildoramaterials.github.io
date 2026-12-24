'use strict';
const fs = require('fs');
const path = require('path');
const root = path.join(__dirname, '..');
const pages = ['', 'products', 'categories', 'technical-submittals', 'blog'].flatMap((d) =>
  fs.readdirSync(path.join(root, d)).filter((f) => f.endsWith('.html')).map((f) => path.join(d, f)));

test('no page shows a missing picture, and products never use the removed stock photos', () => {
  const general = fs.readFileSync(path.join(root, 'product_drawings.py'), 'utf8')
    .match(/GENERAL = \{[\s\S]*?"\)\.split/)[0].match(/[a-z0-9]+(?:-[a-z0-9]+)*/g);
  const stock = new Set(general.map((n) => `prod-${n}.webp`));
  const missing = new Set();
  const used = new Set();
  const seen = new Map();
  for (const page of pages) {
    const html = fs.readFileSync(path.join(root, page), 'utf8');
    for (const [, file] of html.matchAll(/(assets\/images\/[\w./-]+\.(?:webp|svg|png|jpg))/g)) {
      if (!seen.has(file)) seen.set(file, fs.existsSync(path.join(root, file)));
      if (!seen.get(file)) missing.add(`${page}: ${file}`);
      if (!page.startsWith('blog') && stock.has(path.basename(file))) used.add(`${page}: ${file}`);
    }
  }
  expect([...missing]).toEqual([]);
  expect([...used]).toEqual([]);
});

'use strict';
const fs = require('fs');
const path = require('path');
const root = path.join(__dirname, '..');

test('home page shows the number of submittal PDFs on the site', () => {
  const home = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
  const shown = home.match(/<div class="stat-number">(\d+)<\/div>\s*<div class="stat-label">Technical Submittals</);
  const pdfs = fs.readdirSync(path.join(root, 'assets/submittals')).filter(f => f.endsWith('.pdf'));
  expect(Number(shown[1])).toBe(pdfs.length);
});

test('home page gives the same category and brand numbers everywhere', () => {
  const home = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
  const cats = fs.readdirSync(path.join(root, 'categories')).filter(f => f.endsWith('.html')).length;
  const stat = label => home.match(new RegExp(`stat-number">(\\d+)(?:<span>\\+</span>)?</div>\\s*<div class="stat-label">${label}<`))[1];
  expect(Number(stat('Product Categories'))).toBe(cats);
  for (const m of home.matchAll(/(\d+)\+? (?:product )?categories/g)) expect(Number(m[1])).toBe(cats);
  for (const m of home.matchAll(/(\d+)\+? brands/g)) expect(m[1]).toBe(stat('Brands'));
});

test('about and brands pages show the same numbers as the home page', () => {
  const stats = file => [...fs.readFileSync(path.join(root, file), 'utf8')
    .matchAll(/stat-number">([\d,]+)(?:<span>\+<\/span>)?<\/div>\s*<div class="stat-label">(Product Categories|Brands|Technical Submittals)/g)]
    .map(m => `${m[2]} ${m[1]}`).sort();
  expect(stats('index.html')).toHaveLength(3);
  expect(stats('about.html')).toEqual(stats('index.html'));
  expect(stats('brands.html')).toEqual(stats('index.html'));
});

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

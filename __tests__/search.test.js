'use strict';
const fs = require('fs');
const path = require('path');
const { searchProducts, prepare } = require('../js/search');
const index = prepare(JSON.parse(fs.readFileSync(path.join(__dirname, '../assets/data/search-index.json'))));
const names = q => searchProducts(index, q).hits.map(r => r[0]);

test.each(['armored cable', 'aluminum', '2.5mm2', 'Schnieder', '13A twin socket white', '4 inch', 'MCB 6A DP'])(
  'trade wording finds products: %s', q => expect(names(q).length).toBeGreaterThan(0));

test('the core count asked for comes first', () => {
  expect(names('4 core armoured')[0]).toMatch(/4 Core/);
});

test('a part number finds its product', () => {
  expect(names('281113CH')[0]).toMatch(/281113CH/);
});

test('numbers match whole, not inside other numbers', () => {
  const r = prepare([['Pipe 14 mm', 'a', 'Plumbing', '', ''], ['Pipe 4 mm', 'b', 'Plumbing', '', '']]);
  expect(searchProducts(r, 'pipe 4mm').hits.map(h => h[1])).toEqual(['b']);
});

test('closest products are marked as not exact, nonsense finds nothing', () => {
  expect(searchProducts(index, 'red ppr pipe zzzzz').exact).toBe(false);
  expect(names('asdfqwer')).toEqual([]);
});

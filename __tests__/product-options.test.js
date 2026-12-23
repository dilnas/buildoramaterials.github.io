'use strict';
// Options box on the generated product page: the customer's choice and quantity must reach WhatsApp and the quote list.
const fs = require('fs');
const path = require('path');
const page = fs.readFileSync(path.join(__dirname, '../products/abb-s200-s200m-miniature-circuit-breaker.html'), 'utf8');

let sent;
beforeEach(() => {
  jest.resetModules();
  localStorage.clear();
  document.body.innerHTML = page.match(/<div class="pd-options"[\s\S]*?<\/button><\/div><\/div>/)[0];
  window.eval(page.match(/function quoteOptions[\s\S]*?\n}\n/)[0]);
  window.openWA = (text) => { sent = text; };
  require('../js/cart');
});
const choose = (label, value) => { document.querySelector(`[data-option="${label}"]`).value = value; };
const quantity = (n) => { document.querySelector('.pd-options input').value = n; };
const [WHATSAPP, LIST] = [0, 1];
const click = (n) => document.querySelectorAll('.pd-options button')[n].click();
const cart = () => JSON.parse(localStorage.getItem('buildoraCart') || '[]').map((i) => [i.name.replace(/^.*?\(/, '('), i.qty]);

test('WhatsApp gets the preselected choices, or what the customer changed', () => {
  click(WHATSAPP);
  expect(sent.split('\n').slice(1)).toEqual(['Breaking capacity: 6 kA (S 200)', 'Poles: 1P', 'Curve: C', 'Rated current: 16 A', 'Quantity: 1 pcs']);
  choose('Poles', '3P'); quantity('25'); click(WHATSAPP);
  expect(sent).toMatch(/Poles: 3P\n[\s\S]*Quantity: 25 pcs$/);
});

test('each choice is its own line in the quote list with its quantity; a wrong quantity counts as 1', () => {
  quantity('25'); click(LIST); quantity('-4'); click(LIST);
  choose('Poles', '3P'); quantity('40'); click(LIST);
  expect(cart()).toEqual([
    ['(Breaking capacity: 6 kA (S 200), Poles: 1P, Curve: C, Rated current: 16 A)', 26],
    ['(Breaking capacity: 6 kA (S 200), Poles: 3P, Curve: C, Rated current: 16 A)', 40]]);
});

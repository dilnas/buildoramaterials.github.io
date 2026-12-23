'use strict';
// Options box on the generated product page: the customer's choice and quantity must reach WhatsApp and the quote list.
const fs = require('fs');
const path = require('path');
const read = (slug) => fs.readFileSync(path.join(__dirname, `../products/${slug}.html`), 'utf8');

let sent;
function open(slug) {
  const page = read(slug);
  jest.resetModules();
  localStorage.clear();
  document.body.innerHTML = page.match(/<div class="pd-options"[\s\S]*?<\/button><\/div><\/div>/)[0];
  window.eval(page.match(/function fitOptions[\s\S]*?\n}\nfunction quoteOptions[\s\S]*?\n}\n/)[0]);
  window.fitOptions(document.querySelector('.pd-options'));
  window.openWA = (text) => { sent = text; };
  require('../js/cart');
}
beforeEach(() => open('abb-s200-s200m-miniature-circuit-breaker'));
const field = (label) => document.querySelector(`[data-option="${label}"]`);
const offered = (label) => [...field(label).options].map((o) => o.text);
const choose = (label, value) => {
  field(label).value = value;
  field(label).dispatchEvent(new Event('change', { bubbles: true }));
};
const quantity = (n) => { document.querySelector('.pd-options input').value = n; };
const [WHATSAPP, LIST] = [0, 1];
const click = (n) => document.querySelectorAll('.pd-options button')[n].click();
const cart = () => JSON.parse(localStorage.getItem('buildoraCart') || '[]').map((i) => [i.name.replace(/^.*?\(/, '('), i.qty]);

test('WhatsApp gets the preselected choices, or what the customer changed', () => {
  click(WHATSAPP);
  expect(sent.split('\n').slice(1)).toEqual(['Breaking capacity: 6 kA (S 200)', 'Poles: 1P', 'Curve: C', 'Rated current: 16 A', 'ABB type: S201-C16', 'Quantity: 1 pcs']);
  choose('Poles', '3P'); quantity('25'); click(WHATSAPP);
  expect(sent).toMatch(/Poles: 3P\n[\s\S]*Quantity: 25 pcs$/);
});

test('each choice is its own line in the quote list with its quantity; a wrong quantity counts as 1', () => {
  quantity('25'); click(LIST); quantity('-4'); click(LIST);
  choose('Poles', '3P'); quantity('40'); click(LIST);
  expect(cart()).toEqual([
    ['(Breaking capacity: 6 kA (S 200), Poles: 1P, Curve: C, Rated current: 16 A, ABB type: S201-C16)', 26],
    ['(Breaking capacity: 6 kA (S 200), Poles: 3P, Curve: C, Rated current: 16 A, ABB type: S203-C16)', 40]]);
});

test('only types ABB lists are offered', () => {
  choose('Rated current', '2 A'); choose('Curve', 'B');
  expect(offered('Rated current')).toEqual(['6 A', '10 A', '13 A', '16 A', '20 A', '25 A', '32 A', '40 A', '50 A', '63 A']);
  expect(field('Rated current').value).toBe('16 A');          // 2 A does not exist in curve B: back to the common size
  choose('Curve', 'Z');
  expect(offered('Rated current')).not.toContain('13 A');
  choose('Curve', 'C'); choose('Poles', '3P');
  expect(offered('Rated current')).not.toContain('0.5 A');
  choose('Breaking capacity', '10 kA (S 200 M)'); choose('Poles', '3P+N'); choose('Rated current', '50 A');
  expect(document.querySelector('.pd-options-type').textContent).toBe('ABB type: S203M-C50NA');
});

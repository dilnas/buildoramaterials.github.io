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
  window.eval(page.match(/function pickedOption[\s\S]*?\n}\nfunction quoteOptions[\s\S]*?\n}\n/)[0]);
  window.fitOptions(document.querySelector('.pd-options'));
  window.openWA = (text) => { sent = text; };
  require('../js/cart');
}
beforeEach(() => open('abb-s200-s200m-miniature-circuit-breaker'));
const field = (label) => document.querySelector(`[data-option="${label}"]`);
const inputs = (label) => [...field(label).querySelectorAll('input')];
const offered = (label) => (inputs(label).length ? inputs(label).filter((i) => !i.parentNode.hidden).map((i) => i.value) : [...field(label).options].map((o) => o.text));
const chosen = (label) => field(label).value || inputs(label).find((i) => i.checked).value;
const choose = (label, value) => {
  const button = inputs(label).find((i) => i.value === value);
  if (button) { button.click(); return; }
  field(label).value = value;
  field(label).dispatchEvent(new Event('change', { bubbles: true }));
};
const quantity = (n) => { document.querySelector('.pd-options input[type=number]').value = n; };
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
  expect(chosen('Rated current')).toBe('16 A');          // 2 A does not exist in curve B: back to the common size
  expect(document.querySelector('.pd-options-note').textContent).toBe('Not available: 2 A with these choices. Rated current changed to 16 A.');
  choose('Curve', 'Z');
  expect(document.querySelector('.pd-options-note').textContent).toBe('');
  expect(offered('Rated current')).not.toContain('13 A');
  choose('Curve', 'C'); choose('Poles', '3P');
  expect(offered('Rated current')).not.toContain('0.5 A');
  choose('Breaking capacity', '10 kA (S 200 M)'); choose('Poles', '3P+N'); choose('Rated current', '50 A');
  expect(document.querySelector('.pd-options-type').textContent).toBe('ABB type: S203M-C50NA');
});

test('up to 5 choices are buttons, more are a dropdown', () => {
  expect(field('Curve').tagName).toBe('FIELDSET');
  expect(field('Rated current').tagName).toBe('SELECT');
});

test('the main picture follows the choice and goes back when there is no photo', () => {
  document.body.insertAdjacentHTML('afterbegin', read('abb-s200-s200m-miniature-circuit-breaker').match(/<img class="pd-main-img"[^>]*>/)[0]);
  const box = document.querySelector('.pd-options');
  const picture = () => document.getElementById('mainImg').getAttribute('src');
  const main = picture();
  box.setAttribute('data-photos', JSON.stringify({ 'Curve|D': '../stand-in.webp' }));
  const source = fs.readFileSync(path.join(__dirname, '../generate-product-pages.py'), 'utf8');
  window.eval(source.match(/PHOTO_SCRIPT = """<script>\n([\s\S]*?)<\/script>/)[1]);
  expect(picture()).toBe(main);
  choose('Curve', 'D');
  expect(picture()).toBe('../stand-in.webp');
  choose('Curve', 'K');
  expect(picture()).toBe(main);
});

test('a cable is counted in metres, its sizes are a dropdown', () => {
  open('ducab-4-core-xlpe-swa-pvc-armoured-copper-cable');
  choose('Size', '25 mm²'); quantity('300'); click(WHATSAPP);
  expect(sent).toMatch(/\nSize: 25 mm²\nQuantity: 300 m$/);
});

test('a product without variants, and a range page without a known unit', () => {
  open('omron-k8ak-ph1-phase-sequence-phase-loss-relay');
  quantity('5'); click(LIST); click(WHATSAPP);
  expect(sent).toMatch(/^[^\n]*\nQuantity: 5 pcs$/);
  expect(cart()[0][1]).toBe(5);
  open('screws');
  click(WHATSAPP);
  expect(sent).toMatch(/^[^\n]*\nQuantity: 1$/);
});

test('the Hotace conduit picture follows the colour', () => {
  const page = read('hotace-conduit-hd-20mm');
  open('hotace-conduit-hd-20mm');
  document.body.insertAdjacentHTML('afterbegin', page.match(/<img class="pd-main-img"[^>]*>/)[0]);
  window.eval(page.match(/<script>\n(\/\* The main picture[\s\S]*?)<\/script>/)[1]);
  const picture = () => document.getElementById('mainImg').getAttribute('src');
  expect(picture()).toMatch(/products\/hotace-conduit-hd-20mm\.webp$/);
  choose('Colour', 'Black');
  expect(picture()).toMatch(/extra\/hotace-conduit-hd-20mm-3\.webp$/);
  choose('Colour', 'White');
  expect(picture()).toMatch(/products\/hotace-conduit-hd-20mm\.webp$/);
});

test('ABB pages: every first type shown matches the choices, and missing combinations are hidden', () => {
  const type = () => document.querySelector('.pd-options-type').textContent;
  open('abb-sace-tmax-xt-50c-rated-mccb');
  expect(type()).toBe('ABB type: XT1N, 1SDA070106R1');
  choose('Poles', '4P'); choose('Breaker', 'XT3C, 25 kA');           // XT3C exists only as 3-pole
  expect(offered('Poles')).toEqual(['3P']);
  expect(document.querySelector('.pd-options-note').textContent).toContain('Not available: 4P');
  open('abb-ncg-m-multi-hole-nylon-cable-gland');
  expect(offered('Number of cables')).toEqual(['2', '3']);
  choose('Colour', 'Light grey');
  expect(type()).toBe('ABB type: NCG-050LG-2x6');
  open('abb-protecta-mcb-distribution-board-250a');
  expect(type()).toBe('ABB type: EPB25-312 C');
});

test('the quantity takes 5 digits at most', () => {
  const box = document.querySelector('.pd-options input[type=number]');
  box.value = '1234567'; box.dispatchEvent(new Event('input', { bubbles: true }));
  expect(box.value).toBe('12345');
  quantity('250000'); click(WHATSAPP);
  expect(sent).toMatch(/Quantity: 99999 pcs$/);
});

test('types from maker_types.py: only listed combinations, with the type code', () => {
  open('omron-g3na-solid-state-relay');
  expect(document.querySelector('.pd-options-type b').textContent).toBe('G3NA-240B-UTU DC5-24');
  choose('Load voltage', '5 to 200 VDC');
  expect(document.querySelector('.pd-options-type b').textContent).toBe('G3NA-D210B-UTU DC5-24');
  expect(document.querySelector('.pd-options-note').textContent).toMatch(/^Not available/);
});

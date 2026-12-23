'use strict';
// Product options (js/cart.js): the customer's choice must reach the quote list and the WhatsApp request.
const select = (label, values) =>
  `<label>${label}<select data-option="${label}"><option value="">Choose</option>${values.map((v) => `<option>${v}</option>`).join('')}</select></label>`;

let sent;
beforeEach(() => {
  jest.resetModules();
  localStorage.clear();
  document.body.innerHTML = `<h1 class="page-h1">Breaker</h1><div class="pd-options">${select('Poles', ['1P', '3P'])}${select('Rated current', ['16 A', '32 A'])}
    <input type="number" class="pd-options-qty" value="1"><p class="pd-options-pick"></p></div><div class="pd-cta"><button onclick="openWA('Breaker')">WhatsApp</button></div>`;
  window.openWA = (n) => { sent = n; };
  require('../js/cart');
});
const cart = () => JSON.parse(localStorage.getItem('buildoraCart') || '[]');
const choose = (label, value) => { document.querySelector(`[data-option="${label}"]`).value = value; };
const add = () => document.querySelector('.pd-options button').click();

test('nothing is added until every option is chosen', () => {
  choose('Poles', '3P');
  add();
  expect(cart()).toHaveLength(0);
  expect(document.activeElement.getAttribute('data-option')).toBe('Rated current');
});

test('each choice is its own line, the same choice adds to the quantity', () => {
  choose('Poles', '3P'); choose('Rated current', '32 A'); add(); add();
  choose('Rated current', '16 A'); add();
  expect(cart().map((i) => [i.name, i.qty])).toEqual([
    ['Breaker (Poles: 3P, Rated current: 32 A)', 2], ['Breaker (Poles: 3P, Rated current: 16 A)', 1]]);
});

test('the WhatsApp button sends the choice too', () => {
  choose('Poles', '1P');
  window.openWA('Breaker');
  expect(sent).toBe('Breaker (Poles: 1P), Qty: 1 pcs');
});

test('the quantity goes into the quote list; an empty or negative one counts as 1', () => {
  const qty = document.querySelector('.pd-options-qty');
  choose('Poles', '3P'); choose('Rated current', '32 A');
  qty.value = '25'; add();
  expect(cart()[0].qty).toBe(25);
  qty.value = ''; add(); qty.value = '-4'; add();
  expect(cart()[0].qty).toBe(27);
});

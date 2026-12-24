'use strict';
const search = require('../js/search');

test('typing suggests products from every category, arrows pick one, Escape closes', async () => {
  document.body.innerHTML = '<div class="site-search"><form action="/products.html"><input name="q"><ul hidden></ul></form></div>';
  global.prepareProducts = search.prepare;
  global.searchProducts = search.searchProducts;
  global.fetch = () => Promise.resolve({ json: () => Promise.resolve([
    ['PPR Pipe <b>25</b> mm', 'products/ppr.html', 'Plumbing', 'Cosmo', 'a.webp'], ['MCB 6 A', 'products/mcb.html', 'Electrical', '', 'b.webp']]) });
  require('../js/site-search');
  const input = document.querySelector('input'), list = document.querySelector('ul');
  const type = async v => { input.value = v; input.dispatchEvent(new Event('input')); await new Promise(r => setTimeout(r)); };
  const key = k => input.dispatchEvent(new KeyboardEvent('keydown', { key: k, cancelable: true }));

  await type('ppr pipe');
  expect(list.hidden).toBe(false);
  expect(list.querySelector('a').getAttribute('href')).toBe('/products/ppr.html');
  expect(list.querySelector('b b')).toBeNull();                     // names are shown as text, not as HTML
  expect(list.querySelector('.ss-all').href).toMatch(/products\.html\?q=ppr%20pipe$/);
  key('ArrowUp');
  expect(list.lastChild.getAttribute('aria-selected')).toBe('true');
  key('ArrowDown');
  expect(list.firstChild.getAttribute('aria-selected')).toBe('true');
  key('Escape');
  expect(list.hidden).toBe(true);
  await type('zzzzqq');
  expect(list.children.length).toBe(1);
  expect(list.textContent).toMatch(/Ask us/);
});

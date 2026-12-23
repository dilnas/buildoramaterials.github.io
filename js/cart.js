/*
 * Buildora Materials — Quote Cart
 * Lets visitors collect multiple products, then send one WhatsApp message
 * requesting a quote for everything at once. No prices, no payment —
 * this mirrors the existing single-product "Request a Quote" flow.
 * Self-contained: injects its own styles and DOM into every page that
 * includes this script (nav cart icon, add-to-cart buttons, drawer).
 */
(function () {
  'use strict';

  var STORAGE_KEY = 'buildoraCart';
  var DETAILS_KEY = 'buildoraQuoteDetails';
  var WA_NUMBER = '971501018048';
  var QUOTE_EMAIL = 'sales@buildoramaterials.com';
  var UNITS = ['pcs', 'm', 'length', 'roll', 'coil', 'drum', 'box', 'pack', 'set', 'sheet', 'bag', 'kg', 'litre'];
  var EMIRATES = ['Abu Dhabi', 'Ajman', 'Dubai', 'Fujairah', 'Ras Al Khaimah', 'Sharjah', 'Umm Al Quwain'];
  var CART_ICON_SVG =
    '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" ' +
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' +
    '<circle cx="9" cy="21" r="1"></circle><circle cx="20" cy="21" r="1"></circle>' +
    '<path d="M1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 2-1.61L23 6H6"></path></svg>';

  var cart = readCart();
  var details = readDetails();

  function readCart() {
    try {
      var raw = localStorage.getItem(STORAGE_KEY);
      var parsed = raw ? JSON.parse(raw) : [];
      return Array.isArray(parsed) ? parsed : [];
    } catch (e) {
      return [];
    }
  }

  function writeCart() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(cart));
    } catch (e) {
      /* localStorage unavailable (private mode, quota) — cart stays in-memory for this page view */
    }
  }

  function readDetails() {
    try {
      var d = JSON.parse(localStorage.getItem(DETAILS_KEY));
      return d && typeof d === 'object' ? d : {};
    } catch (e) {
      return {};
    }
  }

  function writeDetails() {
    try { localStorage.setItem(DETAILS_KEY, JSON.stringify(details)); } catch (e) { /* kept in memory for this page view */ }
  }

  function slugify(name) {
    return name
      .toLowerCase()
      .replace(/&/g, 'and')
      .replace(/[^a-z0-9]+/g, '-')
      .replace(/^-+|-+$/g, '');
  }

  function esc(s) {
    var d = document.createElement('div');
    d.textContent = s;
    return d.innerHTML;
  }

  function totalCount() {
    return cart.length;
  }

  function saveAndRender() {
    writeCart();
    renderBadge();
    renderDrawer();
  }

  window.addToCart = function (name, category, qty) {
    qty = qty || 1;
    name = (name || '').trim();
    if (!name) return;
    var id = slugify(name);
    var existing = cart.filter(function (i) { return i.id === id; })[0];
    if (existing) {
      existing.qty += qty;
    } else {
      cart.push({ id: id, name: name, category: category || '', qty: qty });
    }
    saveAndRender();
    showToast(name + ' added to quote list');
    if (typeof fbq !== 'undefined') {
      fbq('track', 'AddToCart', { content_name: name, content_category: category || 'Building Materials' });
    }
  };

  window.removeFromCart = function (id) {
    cart = cart.filter(function (i) { return i.id !== id; });
    saveAndRender();
  };

  window.changeCartQty = function (id, delta) {
    var item = cart.filter(function (i) { return i.id === id; })[0];
    if (!item) return;
    item.qty += delta;
    if (item.qty <= 0) {
      cart = cart.filter(function (i) { return i.id !== id; });
    }
    saveAndRender();
  };

  window.setCartQty = function (id, value) {
    var item = cart.filter(function (i) { return i.id === id; })[0];
    if (!item) return;
    var n = Math.round(parseFloat(value) * 100) / 100;
    if (n > 0) item.qty = n;
    saveAndRender();
  };

  window.setCartUnit = function (id, unit) {
    var item = cart.filter(function (i) { return i.id === id; })[0];
    if (!item || UNITS.indexOf(unit) === -1) return;
    item.unit = unit;
    writeCart();
  };

  window.clearCart = function () {
    cart = [];
    saveAndRender();
  };

  var openedFrom;
  window.openCart = function () {
    var overlay = document.getElementById('cartOverlay');
    var drawer = document.getElementById('cartDrawer');
    if (!overlay || !drawer) return;
    var mobileMenu = document.getElementById('mobile-menu');
    var hamburger = document.getElementById('hamburger-btn');
    openedFrom = document.activeElement;
    /* through the page's own toggle, so its open/closed state stays right */
    if (mobileMenu && hamburger && mobileMenu.classList.contains('open')) hamburger.click();
    overlay.classList.add('open');
    drawer.classList.add('open');
    document.body.style.overflow = 'hidden';
    drawer.querySelector('.cart-drawer-close').focus();
  };

  window.closeCart = function () {
    var overlay = document.getElementById('cartOverlay');
    var drawer = document.getElementById('cartDrawer');
    if (!overlay || !drawer || !drawer.classList.contains('open')) return;
    overlay.classList.remove('open');
    drawer.classList.remove('open');
    document.body.style.overflow = '';
    var back = openedFrom && openedFrom.offsetParent ? openedFrom : document.getElementById('hamburger-btn');
    if (back) back.focus();
  };

  function quoteText() {
    var lines = cart.map(function (i, idx) {
      return (idx + 1) + '. ' + i.name + ' (Qty: ' + i.qty + ' ' + (i.unit || UNITS[0]) + ')';
    });
    var extra = [];
    if (details.emirate) extra.push('Delivery to: ' + details.emirate);
    if (details.date) extra.push('Needed by: ' + details.date);
    if (details.ref) extra.push('LPO / project ref: ' + details.ref);
    if (details.submittals) extra.push('Please include the technical submittals.');
    return 'Hello Buildora, I would like a quote for the following:\n\n' + lines.join('\n') +
      (extra.length ? '\n\n' + extra.join('\n') : '');
  }

  window.emailCartQuote = function () {
    if (!cart.length) return;
    window.location.href = 'mailto:' + QUOTE_EMAIL + '?subject=' +
      encodeURIComponent('Quote request' + (details.ref ? ' - ' + details.ref : '')) + '&body=' + encodeURIComponent(quoteText());
  };

  window.sendCartQuote = function () {
    if (!cart.length) return;
    var msg = quoteText();
    window.open('https://wa.me/' + WA_NUMBER + '?text=' + encodeURIComponent(msg), '_blank', 'noopener');
    if (typeof fbq !== 'undefined') {
      fbq('track', 'InitiateCheckout', { num_items: cart.length });
    }
  };

  function renderBadge() {
    var n = totalCount();
    var badges = document.querySelectorAll('.cart-badge');
    for (var i = 0; i < badges.length; i++) {
      badges[i].textContent = String(n);
      badges[i].style.display = n > 0 ? 'flex' : 'none';
    }
  }

  var BOQ_NOTE = '<p class="cart-boq">Have a BOQ? Attach the file in <a href="https://wa.me/' + WA_NUMBER +
    '?text=' + encodeURIComponent('Hello Buildora, I would like a quote for a BOQ. I am attaching the file.') +
    '" target="_blank" rel="noopener">WhatsApp</a> or email it to <a href="mailto:' + QUOTE_EMAIL + '?subject=' +
    encodeURIComponent('BOQ for quotation') + '">' + QUOTE_EMAIL + '</a>.</p>';

  function options(list, chosen) {
    return list.map(function (v) { return '<option' + (v === chosen ? ' selected' : '') + '>' + v + '</option>'; }).join('');
  }

  function renderDrawer() {
    var body = document.getElementById('cartDrawerBody');
    var footer = document.getElementById('cartDrawerFooter');
    if (!body || !footer) return;
    var fields = 'button,input,select', held = [].indexOf.call(body.querySelectorAll(fields), document.activeElement);
    if (!cart.length) {
      body.innerHTML = '<div class="cart-empty">Your quote list is empty.<br>Browse products and tap the <strong>+</strong> button to add items.</div>' + BOQ_NOTE;
      footer.style.display = 'none';
      if (held > -1) document.querySelector('.cart-drawer-close').focus();
      return;
    }
    footer.style.display = 'flex';
    var html = '';
    for (var i = 0; i < cart.length; i++) {
      var item = cart[i];
      html +=
        '<div class="cart-item">' +
          '<div class="cart-item-name">' + esc(item.name) + '</div>' +
          '<div class="cart-item-qty">' +
            '<button type="button" onclick="changeCartQty(\'' + item.id + '\', -1)" aria-label="Decrease quantity">−</button>' +
            '<input type="number" min="0.01" step="any" inputmode="decimal" value="' + Number(item.qty) + '" onchange="setCartQty(\'' + item.id + '\', this.value)" aria-label="Quantity of ' + esc(item.name) + '">' +
            '<button type="button" onclick="changeCartQty(\'' + item.id + '\', 1)" aria-label="Increase quantity">+</button>' +
            '<select onchange="setCartUnit(\'' + item.id + '\', this.value)" aria-label="Unit for ' + esc(item.name) + '">' + options(UNITS, item.unit || UNITS[0]) + '</select>' +
          '</div>' +
          '<button type="button" class="cart-item-remove" onclick="removeFromCart(\'' + item.id + '\')" aria-label="Remove ' + esc(item.name) + '">&times;</button>' +
        '</div>';
    }
    body.innerHTML = html + BOQ_NOTE;
    if (held > -1) {   /* redrawing must not throw keyboard focus to the top of the page */
      var again = body.querySelectorAll(fields);
      again[Math.min(held, again.length - 1)].focus();
    }
  }

  var toastTimer;
  function showToast(text) {
    var toast = document.getElementById('cartToast');
    if (!toast) return;
    toast.textContent = text;
    toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toast.classList.remove('show'); }, 2200);
  }

  function injectStyles() {
    if (document.getElementById('cart-inline-styles')) return;
    var css =
      '.cart-trigger-btn{position:relative;display:inline-flex;align-items:center;justify-content:center;' +
      'width:40px;height:40px;border-radius:50%;border:2px solid var(--green,#1A5C50);background:transparent;' +
      'color:var(--green,#1A5C50);cursor:pointer;flex-shrink:0;transition:background .18s,color .18s;}' +
      '.cart-trigger-btn:hover{background:var(--green,#1A5C50);color:#fff;}' +
      '.cart-trigger-btn-mobile{width:100%;border-radius:var(--radius-sm,4px);gap:8px;}' +
      '.cart-badge{position:absolute;top:-6px;right:-6px;min-width:18px;height:18px;padding:0 4px;' +
      'border-radius:9px;background:var(--orange,#F5A020);color:#1C2321;font-family:"Barlow Condensed",sans-serif;' +
      'font-size:11px;font-weight:700;align-items:center;justify-content:center;display:none;}' +
      '.cart-trigger-btn-mobile .cart-badge{position:static;margin-left:4px;display:inline-flex;}' +
      '.item-cart-btn{position:absolute;top:8px;right:8px;width:30px;height:30px;border-radius:50%;' +
      'border:none;background:#fff;color:var(--green,#1A5C50);box-shadow:0 2px 8px rgba(0,0,0,0.18);' +
      'font-size:18px;line-height:1;cursor:pointer;display:flex;align-items:center;justify-content:center;' +
      'z-index:2;transition:background .18s,color .18s,transform .18s;}' +
      '.item-cart-btn:hover{background:var(--orange,#F5A020);color:#1C2321;transform:scale(1.08);}' +
      '.item-cart-btn.added{background:var(--green,#1A5C50);color:#fff;}' +
      '.pd-cart-btn{margin-left:10px;}' +
      '.pd-options{margin-top:26px;padding:2px 18px 18px;border:2px solid var(--green,#1A5C50);border-radius:8px;background:#f6f8f7;}' +
      '.pd-options-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;}' +
      '.pd-options label{display:flex;flex-direction:column;gap:5px;font-size:14px;font-weight:600;color:#1C2321;}' +
      '.pd-options select,.pd-options input{box-sizing:border-box;width:100%;border:1px solid #8a9490;border-radius:4px;background:#fff;color:#1C2321;font:inherit;font-size:16px;font-weight:400;padding:10px 8px;}' +
      '.pd-options-pick{min-height:21px;margin:12px 0;font-size:14px;line-height:1.5;color:#1C2321;}' +
      '.cart-overlay{position:fixed;inset:0;background:rgba(0,0,0,0.45);opacity:0;visibility:hidden;' +
      'transition:opacity .25s;z-index:100000;}' +
      '.cart-overlay.open{opacity:1;visibility:visible;}' +
      '.cart-drawer{position:fixed;top:0;right:0;height:100vh;width:min(400px,92vw);background:#fff;' +
      'transform:translateX(100%);visibility:hidden;transition:transform .3s ease,visibility 0s .3s;' +
      'z-index:100001;display:flex;flex-direction:column;font-family:"Inter",sans-serif;}' +
      '.cart-drawer.open{transform:translateX(0);visibility:visible;transition:transform .3s ease;box-shadow:-8px 0 32px rgba(0,0,0,0.18);}' +
      '.cart-drawer-header{display:flex;align-items:center;justify-content:space-between;padding:20px 22px;' +
      'border-bottom:1px solid var(--border,#e0e0e0);}' +
      '.cart-drawer-header h3{font-family:"Barlow Condensed",sans-serif;font-size:20px;font-weight:800;' +
      'color:var(--green,#1A5C50);text-transform:uppercase;letter-spacing:.03em;}' +
      '.cart-drawer-close{background:none;border:none;font-size:26px;line-height:1;color:#666;cursor:pointer;padding:4px 8px;}' +
      '.cart-drawer-close:hover{color:var(--orange,#F5A020);}' +
      '.cart-drawer-body{flex:1;overflow-y:auto;padding:10px 22px;}' +
      '.cart-empty{padding:40px 0;text-align:center;color:var(--grey-text,#666);font-size:14px;line-height:1.6;}' +
      '.cart-item{display:flex;flex-wrap:wrap;align-items:center;gap:10px;padding:14px 0;border-bottom:1px solid var(--border,#e0e0e0);}' +
      '.cart-item-name{flex:1 1 100%;font-size:14px;font-weight:600;color:#222;line-height:1.35;}' +
      '.cart-item-qty{display:flex;align-items:center;gap:8px;flex-shrink:0;}' +
      '.cart-item-qty button{width:24px;height:24px;border-radius:50%;border:1px solid var(--border,#e0e0e0);' +
      'background:#fff;cursor:pointer;font-size:14px;line-height:1;display:flex;align-items:center;justify-content:center;}' +
      '.cart-item-qty button:hover{border-color:var(--orange,#F5A020);color:var(--orange,#F5A020);}' +
      '.cart-item-qty input,.cart-item-qty select,.cart-details input,.cart-details select{border:1px solid #8a9490;border-radius:4px;' +
      'background:#fff;color:#1C2321;font:inherit;font-size:16px;padding:5px 6px;}' +
      '.cart-item-qty input{width:72px;text-align:center;font-weight:700;}' +
      '.cart-details{display:grid;grid-template-columns:1fr 1fr;gap:8px 10px;font-size:13px;color:#1C2321;}' +
      '.cart-details label{display:flex;flex-direction:column;gap:3px;min-width:0;}.cart-details .wide{grid-column:1/-1;}' +
      '.cart-details .check{flex-direction:row;align-items:center;gap:8px;font-size:14px;}' +
      '.cart-boq{font-size:13.5px;line-height:1.5;color:#1C2321;padding:12px 0;margin:0;}.cart-boq a{color:var(--green,#1A5C50);text-decoration:underline;}' +
      '.cart-clear{background:none;border:none;color:#5F6B66;font-size:13px;text-decoration:underline;cursor:pointer;padding:4px;}' +
      '.cart-item-remove{background:none;border:none;font-size:20px;color:#5F6B66;cursor:pointer;flex-shrink:0;padding:2px 4px;}' +
      '.cart-item-remove:hover{color:#e53935;}' +
      '.cart-drawer-footer{display:flex;flex-direction:column;gap:10px;padding:18px 22px 22px;' +
      'border-top:1px solid var(--border,#e0e0e0);}' +
      '.cart-drawer-footer .btn{width:100%;}' +
      '.cart-toast{position:fixed;bottom:24px;left:50%;transform:translateX(-50%) translateY(20px);' +
      'background:var(--green,#1A5C50);color:#fff;padding:12px 22px;border-radius:6px;font-size:14px;' +
      'font-weight:600;box-shadow:0 6px 20px rgba(0,0,0,0.2);opacity:0;pointer-events:none;' +
      'transition:opacity .25s,transform .25s;z-index:100002;}' +
      '.cart-toast.show{opacity:1;transform:translateX(-50%) translateY(0);}';
    var style = document.createElement('style');
    style.id = 'cart-inline-styles';
    style.textContent = css;
    document.head.appendChild(style);
  }

  function buildTriggerButton(mobile) {
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = mobile ? 'btn btn-green-outline cart-trigger-btn cart-trigger-btn-mobile' : 'cart-trigger-btn';
    btn.setAttribute('aria-label', 'Open quote list');
    btn.addEventListener('click', window.openCart);
    if (mobile) {
      btn.innerHTML = CART_ICON_SVG + ' View Quote List <span class="cart-badge">0</span>';
    } else {
      btn.innerHTML = CART_ICON_SVG + '<span class="cart-badge">0</span>';
    }
    return btn;
  }

  function injectTriggers() {
    var navActions = document.querySelectorAll('.nav-actions');
    for (var i = 0; i < navActions.length; i++) {
      if (navActions[i].querySelector('.cart-trigger-btn')) continue;
      navActions[i].insertBefore(buildTriggerButton(false), navActions[i].firstChild);
    }
    var mobileBtns = document.querySelectorAll('.mobile-btns');
    for (var j = 0; j < mobileBtns.length; j++) {
      if (mobileBtns[j].querySelector('.cart-trigger-btn')) continue;
      mobileBtns[j].insertBefore(buildTriggerButton(true), mobileBtns[j].firstChild);
    }
  }

  function injectItemCardButtons() {
    var cards = document.querySelectorAll('.item-card');
    for (var i = 0; i < cards.length; i++) {
      var card = cards[i];
      if (card.querySelector('.item-cart-btn')) continue;
      var nameEl = card.querySelector('.item-name');
      if (!nameEl) continue;
      var name = nameEl.textContent.trim();
      if (!name) continue;
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'item-cart-btn';
      btn.title = 'Add to quote list';
      btn.setAttribute('aria-label', 'Add ' + name + ' to quote list');
      btn.textContent = '+';
      (function (btn, name) {
        btn.addEventListener('click', function (e) {
          e.preventDefault();
          e.stopPropagation();
          window.addToCart(name);
          btn.textContent = '✓';
          btn.classList.add('added');
          setTimeout(function () {
            btn.textContent = '+';
            btn.classList.remove('added');
          }, 900);
        });
      })(btn, name);
      card.appendChild(btn);
    }
  }

  function injectPdCtaButton() {
    var pdCta = document.querySelector('.pd-cta');
    if (!pdCta || pdCta.querySelector('.pd-cart-btn')) return;
    var waBtn = pdCta.querySelector('button[onclick*="openWA"]');
    var name = '';
    if (waBtn) {
      var m = waBtn.getAttribute('onclick').match(/openWA\('((?:[^'\\]|\\.)+)'\)/);
      if (m) name = m[1].replace(/\\(.)/g, '$1').replace(/&amp;/g, '&');
    }
    if (!name) {
      var h1 = document.querySelector('.page-h1');
      if (h1) name = h1.textContent.trim();
    }
    if (!name) return;
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'btn btn-green-outline pd-cart-btn';
    btn.textContent = '+ Add to Quote List';
    btn.addEventListener('click', function () { if (optionsReady()) window.addToCart(withOptions(name), '', chosenQty()); });
    pdCta.appendChild(btn);
    initOptions(name);
  }

  /* Product options (pole, current, colour...): the choice goes into the quote list and the WhatsApp request. */
  function chosenOptions() {
    return [].filter.call(document.querySelectorAll('.pd-options select'), function (s) { return s.value; })
      .map(function (s) { return s.getAttribute('data-option') + ': ' + s.value; }).join(', ');
  }

  function withOptions(name) {
    var picked = chosenOptions();
    return picked ? name + ' (' + picked + ')' : name;
  }

  function chosenQty() {
    var field = document.querySelector('.pd-options-qty');
    return Math.max(1, Math.round(field && Number(field.value)) || 1);
  }

  /* true when every option is chosen; otherwise points the customer to the first missing one */
  function optionsReady() {
    var missing = [].filter.call(document.querySelectorAll('.pd-options select'), function (s) { return !s.value; })[0];
    if (!missing) return true;
    showToast('Please choose: ' + missing.getAttribute('data-option'));
    missing.focus();
    return false;
  }

  function initOptions(name) {
    var box = document.querySelector('.pd-options');
    if (!box) return;
    var pick = box.querySelector('.pd-options-pick');
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'btn btn-orange';
    btn.textContent = '+ Add to Quote List';
    btn.addEventListener('click', function () { if (optionsReady()) window.addToCart(withOptions(name), '', chosenQty()); });
    box.appendChild(btn);
    box.addEventListener('change', function () { pick.textContent = chosenOptions() ? 'Your choice: ' + chosenOptions() : ''; });
    var openWA = window.openWA;
    if (openWA) window.openWA = function (n) { openWA(withOptions(n) + ', Qty: ' + chosenQty() + ' pcs'); };
  }

  function injectDrawer() {
    if (document.getElementById('cartOverlay')) return;

    var overlay = document.createElement('div');
    overlay.id = 'cartOverlay';
    overlay.className = 'cart-overlay';
    overlay.addEventListener('click', window.closeCart);
    document.body.appendChild(overlay);

    var drawer = document.createElement('div');
    drawer.id = 'cartDrawer';
    drawer.className = 'cart-drawer';
    drawer.setAttribute('role', 'dialog');
    drawer.setAttribute('aria-modal', 'true');
    drawer.setAttribute('aria-label', 'Quote list');
    drawer.innerHTML =
      '<div class="cart-drawer-header">' +
        '<h3>Your Quote List</h3>' +
        '<button type="button" class="cart-drawer-close" onclick="closeCart()" aria-label="Close quote list">&times;</button>' +
      '</div>' +
      '<div class="cart-drawer-body" id="cartDrawerBody"></div>' +
      '<div class="cart-drawer-footer" id="cartDrawerFooter">' +
        '<div class="cart-details">' +
          '<label>Delivery to<select data-detail="emirate"><option value="">Choose emirate</option>' + options(EMIRATES, details.emirate) + '</select></label>' +
          '<label>Needed by<input type="date" data-detail="date"></label>' +
          '<label class="wide">LPO / project ref (optional)<input type="text" maxlength="80" data-detail="ref"></label>' +
          '<label class="wide check"><input type="checkbox" data-detail="submittals"> Include technical submittals</label>' +
        '</div>' +
        '<button type="button" class="btn btn-orange" onclick="sendCartQuote()">Send Quote Request via WhatsApp</button>' +
        '<button type="button" class="btn btn-green-outline" onclick="emailCartQuote()">Send by Email</button>' +
        '<button type="button" class="cart-clear" onclick="clearCart()">Clear list</button>' +
      '</div>';
    document.body.appendChild(drawer);
    drawer.querySelectorAll('[data-detail]').forEach(function (field) {
      var key = field.getAttribute('data-detail');
      if (field.type === 'checkbox') field.checked = !!details[key];
      else field.value = details[key] || '';
      field.addEventListener('change', function () {
        details[key] = field.type === 'checkbox' ? field.checked : field.value.trim();
        writeDetails();
      });
    });

    var toast = document.createElement('div');
    toast.id = 'cartToast';
    toast.className = 'cart-toast';
    toast.setAttribute('role', 'status');
    document.body.appendChild(toast);

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') {
        window.closeCart();
        var burger = document.getElementById('hamburger-btn');
        if (burger && burger.classList.contains('open')) { burger.click(); burger.focus(); }
      }
      if (e.key === 'Tab' && drawer.classList.contains('open')) {
        var stops = [].filter.call(drawer.querySelectorAll('button,input,select,a[href]'), function (b) { return b.offsetParent; });
        var last = stops[stops.length - 1];
        if (document.activeElement === (e.shiftKey ? stops[0] : last)) { e.preventDefault(); (e.shiftKey ? last : stops[0]).focus(); }
      }
    });
  }

  function init() {
    injectStyles();
    injectTriggers();
    injectItemCardButtons();
    injectPdCtaButton();
    injectDrawer();
    renderBadge();
    renderDrawer();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();

/* Register the caching service worker (see /sw.js) after the page has
   finished loading, so it never competes with the initial page load. */
if ('serviceWorker' in navigator) {
  window.addEventListener('load', function () {
    navigator.serviceWorker.register('/sw.js').catch(function () {});
  });
}

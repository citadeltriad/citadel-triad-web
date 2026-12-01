/* Citadel POS packages section: monthly/yearly switch, package pick, hardware list, WhatsApp brief. */
(function () {
  'use strict';
  var WA = '94762441238';
  var state = { plan: '', hw: [], billing: 'm' };

  function lang() { return document.documentElement.dataset.lang === 'si' ? 'si' : 'en'; }
  function tr(key, fallback) {
    var T = window.EXACT_SITE_TRANSLATIONS || {};
    var v = key.split('.').reduce(function (o, k) { return o && o[k]; }, T[lang()]);
    return typeof v === 'string' ? v : fallback;
  }
  function qsa(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }

  function setBilling(b) {
    state.billing = b;
    qsa('.pkg-billing-btn').forEach(function (btn) {
      var on = btn.dataset.billing === b;
      btn.classList.toggle('is-active', on);
      btn.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    qsa('[data-price-m]').forEach(function (el) { el.textContent = el.getAttribute('data-price-' + b); });
    qsa('.pkg-per').forEach(function (el) {
      var key = b === 'y' ? 'posp.price.perY' : 'posp.price.perM';
      el.setAttribute('data-i18n', key);
      el.textContent = tr(key, el.getAttribute('data-per-' + b));
    });
  }

  function hwName(code) {
    return tr('posp.hw.' + code + '.t', code);
  }

  function render() {
    var planEl = document.querySelector('.pkg-builder-plan');
    var hwEl = document.querySelector('.pkg-builder-hw');
    if (planEl) {
      if (state.plan) { planEl.setAttribute('data-i18n', 'posp.' + state.plan + '.name'); planEl.textContent = tr('posp.' + state.plan + '.name', state.plan); }
      else { planEl.setAttribute('data-i18n', 'posp.b.none'); planEl.textContent = tr('posp.b.none', 'Not chosen yet'); }
    }
    if (hwEl) {
      if (state.hw.length) { hwEl.removeAttribute('data-i18n'); hwEl.textContent = state.hw.map(hwName).join(', '); }
      else { hwEl.setAttribute('data-i18n', 'posp.b.none'); hwEl.textContent = tr('posp.b.none', 'Not chosen yet'); }
    }
    qsa('.pkg').forEach(function (card) { card.classList.toggle('is-picked', card.dataset.plan === state.plan); });
    var send = document.querySelector('.pkg-builder-send');
    if (send) {
      var lines = [tr('posp.b.msgHello', 'Hello Citadel IT Solutions, I would like a quote for Citadel POS.')];
      if (state.plan) lines.push(tr('posp.b.msgPackage', 'Package') + ': ' + tr('posp.' + state.plan + '.name', state.plan));
      if (state.hw.length) lines.push(tr('posp.b.msgHardware', 'Hardware') + ': ' + state.hw.map(hwName).join(', '));
      send.setAttribute('href', 'https://wa.me/' + WA + '?text=' + encodeURIComponent(lines.join('\n')));
    }
  }

  function init() {
    if (!document.querySelector('.pos-pkgs')) return;
    qsa('.pkg-billing-btn').forEach(function (btn) {
      btn.addEventListener('click', function () { setBilling(btn.dataset.billing); });
    });
    qsa('[data-pick-plan]').forEach(function (a) {
      a.addEventListener('click', function () { state.plan = a.getAttribute('data-pick-plan'); render(); });
    });
    qsa('.pkg-hw-add').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var code = btn.dataset.hw, i = state.hw.indexOf(code);
        if (i === -1) state.hw.push(code); else state.hw.splice(i, 1);
        btn.setAttribute('aria-pressed', i === -1 ? 'true' : 'false');
        render();
      });
    });
    /* Re-render after a language switch, once the page text has been swapped. */
    new MutationObserver(function () { setTimeout(function () { render(); if (document.querySelector('.pkg-billing-btn')) setBilling(state.billing); }, 0); })
      .observe(document.documentElement, { attributes: true, attributeFilter: ['data-lang'] });
    render();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

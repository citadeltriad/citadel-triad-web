/* POS hardware shop: category filter and a list the visitor sends on WhatsApp.
   The list lives in this tab only (sessionStorage). Nothing is sent to or stored on this website. */
(function () {
  var cards = [].slice.call(document.querySelectorAll('.hw-card'));
  var box = document.getElementById('hwList');
  if (!cards.length || !box) return;
  var KEY = 'citadel-hw-list';
  var products = {};
  cards.forEach(function (c) { products[c.dataset.hwId] = { card: c, name: c.dataset.hwName, price: +c.dataset.hwPrice }; });

  /* ---- filter ---- */
  var chips = [].slice.call(document.querySelectorAll('[data-hw-filter]'));
  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      var f = chip.dataset.hwFilter;
      chips.forEach(function (c) { var on = c === chip; c.classList.toggle('is-on', on); c.setAttribute('aria-pressed', String(on)); });
      cards.forEach(function (c) { c.hidden = f !== 'all' && c.dataset.hwCat !== f; });
      if (window.ScrollTrigger) window.ScrollTrigger.refresh();
    });
  });

  /* ---- list ---- */
  var list = {};
  try {
    var saved = JSON.parse(sessionStorage.getItem(KEY) || '{}');
    Object.keys(saved).forEach(function (id) { if (products[id] && saved[id] > 0) list[id] = Math.min(999, Math.floor(saved[id])); });
  } catch (e) {}
  var itemsEl = document.getElementById('hwItems');
  var lkr = function (n) { return 'LKR ' + n.toLocaleString('en-US'); };
  var shownName = function (id) { return products[id].card.querySelector('.hw-name').textContent; };

  function change(id, by) {
    list[id] = Math.min(999, (list[id] || 0) + by);
    if (list[id] <= 0) delete list[id];
  }

  function step(id, by, sign) {
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'hw-step'; b.textContent = sign;
    b.setAttribute('aria-label', sign + ' ' + shownName(id));
    b.dataset.step = id + by;
    b.addEventListener('click', function () {
      change(id, by); render();
      var again = itemsEl.querySelector('[data-step="' + id + by + '"]');
      if (again) again.focus();
    });
    return b;
  }

  function render() {
    var ids = Object.keys(list), total = 0, count = 0;
    var lines = ['Hello Citadel, I would like a quotation for:', ''];
    itemsEl.textContent = '';
    ids.forEach(function (id) {
      var p = products[id], n = list[id];
      total += p.price * n; count += n;
      lines.push(n + ' x ' + p.name + ' (' + lkr(p.price * n) + ')');
      var li = document.createElement('li'), name = document.createElement('span'), qty = document.createElement('span'), num = document.createElement('span');
      name.textContent = shownName(id); qty.className = 'hw-qty'; num.textContent = n;
      qty.appendChild(step(id, -1, '\u2212')); qty.appendChild(num); qty.appendChild(step(id, 1, '+'));
      li.appendChild(name); li.appendChild(qty); itemsEl.appendChild(li);
    });
    lines.push('', 'Website total: ' + lkr(total));
    document.getElementById('hwCount').textContent = count;
    document.getElementById('hwTotal').textContent = lkr(total);
    var wa = (window.CITADEL_CONTACT && window.CITADEL_CONTACT.whatsapp) || '94762441238';
    document.getElementById('hwSend').href = 'https://wa.me/' + wa + '?text=' + encodeURIComponent(lines.join('\n'));
    box.hidden = !ids.length;
    try { sessionStorage.setItem(KEY, JSON.stringify(list)); } catch (e) {}
  }

  document.querySelectorAll('[data-hw-add]').forEach(function (b) {
    b.addEventListener('click', function () {
      b.dataset.hwAdd.split(',').forEach(function (id) { if (products[id]) change(id, 1); });
      render();
    });
  });
  document.getElementById('hwClear').addEventListener('click', function () { list = {}; render(); });
  /* Item names follow the page language. */
  new MutationObserver(render).observe(document.documentElement, { attributes: true, attributeFilter: ['data-lang'] });
  render();
})();

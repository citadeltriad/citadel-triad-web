/* ==========================================================================
   CITADEL IT SOLUTIONS — DIGITAL MARKETING PAGE
   js/dm.js

   Five small enhancements, no libraries:
   1. "At a glance" number slider (Previous / Next buttons, Left / Right keys)
   2. Industries list (click, hover, focus and arrow keys)
   3. Floating tiles pause while they are off screen or the tab is hidden
   4. Hub connectors drawn as one inline SVG that follows the card positions
   5. Package prices switch between monthly and yearly billing
   Loaded on it/digital-marketing.html only; exits quietly everywhere else.
   ========================================================================== */
(function () {
  'use strict';

  function ready(fn) {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', fn);
    else fn();
  }

  ready(function () {
    var page = document.querySelector('.dm-page');
    if (!page) return;
    initStats(page);
    initIndustries(page);
    initFloatPause(page);
    initHubLines(page);
    initPlans(page);
  });

  function initStats(page) {
    var root = page.querySelector('[data-dm-stats]');
    if (!root) return;
    var slides = Array.prototype.slice.call(root.querySelectorAll('.dm-slide'));
    if (!slides.length) return;
    var prev = root.querySelector('[data-dm-prev]');
    var next = root.querySelector('[data-dm-next]');
    var index = 0;

    function show(n) {
      index = (n + slides.length) % slides.length;
      slides.forEach(function (slide, i) {
        var active = i === index;
        slide.classList.toggle('is-active', active);
        slide.setAttribute('aria-hidden', active ? 'false' : 'true');
      });
    }

    show(0);

    if (prev) prev.addEventListener('click', function () { show(index - 1); });
    if (next) next.addEventListener('click', function () { show(index + 1); });

    root.addEventListener('keydown', function (event) {
      if (event.key === 'ArrowLeft') {
        event.preventDefault();
        show(index - 1);
      } else if (event.key === 'ArrowRight') {
        event.preventDefault();
        show(index + 1);
      }
    });
  }

  function initIndustries(page) {
    var root = page.querySelector('[data-dm-ind]');
    if (!root) return;
    var rows = Array.prototype.slice.call(root.querySelectorAll('[data-dm-row]'));
    var slides = Array.prototype.slice.call(root.querySelectorAll('.dm-ind-slide'));
    var pager = root.querySelector('[data-dm-pager-current]');
    if (!rows.length) return;

    function set(n) {
      n = (n + rows.length) % rows.length;
      rows.forEach(function (row, i) {
        var active = i === n;
        row.classList.toggle('is-active', active);
        row.setAttribute('aria-pressed', active ? 'true' : 'false');
      });
      slides.forEach(function (slide, i) {
        var active = i === n;
        slide.classList.toggle('is-active', active);
        slide.setAttribute('aria-hidden', active ? 'false' : 'true');
      });
      if (pager) pager.textContent = (n + 1 < 10 ? '0' : '') + (n + 1);
    }

    rows.forEach(function (row, i) {
      row.addEventListener('click', function () { set(i); });
      row.addEventListener('pointerenter', function (event) {
        if (event.pointerType !== 'mouse') return;
        set(i);
      });
      row.addEventListener('focus', function () { set(i); });
      row.addEventListener('keydown', function (event) {
        var step = 0;
        if (event.key === 'ArrowDown' || event.key === 'ArrowRight') step = 1;
        else if (event.key === 'ArrowUp' || event.key === 'ArrowLeft') step = -1;
        else return;
        event.preventDefault();
        rows[(i + step + rows.length) % rows.length].focus();
      });
    });

    set(0);
  }

  function initFloatPause(page) {
    var zones = Array.prototype.slice.call(page.querySelectorAll('.dm-tools'));
    if (!zones.length) return;
    var onScreen = new Map();

    function apply(zone) {
      zone.classList.toggle('dm-idle', document.hidden || onScreen.get(zone) === false);
    }

    if ('IntersectionObserver' in window) {
      var observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          onScreen.set(entry.target, entry.isIntersecting);
          apply(entry.target);
        });
      }, { rootMargin: '100px' });
      zones.forEach(function (zone) { observer.observe(zone); });
    }

    document.addEventListener('visibilitychange', function () {
      zones.forEach(apply);
    });
  }

  /* Monthly / Yearly switch. Each card keeps its two prices in
     data-price-monthly / data-price-yearly; this only formats and shows them. */
  function initPlans(page) {
    var root = page.querySelector('[data-dm-plans]');
    if (!root) return;
    var buttons = root.querySelectorAll('[data-billing-choice]');
    var cards = root.querySelectorAll('[data-price-monthly]');
    var row = root.querySelector('.dm-plan-scroll');
    var featured = root.querySelector('.dm-plan.is-featured');
    if (!buttons.length || !cards.length) return;

    var billing = 'monthly';

    function groupByThousands(value) {
      return String(value).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
    }
    function plansCopy() {
      var language = document.documentElement.dataset.lang === 'si' ? 'si' : 'en';
      var bank = (window.EXACT_SITE_TRANSLATIONS || {})[language] || {};
      return (bank.it && bank.it.dm && bank.it.dm.plans) || {};
    }
    function render() {
      var copy = plansCopy();
      var attribute = billing === 'yearly' ? 'data-price-yearly' : 'data-price-monthly';
      var period = billing === 'yearly'
        ? (copy.perYear || '/ year')
        : (copy.perMonth || '/ month');

      cards.forEach(function (card) {
        var raw = parseInt(card.getAttribute(attribute), 10);
        var amount = card.querySelector('[data-price-amount]');
        var periodEl = card.querySelector('[data-price-period]');
        if (amount) amount.textContent = isFinite(raw) ? 'LKR ' + groupByThousands(raw) : '';
        if (periodEl) periodEl.textContent = period;
      });

      buttons.forEach(function (button) {
        var isActive = button.getAttribute('data-billing-choice') === billing;
        button.classList.toggle('is-active', isActive);
        button.setAttribute('aria-pressed', String(isActive));
      });
    }

    buttons.forEach(function (button) {
      button.addEventListener('click', function () {
        var next = button.getAttribute('data-billing-choice') === 'yearly' ? 'yearly' : 'monthly';
        if (next === billing) return;
        billing = next;
        render();
      });
    });

    render();
    window.addEventListener('langchange', render);

    /* Phones: start with the featured plan in view. */
    if (row && featured && window.matchMedia && window.matchMedia('(max-width: 639px)').matches) {
      row.scrollLeft = featured.offsetLeft - 16;
    }
  }

  function initHubLines(page) {
    var grid = page.querySelector('.dm-hub-grid');
    var svg = grid && grid.querySelector('.dm-hub-lines');
    var centre = grid && grid.querySelector('.dm-hub-centre');
    if (!grid || !svg || !centre) return;
    var cards = Array.prototype.slice.call(grid.querySelectorAll('.dm-hub-card'));
    if (!cards.length) return;

    var NS = 'http://www.w3.org/2000/svg';
    var pending = null;

    function node(name, attrs) {
      var el = document.createElementNS(NS, name);
      Object.keys(attrs).forEach(function (key) { el.setAttribute(key, attrs[key]); });
      return el;
    }

    function draw() {
      pending = null;
      var box = grid.getBoundingClientRect();
      if (!box.width || !box.height) return;
      var tile = centre.querySelector('.dm-hub-tile') || centre;
      var tileBox = tile.getBoundingClientRect();
      var centres = [];

      cards.forEach(function (card) {
        var rect = card.getBoundingClientRect();
        var isLeft = rect.right <= tileBox.left;
        var isRight = rect.left >= tileBox.right;
        if (!isLeft && !isRight) return;
        centres.push({
          side: isLeft ? 'left' : 'right',
          startX: (isLeft ? rect.right : rect.left) - box.left,
          startY: rect.top - box.top + rect.height / 2
        });
      });

      svg.setAttribute('viewBox', '0 0 ' + box.width + ' ' + box.height);
      while (svg.firstChild) svg.removeChild(svg.firstChild);

      ['left', 'right'].forEach(function (side) {
        var group = centres.filter(function (item) { return item.side === side; });
        group.forEach(function (item, index) {
          var endX = (side === 'left' ? tileBox.left : tileBox.right) - box.left;
          var endY = tileBox.top - box.top + tileBox.height / 2;
          var d = 'M' + item.startX + ' ' + item.startY;
          if (index === 1) {
            d += ' L' + endX + ' ' + endY;
          } else {
            var mid = (item.startX + endX) / 2;
            d += ' C' + mid + ' ' + item.startY + ' ' + mid + ' ' + endY + ' ' + endX + ' ' + endY;
          }
          svg.appendChild(node('path', { d: d, 'vector-effect': 'non-scaling-stroke' }));
          svg.appendChild(node('circle', { cx: endX, cy: endY, r: 3 }));
        });
      });
    }

    function schedule() {
      if (pending) return;
      pending = window.requestAnimationFrame ? window.requestAnimationFrame(draw) : setTimeout(draw, 16);
    }

    if ('ResizeObserver' in window) new ResizeObserver(schedule).observe(grid);
    window.addEventListener('resize', schedule);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(schedule);
    schedule();
  }
})();

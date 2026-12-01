/* ==========================================================================
   CITADEL IT SOLUTIONS — DIGITAL MARKETING PAGE
   js/dm.js

   Two small enhancements, no libraries:
   1. "At a glance" number slider (Previous / Next buttons, Left / Right keys)
   2. Industries list (click, hover, focus and arrow keys)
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
})();

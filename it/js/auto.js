/* ==========================================================================
   CITADEL IT SOLUTIONS — BUSINESS AUTOMATION PAGE
   js/auto.js

   Three small enhancements, no libraries:
   1. Floating cards and the sync icon animate only while their section is
      on screen and the tab is visible (.is-live / .is-paused).
   2. Each mock-up plays its short sequence (ticks, replies, filled fields)
      when it scrolls into view, and resets once it is fully off screen.
   3. Industry examples are ARIA tabs: click, arrow keys, Home and End.
   Loaded on it/automation.html only; exits quietly everywhere else.
   With reduced motion, every mock-up shows its finished state at once.
   ========================================================================== */
(function () {
  'use strict';

  function ready(fn) {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', fn);
    else fn();
  }

  function reducedMotion() {
    return !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
  }

  ready(function () {
    var page = document.querySelector('.au-page');
    if (!page) return;
    var canAnimate = !reducedMotion() && 'IntersectionObserver' in window;
    // Without this class the CSS shows every mock-up in its finished state.
    if (canAnimate) document.documentElement.classList.add('au-js');
    initLive(page, canAnimate);
    initSequences(page, canAnimate);
    initTabs(page);
  });

  function initLive(page, canAnimate) {
    if (!canAnimate) return;
    var zones = page.querySelectorAll('.au-hero, .au-show');
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        entry.target.classList.toggle('is-live', entry.isIntersecting);
      });
    }, { rootMargin: '100px 0px' });
    Array.prototype.forEach.call(zones, function (zone) { io.observe(zone); });

    document.addEventListener('visibilitychange', function () {
      page.classList.toggle('is-paused', document.hidden);
    });
  }

  function initSequences(page, canAnimate) {
    if (!canAnimate) return;
    var mocks = page.querySelectorAll('[data-au-seq]');
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting && entry.intersectionRatio >= 0.45) {
          entry.target.classList.add('is-run');
        } else if (!entry.isIntersecting) {
          entry.target.classList.remove('is-run');
        }
      });
    }, { threshold: [0, 0.45] });
    Array.prototype.forEach.call(mocks, function (mock) { io.observe(mock); });
  }

  function initTabs(page) {
    var root = page.querySelector('[data-au-tabs]');
    if (!root) return;
    var tabs = Array.prototype.slice.call(root.querySelectorAll('[role="tab"]'));
    var panels = Array.prototype.slice.call(root.querySelectorAll('[role="tabpanel"]'));
    if (!tabs.length) return;

    // Fetch every example photo once the section is close, so switching tabs never waits.
    var imgs = root.querySelectorAll('img[loading="lazy"]');
    function eager() { Array.prototype.forEach.call(imgs, function (img) { img.loading = 'eager'; }); }
    if ('IntersectionObserver' in window) {
      var near = new IntersectionObserver(function (entries) {
        if (entries.some(function (en) { return en.isIntersecting; })) { eager(); near.disconnect(); }
      }, { rootMargin: '600px 0px' });
      near.observe(root);
    } else {
      eager();
    }

    function select(n, focus) {
      n = (n + tabs.length) % tabs.length;
      tabs.forEach(function (tab, i) {
        var active = i === n;
        tab.classList.toggle('is-active', active);
        tab.setAttribute('aria-selected', active ? 'true' : 'false');
        tab.tabIndex = active ? 0 : -1;
      });
      panels.forEach(function (panel, i) {
        panel.classList.toggle('is-active', i === n);
      });
      if (focus) tabs[n].focus();
    }

    tabs.forEach(function (tab, i) {
      tab.addEventListener('click', function () { select(i, false); });
      tab.addEventListener('keydown', function (event) {
        var key = event.key;
        if (key === 'ArrowDown' || key === 'ArrowRight') { event.preventDefault(); select(i + 1, true); }
        else if (key === 'ArrowUp' || key === 'ArrowLeft') { event.preventDefault(); select(i - 1, true); }
        else if (key === 'Home') { event.preventDefault(); select(0, true); }
        else if (key === 'End') { event.preventDefault(); select(tabs.length - 1, true); }
      });
    });
  }
})();

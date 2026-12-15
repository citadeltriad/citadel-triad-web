/* ==========================================================================
   CITADEL IT SOLUTIONS — IT INFRASTRUCTURE PAGE
   js/infra.js

   One small job: pause the hero tiles' float while the hero is off screen or
   the tab is hidden, so the page does no animation work nobody can see.
   Loaded on it/it-infrastructure.html only; exits quietly everywhere else.
   ========================================================================== */
(function () {
  'use strict';

  function init() {
    var hero = document.querySelector('[data-if-hero]');
    if (!hero) return;
    var onScreen = true;

    function sync() {
      hero.classList.toggle('is-paused', !onScreen || document.hidden);
    }

    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) {
        onScreen = entries[entries.length - 1].isIntersecting;
        sync();
      }, { rootMargin: '80px 0px' }).observe(hero);
    }
    document.addEventListener('visibilitychange', sync);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();

/* ==========================================================================
   CITADEL TRIAD — MOTION CONTROLLER
   js/motion.js

   Depends (all optional, with graceful fallbacks):
     GSAP 3.12.5 + ScrollTrigger, Lenis 1.1.x

   Public API (window.Motion):
     Motion.init(pageId)            boot (called last by app.js)
     Motion.unsplitAll()            restore plain text before i18n rewrites it
     Motion.refreshSplit(el, opts)  re-split one element ({animate:true})
     Motion.scrollTo(target, opts)  Lenis-aware scroll (element | selector | px)
     Motion.lock() / Motion.unlock() pause / resume smooth scroll (mobile menu)

   Rules:
     - Only transform/opacity are animated.
     - Text is split by WORDS only (Sinhala combining marks stay intact).
     - Content is hidden only after init() adds html.motion-ready, so a
       script failure can never leave the page blank.
     - Mobile gets native momentum scroll (no touch hijacking).
     - Responsive matchMedia reverts inline styles on resize across 1024px.
   ========================================================================== */
(function () {
  'use strict';

  var gsapRef = null;
  var ST = null;
  var lenis = null;
  var booted = false;
  var reduced = false;
  var revealIO = null;
  var splitTriggers = new WeakMap();

  function qsa(selector, root) {
    return Array.prototype.slice.call((root || document).querySelectorAll(selector));
  }

  function prefersReduced() {
    return window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  }

  function isCoarsePointer() {
    return window.matchMedia && window.matchMedia('(pointer: coarse)').matches;
  }

  /* ------------------------------------------------------------------ */
  /* Split text (words only — safe for Sinhala ligatures)                */
  /* ------------------------------------------------------------------ */
  function splitEl(el) {
    if (!el || el.dataset.splitDone === '1') return;
    var text = (el.textContent || '').replace(/\s+/g, ' ').trim();
    if (!text) return;

    el.dataset.splitText = text;

    var label = document.createElement('span');
    label.className = 'sr-only';
    label.textContent = text;

    var frag = document.createDocumentFragment();
    frag.appendChild(label);

    var words = text.split(' ');
    words.forEach(function (word, index) {
      var wrap = document.createElement('span');
      wrap.className = 'split-word-wrapper';
      wrap.setAttribute('aria-hidden', 'true');
      var inner = document.createElement('span');
      inner.className = 'split-word';
      inner.textContent = word;
      wrap.appendChild(inner);
      frag.appendChild(wrap);
      if (index < words.length - 1) frag.appendChild(document.createTextNode(' '));
    });

    el.textContent = '';
    el.appendChild(frag);
    el.dataset.splitDone = '1';
  }

  function unsplitEl(el) {
    if (!el || el.dataset.splitDone !== '1') return;
    var trigger = splitTriggers.get(el);
    if (trigger && trigger.kill) trigger.kill();
    splitTriggers.delete(el);
    el.textContent = el.dataset.splitText || el.textContent;
    delete el.dataset.splitDone;
    delete el.dataset.splitText;
  }

  function wordsOf(el) {
    return qsa('.split-word', el);
  }

  /* Split every [data-split]. Already-revealed headings stay revealed after a
     language switch so nothing flashes. */
  function splitAll() {
    qsa('[data-split]').forEach(function (el) {
      var wasRevealed = el.dataset.revealed === '1';
      splitEl(el);
      var words = wordsOf(el);
      if (!words.length || !gsapRef || reduced) return;

      if (el.hasAttribute('data-split-scroll') && !wasRevealed) {
        gsapRef.set(words, { yPercent: 115 });
        if (ST) {
          var trigger = ST.create({
            trigger: el,
            start: 'top 88%',
            once: true,
            onEnter: function () { animateWords(el, 0); }
          });
          splitTriggers.set(el, trigger);
        } else {
          animateWords(el, 0);
        }
      } else {
        gsapRef.set(words, { yPercent: 0 });
      }
    });
  }

  function animateWords(el, delay) {
    el.dataset.revealed = '1';
    var words = wordsOf(el);
    if (!words.length || !gsapRef) return;
    gsapRef.to(words, {
      yPercent: 0,
      duration: 1.1,
      ease: 'expo.out',
      stagger: 0.055,
      delay: delay || 0
    });
  }

  /* ------------------------------------------------------------------ */
  /* Lenis smooth scroll: Desktop only (No mobile touch hijacking)       */
  /* ------------------------------------------------------------------ */
  function initLenis() {
    // Native 60fps on touch devices (phones/tablets) & reduced motion compliance
    if (reduced || typeof window.Lenis === 'undefined' || isCoarsePointer()) return;

    lenis = new window.Lenis({
      duration: 1.15,
      easing: function (t) { return Math.min(1, 1.001 - Math.pow(2, -10 * t)); },
      smoothWheel: true,
      wheelMultiplier: 1,
      touchMultiplier: 1.4
    });

    if (gsapRef) {
      if (ST) lenis.on('scroll', ST.update);
      gsapRef.ticker.add(function (time) { lenis.raf(time * 1000); });
      gsapRef.ticker.lagSmoothing(0);
    } else {
      var raf = function (time) { lenis.raf(time); requestAnimationFrame(raf); };
      requestAnimationFrame(raf);
    }
  }

  function scrollTo(target, opts) {
    opts = opts || {};
    var offset = typeof opts.offset === 'number' ? opts.offset : -96;
    var el = target;
    if (typeof target === 'string') el = document.querySelector(target);

    var y;
    if (typeof el === 'number') {
      y = el;
    } else if (el && el.getBoundingClientRect) {
      y = el.getBoundingClientRect().top + window.pageYOffset + offset;
    } else {
      return;
    }

    if (lenis) {
      lenis.scrollTo(Math.max(0, y), { duration: opts.duration || 1.4 });
    } else {
      window.scrollTo({ top: Math.max(0, y), behavior: reduced ? 'auto' : 'smooth' });
    }
  }

  function lock() { if (lenis) lenis.stop(); }
  function unlock() { if (lenis) lenis.start(); }

  /* ------------------------------------------------------------------ */
  /* Reveals ([data-reveal]) — CSS animates, IO flips, 1000ms failsafe   */
  /* ------------------------------------------------------------------ */
  function initReveals() {
    var els = qsa('[data-reveal]');

    // Apply explicit data-reveal-delay if specified
    els.forEach(function (el) {
      var delayAttr = el.getAttribute('data-reveal-delay');
      if (delayAttr) {
        el.style.transitionDelay = delayAttr + 'ms';
      }
    });

    if (!('IntersectionObserver' in window) || reduced) {
      els.forEach(function (el) { el.classList.add('is-revealed'); });
      return;
    }

    revealIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-revealed');
          revealIO.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });

    els.forEach(function (el) { revealIO.observe(el); });

    // 1000ms failsafe sweep: reveal any element already in viewport on load
    setTimeout(function () {
      var vh = window.innerHeight || document.documentElement.clientHeight;
      els.forEach(function (el) {
        if (!el.classList.contains('is-revealed')) {
          var rect = el.getBoundingClientRect();
          if (rect.top < vh && rect.bottom > 0) {
            el.classList.add('is-revealed');
          }
        }
      });
    }, 1000);
  }

  /* ------------------------------------------------------------------ */
  /* Hero: Orchestrated entrance                                         */
  /* ------------------------------------------------------------------ */
  function initHero() {
    var hero = document.getElementById('hero');
    if (!hero || !gsapRef || reduced) return;

    var words = qsa('.hero-headline .split-word', hero);
    var orb = hero.querySelector('.orb-btn');
    var cta = hero.querySelector('.hero-cta');
    var media = hero.querySelector('.hero-media');
    var meta = qsa('.hero-media-meta .glass-pill', hero);

    gsapRef.set(words, { yPercent: 115 });
    words.forEach(function (w) {
      var host = w.closest('[data-split]');
      if (host) host.dataset.revealed = '1';
    });

    var tl = gsapRef.timeline({ defaults: { ease: 'expo.out' } });
    tl.to(words, { yPercent: 0, duration: 1.25, stagger: 0.07 }, 0.15);
    if (orb) tl.from(orb, { scale: 0, rotate: -120, duration: 1.2, ease: 'back.out(1.7)' }, 0.55);
    if (cta) tl.from(cta, { autoAlpha: 0, y: 18, duration: 1 }, 0.85);
    if (media) tl.from(media, { y: 90, autoAlpha: 0, duration: 1.5 }, 0.45);
    if (meta.length) tl.from(meta, { autoAlpha: 0, y: 14, duration: 0.9, stagger: 0.07 }, 1.1);

    /* Orb sparkle turns with scroll */
    var spark = hero.querySelector('.orb-spark');
    if (spark && ST) {
      gsapRef.to(spark, {
        rotation: 360,
        ease: 'none',
        scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom top', scrub: true }
      });
    }

    /* Image card parallax */
    if (media && ST) {
      var parallax = media.querySelector('.hero-media-parallax');
      if (parallax) {
        gsapRef.fromTo(parallax,
          { yPercent: -6, scale: 1.14 },
          {
            yPercent: 6,
            scale: 1,
            ease: 'none',
            scrollTrigger: { trigger: media, start: 'top bottom', end: 'bottom top', scrub: true }
          });
      }
    }
  }

  /* ------------------------------------------------------------------ */
  /* Responsive Desktop Motion (>= 1024px): Stack & Parallax            */
  /* gsap.matchMedia cleanly reverts transforms on mobile/resize        */
  /* ------------------------------------------------------------------ */
  function initResponsiveMotion() {
    if (!gsapRef || !ST || reduced) return;

    if (typeof gsapRef.matchMedia === 'function') {
      var mm = gsapRef.matchMedia();

      mm.add('(min-width: 1024px)', function () {
        // 1. Stacking pillar cards: earlier cards recede as next arrives
        var cards = qsa('[data-pillar-card]');
        cards.forEach(function (card, index) {
          var next = cards[index + 1];
          if (!next) return;
          var layout = card.querySelector('.sticky-card-layout');
          if (!layout) return;
          gsapRef.to(layout, {
            scale: 0.94,
            opacity: 0.45,
            ease: 'none',
            scrollTrigger: {
              trigger: next,
              start: 'top bottom',
              end: 'top ' + (110 + (index + 1) * 14),
              scrub: true
            }
          });
        });

        // 2. Generic parallax: <div data-parallax="0.15">
        qsa('[data-parallax]').forEach(function (el) {
          var amount = parseFloat(el.getAttribute('data-parallax')) || 0.12;
          gsapRef.fromTo(el, { yPercent: -amount * 100 }, {
            yPercent: amount * 100,
            ease: 'none',
            scrollTrigger: { trigger: el, start: 'top bottom', end: 'bottom top', scrub: true }
          });
        });
      });
    }
  }

  /* ------------------------------------------------------------------ */
  /* Floating pillar tab pill (Desktop only)                            */
  /* ------------------------------------------------------------------ */
  function initPillarTabs() {
    var tabs = qsa('[data-pillar-tab]');
    var cards = qsa('[data-pillar-card]');
    if (!tabs.length || tabs.length !== cards.length) return;

    function setActive(index) {
      tabs.forEach(function (tab, i) {
        var on = i === index;
        tab.classList.toggle('is-active', on);
        if (on) tab.setAttribute('aria-current', 'true');
        else tab.removeAttribute('aria-current');
      });
    }

    var ticking = false;
    function update() {
      ticking = false;
      if (window.innerWidth < 1024) return;
      var line = window.innerHeight * 0.45;
      var active = 0;
      cards.forEach(function (card, i) {
        if (card.getBoundingClientRect().top <= line) active = i;
      });
      setActive(active);
    }

    window.addEventListener('scroll', function () {
      if (!ticking) { ticking = true; requestAnimationFrame(update); }
    }, { passive: true });
    window.addEventListener('resize', update);
    update();

    function targetFor(index) {
      var stack = cards[0].parentElement;
      var styles = window.getComputedStyle(stack);
      var gap = parseFloat(styles.rowGap || styles.gap) || 0;
      var y = stack.getBoundingClientRect().top + window.pageYOffset;
      for (var i = 0; i < index; i += 1) y += cards[i].offsetHeight + gap;
      var header = parseFloat(window.getComputedStyle(document.documentElement).getPropertyValue('--header-min-height')) || 80;
      return y - (header + index * 14);
    }

    tabs.forEach(function (tab, i) {
      tab.addEventListener('click', function () { scrollTo(targetFor(i), { duration: 1.5 }); });
    });
  }

  /* ------------------------------------------------------------------ */
  /* Lag-Free Animated 3D Vanta Fog Background (Home page only)         */
  /* ------------------------------------------------------------------ */
  var vantaEffect = null;

  function initVantaFog(pageId) {
    var vantaContainer = document.getElementById('vantaBg');
    if (!vantaContainer) return;

    var applyFallbackGradient = function () {
      vantaContainer.style.background =
        'radial-gradient(ellipse at 75% 25%, rgba(232, 189, 139, 0.22) 0%, transparent 60%), ' +
        'radial-gradient(ellipse at 25% 75%, rgba(255, 0, 106, 0.15) 0%, transparent 65%)';
      vantaContainer.classList.add('is-ready');
    };

    // ONLY initialize when pageId === 'home'
    if (pageId !== 'home') return;

    // Reduced motion compliance: skip WebGL animation cleanly
    if (reduced || prefersReduced()) {
      applyFallbackGradient();
      return;
    }

    // Check WebGL availability
    var hasWebGL = (function () {
      try {
        var canvas = document.createElement('canvas');
        return !!(window.WebGLRenderingContext && (canvas.getContext('webgl') || canvas.getContext('experimental-webgl')));
      } catch (e) {
        return false;
      }
    })();

    if (!hasWebGL) {
      applyFallbackGradient();
      return;
    }

    if (typeof window.VANTA === 'undefined' || typeof window.VANTA.FOG !== 'function') {
      applyFallbackGradient();
      return;
    }

    var LIGHT_THEME_COLORS = {
      highlightColor: 0xfff3e4,
      midtoneColor: 0xe8bd8b,
      lowlightColor: 0xff006a,
      baseColor: 0xfafafa
    };

    var DARK_THEME_COLORS = {
      highlightColor: 0x1b1636,
      midtoneColor: 0xe8bd8b,
      lowlightColor: 0xff006a,
      baseColor: 0x05070a
    };

    var getThemeColors = function () {
      var isDark = document.documentElement.dataset.theme === 'dark';
      return isDark ? DARK_THEME_COLORS : LIGHT_THEME_COLORS;
    };

    var isCoarse = isCoarsePointer();
    var themeColors = getThemeColors();

    try {
      vantaEffect = window.VANTA.FOG({
        el: '#vantaBg',
        mouseControls: !isCoarse,
        touchControls: isCoarse,
        gyroControls: false,
        minHeight: 200.0,
        minWidth: 200.0,
        scale: 1.0,
        scaleMobile: 1.0,
        blurFactor: 0.65,
        speed: isCoarse ? 0.75 : 1.0,
        zoom: 0.9,
        highlightColor: themeColors.highlightColor,
        midtoneColor: themeColors.midtoneColor,
        lowlightColor: themeColors.lowlightColor,
        baseColor: themeColors.baseColor
      });

      // Cap WebGL Pixel Ratio Immediately:
      // Desktop DPR <= 1.25, Mobile DPR <= 1.0 to save up to 75% GPU fragment load
      if (vantaEffect && vantaEffect.renderer) {
        var maxDpr = isCoarse ? 1.0 : 1.25;
        vantaEffect.renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, maxDpr));
        if (typeof vantaEffect.resize === 'function') {
          vantaEffect.resize();
        }
      }

      // Smooth fade-in
      vantaContainer.classList.add('is-ready');

      // Instant Zero-Lag Theme Switching (themechange event)
      var handleThemeChange = function (event) {
        if (!vantaEffect || typeof vantaEffect.setOptions !== 'function') return;
        var theme = (event && event.detail && event.detail.theme) || document.documentElement.dataset.theme || 'light';
        var nextColors = theme === 'dark' ? DARK_THEME_COLORS : LIGHT_THEME_COLORS;
        vantaEffect.setOptions(nextColors);
      };
      window.addEventListener('themechange', handleThemeChange);

      // Tab Visibility Pause (Zero Background CPU/GPU Burn)
      var isHiddenPaused = false;
      var handleVisibilityChange = function () {
        if (!vantaEffect) return;
        if (document.hidden) {
          isHiddenPaused = true;
          if (vantaEffect.options) vantaEffect.options.speed = 0;
          if (vantaEffect.req) {
            cancelAnimationFrame(vantaEffect.req);
            vantaEffect.req = null;
          }
        } else if (isHiddenPaused) {
          isHiddenPaused = false;
          if (vantaEffect.options) {
            vantaEffect.options.speed = isCoarse ? 0.75 : 1.0;
          }
          if (typeof vantaEffect.onUpdate === 'function' && !vantaEffect.req) {
            vantaEffect.req = requestAnimationFrame(vantaEffect.onUpdate);
          }
        }
      };
      document.addEventListener('visibilitychange', handleVisibilityChange);

      // Clean cleanup on unload
      var cleanupVanta = function () {
        document.removeEventListener('visibilitychange', handleVisibilityChange);
        window.removeEventListener('themechange', handleThemeChange);
        if (vantaEffect && typeof vantaEffect.destroy === 'function') {
          try {
            vantaEffect.destroy();
            vantaEffect = null;
          } catch (e) {
            // Silently handled
          }
        }
      };
      window.addEventListener('pagehide', cleanupVanta, { once: true });
      window.addEventListener('beforeunload', cleanupVanta, { once: true });
    } catch (err) {
      console.warn('Vanta Fog initialization skipped or failed:', err);
      applyFallbackGradient();
    }
  }

  /* ------------------------------------------------------------------ */
  /* Public API                                                          */
  /* ------------------------------------------------------------------ */
  function unsplitAll() {
    qsa('[data-split]').forEach(unsplitEl);
  }

  function refreshSplit(el, opts) {
    if (!el) return;
    opts = opts || {};
    el.dataset.splitDone = '';
    splitEl(el);
    var words = wordsOf(el);
    if (!words.length || !gsapRef || reduced) return;
    el.dataset.revealed = '1';
    if (opts.animate) {
      gsapRef.fromTo(words, { yPercent: 115 }, { yPercent: 0, duration: 0.9, ease: 'expo.out', stagger: 0.05 });
    } else {
      gsapRef.set(words, { yPercent: 0 });
    }
  }

  function onLangChange() {
    if (!booted) return;
    splitAll();
    if (ST) ST.refresh();
  }

  function init(pageId) {
    if (booted) return;
    booted = true;
    reduced = prefersReduced();

    var metaPage = document.querySelector('meta[name="page-id"]');
    var activePage = pageId || (metaPage ? metaPage.getAttribute('content') : 'home') || 'home';

    gsapRef = window.gsap || null;
    if (gsapRef && window.ScrollTrigger) {
      gsapRef.registerPlugin(window.ScrollTrigger);
      ST = window.ScrollTrigger;
    }

    /* Reduced motion: leave everything visible and static. */
    if (!reduced) document.documentElement.classList.add('motion-ready');

    initLenis();
    splitAll();
    initReveals();
    initHero();
    initResponsiveMotion();
    initPillarTabs();
    initVantaFog(activePage);

    window.addEventListener('langchange', onLangChange);

    if (ST) {
      var refresh = function () { ST.refresh(); };
      window.addEventListener('load', refresh);
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(refresh);
    }
  }

  window.Motion = {
    init: init,
    unsplitAll: unsplitAll,
    refreshSplit: refreshSplit,
    scrollTo: scrollTo,
    lock: lock,
    unlock: unlock
  };
})();

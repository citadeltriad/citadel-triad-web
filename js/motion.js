/**
 * ==========================================================================
 * CITADEL TRIAD — MOTION CONTROLLER
 * js/motion.js
 *
 * Powered by Lenis 1.1.18, GSAP 3.12.5, ScrollTrigger 3.12.5, and Native IO.
 * Strictly respects prefers-reduced-motion, animates ONLY transform & opacity,
 * supports Sinhala Unicode typography (words-only split), provides progressive
 * enhancement failsafes, and coordinates with app.js via "langchange".
 * ==========================================================================
 */

const Motion = (function () {
  'use strict';

  let lenis = null;
  let splitTriggers = [];
  let isInitialized = false;

  /**
   * Check if user prefers reduced motion
   */
  function prefersReducedMotion() {
    return window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  }

  /**
   * 1. Initialize Lenis Smooth Scroll
   */
  function initLenis() {
    if (prefersReducedMotion()) {
      document.documentElement.style.scrollBehavior = 'auto';
      return;
    }

    if (typeof window.Lenis === 'undefined') {
      return;
    }

    document.documentElement.style.scrollBehavior = 'auto';

    try {
      lenis = new window.Lenis({
        duration: 1.15,
        easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
        orientation: 'vertical',
        gestureOrientation: 'vertical',
        smoothWheel: true,
        wheelMultiplier: 1.0,
        touchMultiplier: 1.5
      });

      if (window.gsap && window.ScrollTrigger) {
        window.gsap.registerPlugin(window.ScrollTrigger);
        lenis.on('scroll', window.ScrollTrigger.update);

        window.gsap.ticker.add((time) => {
          lenis.raf(time * 1000);
        });

        window.gsap.ticker.lagSmoothing(0);
      } else {
        function raf(time) {
          lenis.raf(time);
          requestAnimationFrame(raf);
        }
        requestAnimationFrame(raf);
      }
    } catch (err) {
      console.warn('[Motion] Lenis fallback to native scroll.', err);
    }
  }

  /**
   * 2. Split Text Headlines ([data-split])
   * Splits exclusively by WORDS (never by characters).
   * Ensures Sinhala combining marks, diacritics, and ligatures remain pristine.
   */
  function splitAndAnimateHeading(el) {
    if (!el) return;

    const rawText = el.textContent.trim();
    if (!rawText) return;

    el.setAttribute('aria-label', rawText);
    el.innerHTML = '';
    el.classList.add('is-split-ready');

    const words = rawText.split(/\s+/);
    words.forEach((word, idx) => {
      const wrapper = document.createElement('span');
      wrapper.className = 'split-word-wrapper';
      wrapper.setAttribute('aria-hidden', 'true');

      const wordSpan = document.createElement('span');
      wordSpan.className = 'split-word';
      wordSpan.textContent = word;

      wrapper.appendChild(wordSpan);
      el.appendChild(wrapper);

      if (idx < words.length - 1) {
        el.appendChild(document.createTextNode(' '));
      }
    });

    if (prefersReducedMotion()) {
      el.querySelectorAll('.split-word').forEach((w) => {
        w.style.transform = 'none';
        w.style.opacity = '1';
      });
      return;
    }

    if (window.gsap && window.ScrollTrigger) {
      const wordsSpans = el.querySelectorAll('.split-word');
      const tween = window.gsap.fromTo(
        wordsSpans,
        { y: '110%', opacity: 0 },
        {
          y: '0%',
          opacity: 1,
          duration: 0.8,
          ease: 'power3.out',
          stagger: 0.04,
          scrollTrigger: {
            trigger: el,
            start: 'top 90%',
            once: true
          }
        }
      );

      if (tween && tween.scrollTrigger) {
        splitTriggers.push(tween.scrollTrigger);
      }
    } else {
      const observer = new IntersectionObserver(
        (entries, obs) => {
          entries.forEach((entry) => {
            if (entry.isIntersecting) {
              const spans = entry.target.querySelectorAll('.split-word');
              spans.forEach((s, i) => {
                setTimeout(() => {
                  s.style.transform = 'translateY(0)';
                  s.style.opacity = '1';
                }, i * 40);
              });
              obs.unobserve(entry.target);
            }
          });
        },
        { threshold: 0.15 }
      );
      observer.observe(el);
    }
  }

  function initSplitHeadings() {
    const splitElements = document.querySelectorAll('[data-split]');
    splitElements.forEach((el) => {
      if (el.querySelector('svg, button, a, img, input, select, textarea')) return;
      splitAndAnimateHeading(el);
    });
  }

  /**
   * 3. Element Reveals ([data-reveal])
   * Progressive Enhancement:
   * Sets js-motion-ready class, observes with IntersectionObserver,
   * and enforces 1200ms failsafe so no section can ever remain hidden.
   */
  function initReveals() {
    const revealElements = document.querySelectorAll('[data-reveal]');
    if (!revealElements.length) return;

    if (prefersReducedMotion()) {
      revealElements.forEach((el) => el.classList.add('is-revealed'));
      return;
    }

    const observer = new IntersectionObserver(
      (entries, obs) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-revealed');
            obs.unobserve(entry.target);
          }
        });
      },
      {
        threshold: 0.08,
        rootMargin: '0px 0px -30px 0px'
      }
    );

    revealElements.forEach((el) => observer.observe(el));

    // 1200ms Failsafe: Ensure zero invisible sections even if IO or ScrollTrigger fails
    setTimeout(() => {
      revealElements.forEach((el) => {
        if (!el.classList.contains('is-revealed')) {
          el.classList.add('is-revealed');
        }
      });
    }, 1200);
  }

  /**
   * 4. Count-Up Stats ([data-count])
   */
  function animateCounter(el) {
    if (!el) return;
    const target = parseFloat(el.dataset.count || el.textContent);
    if (isNaN(target)) return;

    const decimals = parseInt(el.dataset.countDecimals || '0', 10);
    const suffix = el.dataset.countSuffix || '';
    const prefix = el.dataset.countPrefix || '';

    if (prefersReducedMotion()) {
      el.textContent = `${prefix}${target.toFixed(decimals)}${suffix}`;
      return;
    }

    const duration = 1800;
    const startTime = performance.now();

    function update(now) {
      const elapsed = now - startTime;
      const progress = Math.min(elapsed / duration, 1);
      const easedProgress = progress === 1 ? 1 : 1 - Math.pow(2, -10 * progress);
      const current = target * easedProgress;

      el.textContent = `${prefix}${current.toFixed(decimals)}${suffix}`;

      if (progress < 1) {
        requestAnimationFrame(update);
      } else {
        el.textContent = `${prefix}${target.toFixed(decimals)}${suffix}`;
      }
    }

    requestAnimationFrame(update);
  }

  function initCountUps() {
    const countElements = document.querySelectorAll('[data-count]');
    if (!countElements.length) return;

    const countObserver = new IntersectionObserver(
      (entries, obs) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            animateCounter(entry.target);
            obs.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.2 }
    );

    countElements.forEach((el) => countObserver.observe(el));
  }

  /**
   * 5. Hero Parallax & Subtle Zoom
   */
  function initHeroParallax() {
    if (prefersReducedMotion()) return;

    const heroImage = document.querySelector('.hero-parallax-img, .hero-background-image');
    const heroSection = document.getElementById('hero') || document.querySelector('.hero-canvas-body');

    if (heroImage && heroSection && window.gsap && window.ScrollTrigger) {
      window.gsap.to(heroImage, {
        yPercent: 12,
        ease: 'none',
        scrollTrigger: {
          trigger: heroSection,
          start: 'top top',
          end: 'bottom top',
          scrub: true
        }
      });
    }
  }

  /**
   * 6. Bind Global Lifecycle Listeners
   */
  function bindGlobalListeners() {
    window.addEventListener('langchange', () => {
      splitTriggers.forEach((trigger) => {
        try {
          if (trigger && typeof trigger.kill === 'function') trigger.kill();
        } catch (e) {
          // ignore
        }
      });
      splitTriggers = [];

      const splitElements = document.querySelectorAll('[data-split]');
      splitElements.forEach((el) => {
        if (el.querySelector('svg, button, a, img, input, select, textarea')) return;
        splitAndAnimateHeading(el);
      });

      if (window.ScrollTrigger) {
        window.ScrollTrigger.refresh();
      }
    });

    if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(() => {
        if (window.ScrollTrigger) {
          window.ScrollTrigger.refresh();
        }
      });
    }
  }

  /**
   * Public Init Method
   * Called by app.js: Motion.init(pageId)
   */
  function init(pageId) {
    if (isInitialized) {
      if (window.ScrollTrigger) {
        window.ScrollTrigger.refresh();
      }
      return;
    }
    isInitialized = true;

    // Progressive enhancement marker
    if (prefersReducedMotion()) {
      document.documentElement.classList.add('reduced-motion');
    } else {
      document.documentElement.classList.add('js-motion-ready');
    }

    initLenis();
    initSplitHeadings();
    initReveals();
    initCountUps();
    initHeroParallax();
    bindGlobalListeners();
  }

  return {
    init,
    refresh: () => {
      if (window.ScrollTrigger) window.ScrollTrigger.refresh();
    },
    getLenis: () => lenis
  };
})();

// Attach to window
window.Motion = Motion;

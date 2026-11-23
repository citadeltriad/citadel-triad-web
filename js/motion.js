/**
 * ==========================================================================
 * CITADEL TRIAD — MOTION CONTROLLER
 * js/motion.js
 * 
 * Powered by Lenis 1.1.18, GSAP 3.12.5, ScrollTrigger 3.12.5, and Native IO.
 * Strictly respects prefers-reduced-motion, animates ONLY transform & opacity,
 * supports Sinhala Unicode typography (words-only split), and coordinates with
 * app.js via the "langchange" CustomEvent.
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
   * Syncs with GSAP ScrollTrigger via gsap.ticker.
   * Disabled under prefers-reduced-motion: reduce.
   */
  function initLenis() {
    if (prefersReducedMotion()) {
      document.documentElement.style.scrollBehavior = 'auto';
      return;
    }

    if (typeof window.Lenis === 'undefined') {
      return;
    }

    // Override native smooth scroll behavior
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

      // Synchronize Lenis with ScrollTrigger if GSAP is available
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
      console.warn('[Motion] Lenis failed to initialize; falling back to native scrolling.', err);
    }
  }

  /**
   * 2. Split Text Headlines ([data-split])
   * Splits exclusively by WORDS (never by characters).
   * Ensures Sinhala combining marks, diacritics, and ligatures never break.
   */
  function splitAndAnimateHeading(el) {
    if (!el) return;

    const rawText = el.textContent.trim();
    if (!rawText) return;

    // Accessibility: preserve full text in aria-label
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
            start: 'top 88%',
            once: true
          }
        }
      );

      if (tween && tween.scrollTrigger) {
        splitTriggers.push(tween.scrollTrigger);
      }
    } else {
      // IntersectionObserver fallback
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
      // Do not split if the element contains non-text children like buttons or SVGs
      if (el.querySelector('svg, button, a, img, input')) return;
      splitAndAnimateHeading(el);
    });
  }

  /**
   * 3. Element Reveals ([data-reveal])
   * IntersectionObserver reveals with transform & opacity only.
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
        threshold: 0.12,
        rootMargin: '0px 0px -40px 0px'
      }
    );

    revealElements.forEach((el) => observer.observe(el));
  }

  /**
   * 4. Count-Up Stats ([data-count])
   * Respects prefers-reduced-motion and tabular digits.
   */
  function animateCounter(el) {
    const target = parseFloat(el.dataset.count || el.textContent);
    if (isNaN(target)) return;

    const decimals = parseInt(el.dataset.countDecimals || '0', 10);
    const suffix = el.dataset.countSuffix || '';
    const prefix = el.dataset.countPrefix || '';

    if (prefersReducedMotion()) {
      el.textContent = `${prefix}${target.toFixed(decimals)}${suffix}`;
      return;
    }

    const duration = 2000;
    const startTime = performance.now();

    function update(now) {
      const elapsed = now - startTime;
      const progress = Math.min(elapsed / duration, 1);
      // Ease-out exponential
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
      { threshold: 0.25 }
    );

    countElements.forEach((el) => countObserver.observe(el));
  }

  /**
   * 5. Hero Parallax & Subtle Zoom
   * Smooth vertical parallax scrub using GSAP ScrollTrigger.
   */
  function initHeroParallax() {
    if (prefersReducedMotion()) return;

    const heroImage = document.querySelector('.hero-parallax-img, .hero-background-image');
    const heroSection = document.getElementById('hero') || document.querySelector('.hero-canvas-body');

    if (heroImage && heroSection && window.gsap && window.ScrollTrigger) {
      window.gsap.to(heroImage, {
        yPercent: 15,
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
   * - "langchange" CustomEvent: reverts previous ScrollTriggers, re-splits text, refreshes layout.
   * - document.fonts.ready: refreshes ScrollTrigger once fonts (including Sinhala) finish loading.
   */
  function bindGlobalListeners() {
    window.addEventListener('langchange', () => {
      // 1. Kill and revert prior split triggers
      splitTriggers.forEach((trigger) => {
        try {
          if (trigger && typeof trigger.kill === 'function') trigger.kill();
        } catch (e) {
          // ignore
        }
      });
      splitTriggers = [];

      // 2. Re-split all heading pure-text nodes
      const splitElements = document.querySelectorAll('[data-split]');
      splitElements.forEach((el) => {
        if (el.querySelector('svg, button, a, img, input')) return;
        splitAndAnimateHeading(el);
      });

      // 3. Refresh ScrollTrigger to recalculate layout and offsets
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

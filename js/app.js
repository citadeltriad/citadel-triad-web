/* ------------------------------------------------------------------
 * CONTACT DETAILS — single source of truth.
 * TODO(owner): replace the placeholder phone and WhatsApp numbers below
 * with the real Citadel Triad numbers. Every page reads from here.
 * ------------------------------------------------------------------ */
window.CITADEL_CONTACT = window.CITADEL_CONTACT || {
  email: 'hello@citadeltriad.com',
  whatsapp: '94770000000',            // international format, digits only
  phone: '+94112345678',              // used for tel: links
  phoneDisplay: '+94 11 234 5678'     // shown on the page
};

function citadelWhatsAppUrl(text) {
  const base = `https://wa.me/${window.CITADEL_CONTACT.whatsapp}`;
  return text ? `${base}?text=${encodeURIComponent(text)}` : base;
}

function applyContactConfig(root = document) {
  const c = window.CITADEL_CONTACT;
  root.querySelectorAll('[data-contact-href]').forEach(el => {
    const kind = el.dataset.contactHref;
    if (kind === 'whatsapp') {
      const q = (el.getAttribute('href') || '').split('?')[1];
      el.href = `https://wa.me/${c.whatsapp}${q ? `?${q}` : ''}`;
    } else if (kind === 'phone') {
      el.href = `tel:${c.phone}`;
    } else if (kind === 'email') {
      el.href = `mailto:${c.email}`;
    }
  });
  root.querySelectorAll('[data-contact-text]').forEach(el => {
    const value = c[el.dataset.contactText];
    if (value) el.textContent = value;
  });
}

const THEME_STORAGE_KEY = 'citadel-theme';
const LANGUAGE_STORAGE_KEY = 'citadel-lang';
const pageId = document.querySelector('meta[name="page-id"]')?.content || 'home';

function debounce(fn, ms) {
  let timer;
  return function (...args) {
    clearTimeout(timer);
    timer = setTimeout(() => fn.apply(this, args), ms);
  };
}

function initPerfHUD() {
  if (!document.documentElement.classList.contains('perf-hud')) return;
  if (document.getElementById('ctPerfHud')) return;
  const hud = document.createElement('div');
  hud.id = 'ctPerfHud';
  hud.className = 'perf-hud-box';
  hud.setAttribute('aria-hidden', 'true');
  document.body.appendChild(hud);

  let frames = 0;
  let last = performance.now();
  let fps = 60;
  let longTasks = 0;

  if ('PerformanceObserver' in window) {
    try {
      const po = new PerformanceObserver((list) => {
        longTasks += list.getEntries().length;
      });
      po.observe({ type: 'longtask', buffered: true });
    } catch (e) {}
  }

  function tick(now) {
    frames += 1;
    if (now - last >= 500) {
      fps = Math.round((frames * 1000) / (now - last));
      frames = 0;
      last = now;
      const mode = document.documentElement.classList.contains('perf-lite') ? 'LITE' : (document.documentElement.classList.contains('vanta-active') ? 'VANTA' : 'STD');
      hud.textContent = `${fps} FPS | LT:${longTasks} | ${mode}`;
    }
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
}

const EXACT_SITE_TRANSLATIONS = window.EXACT_SITE_TRANSLATIONS || { en: {}, si: {} };

const LANGUAGE_OPTIONS = ['en', 'si'];
const ENGLISH_TO_SINHALA = new Map();
let currentIndustryQuery = '';
let currentConsultationData = null;
let isBriefCopied = false;
let copyResetTimeout;

const pillarOrder = ['all', 'support', 'workforce', 'software'];
let currentPillarIndex = 0;
let currentPillarKey = 'all';
let currentLanguage = 'en';

function collectTranslationPairs(english, sinhala) {
  if (typeof english === 'string' && typeof sinhala === 'string') {
    if (english !== sinhala) ENGLISH_TO_SINHALA.set(english, sinhala);
    return;
  }

  if (Array.isArray(english) && Array.isArray(sinhala)) {
    english.forEach((value, index) => collectTranslationPairs(value, sinhala[index]));
    return;
  }

  if (english && sinhala && typeof english === 'object' && typeof sinhala === 'object') {
    Object.keys(english).forEach(key => collectTranslationPairs(english[key], sinhala[key]));
  }
}

collectTranslationPairs(EXACT_SITE_TRANSLATIONS.en, EXACT_SITE_TRANSLATIONS.si);

function getResolvedPageKey() {
  const pageId = document.querySelector('meta[name="page-id"]')?.content || 'home';
  if (pageId && pageId !== 'home') return pageId;
  const path = (window.location.pathname || '').toLowerCase();
  if (path.includes('pos.html')) return 'pos';
  if (path.includes('it-solutions.html')) return 'it-solutions';
  if (path.includes('software.html')) return 'software';
  if (path.includes('bpo.html')) return 'bpo';
  if (path.includes('services.html')) return 'services';
  if (path.includes('industries.html')) return 'industries';
  if (path.includes('methodology.html')) return 'methodology';
  if (path.includes('about.html')) return 'about';
  if (path.includes('contact.html')) return 'contact';
  return pageId || 'home';
}

// Smooth scrolling helper (Lenis-aware through Motion, native fallback)
function scrollToSection(sectionId) {
  const el = document.getElementById(sectionId);
  if (!el) return;
  if (window.Motion && typeof window.Motion.scrollTo === 'function') {
    window.Motion.scrollTo(el, { offset: -96 });
  } else {
    el.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
}

const easeOutExpo = progress => (progress === 1 ? 1 : 1 - Math.pow(2, -10 * progress));

function formatMetricCount(value, format) {
  if (format === 'decimal') return value.toFixed(1);
  if (format === 'metric-index') {
    const metricNumber = Math.round(value);
    const metrics = EXACT_SITE_TRANSLATIONS[currentLanguage].metrics;
    const badge = metrics[`m${metricNumber}Badge`];
    const prefix = (metrics.m1Badge || 'METRIC 01').replace(/\s+01$/, '');
    return badge || `${prefix} ${String(metricNumber).padStart(2, '0')}`;
  }
  return String(Math.floor(value));
}

function setMetricsToFinalState(cards) {
  cards.forEach(card => {
    card.querySelectorAll('[data-count-value]').forEach(counter => {
      const target = Number(counter.dataset.countValue);
      counter.dataset.countProgress = '1';
      counter.textContent = formatMetricCount(target, counter.dataset.countFormat);
    });
    card.querySelector('.metric-status-dot')?.classList.add('is-complete');
  });
}

function animateMetricCards(grid) {
  const cards = Array.from(grid.querySelectorAll('.metric-card'));
  const duration = 2000;

  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    setMetricsToFinalState(cards);
    return;
  }

  let animationStart = null;
  const animate = timestamp => {
    if (animationStart === null) animationStart = timestamp;
    let hasUnfinishedCard = false;

    cards.forEach(card => {
      const elapsed = timestamp - animationStart - Number(card.dataset.startDelay || 0);
      if (elapsed < 0) {
        hasUnfinishedCard = true;
        return;
      }

      card.classList.add('is-started');
      const progress = Math.min(elapsed / duration, 1);
      const easedProgress = easeOutExpo(progress);

      card.querySelectorAll('[data-count-value]').forEach(counter => {
        const target = Number(counter.dataset.countValue);
        counter.dataset.countProgress = String(easedProgress);
        counter.textContent = formatMetricCount(target * easedProgress, counter.dataset.countFormat);
      });

      if (progress === 1) {
        card.querySelector('.metric-status-dot')?.classList.add('is-complete');
      } else {
        hasUnfinishedCard = true;
      }
    });

    if (hasUnfinishedCard) requestAnimationFrame(animate);
  };

  requestAnimationFrame(animate);
}

function initializeMetricsAnimation() {
  const grid = document.getElementById('metricsGrid');
  if (!grid) return;

  if (!('IntersectionObserver' in window)) {
    animateMetricCards(grid);
    return;
  }

  const observer = new IntersectionObserver(entries => {
    if (entries.some(entry => entry.isIntersecting)) {
      observer.disconnect();
      animateMetricCards(grid);
    }
  }, { threshold: 0.15 });

  observer.observe(grid);
}

function initializeThemeToggle() {
  const toggles = document.querySelectorAll('[data-theme-toggle]');
  const themeColorMeta = document.getElementById('themeColorMeta');
  const root = document.documentElement;
  const applyTheme = theme => {
    root.dataset.theme = theme;
    if (themeColorMeta) {
      themeColorMeta.content = theme === 'light' ? '#FAFAFA' : '#05070A';
    }

    const labelKey = theme === 'light' ? 'switchToDark' : 'switchToLight';
    const label = EXACT_SITE_TRANSLATIONS[currentLanguage].nav[labelKey];
    toggles.forEach(toggle => {
      toggle.setAttribute('aria-label', label);
      toggle.setAttribute('aria-pressed', String(theme === 'light'));
      toggle.title = label;
      const screenReaderLabel = toggle.querySelector('.sr-only');
      if (screenReaderLabel) screenReaderLabel.textContent = label;
    });

    window.dispatchEvent(new CustomEvent('themechange', { detail: { theme } }));
  };

  applyTheme(root.dataset.theme === 'dark' ? 'dark' : 'light');
  toggles.forEach(toggle => {
    toggle.addEventListener('click', () => {
      const nextTheme = root.dataset.theme === 'light' ? 'dark' : 'light';
      applyTheme(nextTheme);
      try {
        localStorage.setItem(THEME_STORAGE_KEY, nextTheme);
      } catch (error) {
        console.warn('Unable to save the theme preference; the current page theme remains active.', error);
      }
    });
  });
}

function getTranslation(language, key) {
  return key.split('.').reduce((value, part) => value?.[part], EXACT_SITE_TRANSLATIONS[language]);
}

const originalTextNodeValues = new WeakMap();
const originalAttributeValues = new WeakMap();
const i18nDataKeys = {
  'aria-label': 'i18nAriaLabel',
  placeholder: 'i18nPlaceholder',
  title: 'i18nTitle'
};

function translateDocumentText(language) {
  document.querySelectorAll('[data-i18n]').forEach(el => {
    if (el.closest('[data-count-value]')) return;
    const key = el.dataset.i18n;
    if (!key) return;

    if (!originalTextNodeValues.has(el)) {
      originalTextNodeValues.set(el, el.textContent);
    }

    const translated = getTranslation(language, key);
    const nextValue = typeof translated === 'string'
      ? translated
      : (language === 'en' ? originalTextNodeValues.get(el) : null);

    if (typeof nextValue !== 'string') return;

    if (el.children.length === 0) {
      el.textContent = nextValue;
    } else {
      const textNode = Array.from(el.childNodes).find(n => n.nodeType === Node.TEXT_NODE && n.nodeValue.trim());
      if (textNode) textNode.nodeValue = nextValue;
    }
  });
}

function translateDocumentAttributes(language) {
  const translatableAttributes = ['aria-label', 'placeholder', 'title'];
  const elements = document.querySelectorAll('[aria-label], [placeholder], [title]');

  elements.forEach(element => {
    const originalValues = originalAttributeValues.get(element) || {};

    translatableAttributes.forEach(attribute => {
      if (!element.hasAttribute(attribute)) return;
      if (!(attribute in originalValues)) originalValues[attribute] = element.getAttribute(attribute);
      const original = originalValues[attribute];
      const dataKey = element.dataset[i18nDataKeys[attribute]];
      const keyedTranslation = dataKey ? getTranslation(language, dataKey) : null;
      const translated = language === 'en'
        ? (typeof keyedTranslation === 'string' ? keyedTranslation : original)
        : (typeof keyedTranslation === 'string' ? keyedTranslation : ENGLISH_TO_SINHALA.get(original));

      if (typeof translated === 'string') element.setAttribute(attribute, translated);
    });

    originalAttributeValues.set(element, originalValues);
  });
}

function initializeLanguage() {
  const root = document.documentElement;
  const languageOptions = document.querySelectorAll('[data-language-choice]');
  const fadingElement = document.body;
  const counters = document.querySelectorAll('[data-count-value]');
  let transitionTimeout;

  const applyLanguage = (language, { persist = false, animate = false } = {}) => {
    if (!LANGUAGE_OPTIONS.includes(language)) language = 'en';
    const isChanging = currentLanguage !== language;
    currentLanguage = language;

    const shouldAnimate = animate && isChanging && !window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (shouldAnimate && fadingElement) {
      window.clearTimeout(transitionTimeout);
      fadingElement.classList.add('is-language-fading', 'is-language-hidden');
    }

    root.dataset.lang = language;
    root.lang = language;

    // On-demand Sinhala fonts injection
    if (language === 'si' && !document.getElementById('sinhala-fonts')) {
      const lk = document.createElement('link');
      lk.rel = 'stylesheet';
      lk.id = 'sinhala-fonts';
      lk.href = 'https://fonts.googleapis.com/css2?family=Gemunu+Libre:wght@600;700;800&family=Noto+Sans+Sinhala:wght@400;500;700&family=Yaldevi:wght@400;500;600&display=swap';
      lk.onload = () => {
        if (window.ScrollTrigger && typeof window.ScrollTrigger.refresh === 'function') {
          window.ScrollTrigger.refresh();
        }
      };
      document.head.appendChild(lk);
    }

    // Restore plain text on split headings BEFORE text is rewritten.
    if (window.Motion && typeof window.Motion.unsplitAll === 'function') {
      window.Motion.unsplitAll();
    }

    // Apply page-specific title
    const pageKey = getResolvedPageKey();
    const resolvedTitle = EXACT_SITE_TRANSLATIONS[language]?.pageTitles?.[pageKey] || EXACT_SITE_TRANSLATIONS[language]?.runtime?.pageTitle;
    if (resolvedTitle) {
      document.title = resolvedTitle;
    }

    translateDocumentText(language);
    translateDocumentAttributes(language);
    document.querySelectorAll('[data-i18n-aria-label], [data-i18n-placeholder]').forEach(element => {
      ['aria-label', 'placeholder'].forEach(attribute => {
        const key = element.dataset[i18nDataKeys[attribute]];
        if (!key) return;
        const translation = getTranslation(language, key);
        if (typeof translation === 'string') element.setAttribute(attribute, translation);
      });
    });

    const themeLabelKey = root.dataset.theme === 'light' ? 'switchToDark' : 'switchToLight';
    const themeLabel = EXACT_SITE_TRANSLATIONS[language].nav[themeLabelKey];
    document.querySelectorAll('[data-theme-toggle]').forEach(toggle => {
      toggle.setAttribute('aria-label', themeLabel);
      toggle.title = themeLabel;
      const screenReaderLabel = toggle.querySelector('.sr-only');
      if (screenReaderLabel) screenReaderLabel.textContent = themeLabel;
    });

    const mobileNavToggle = document.getElementById('mobileNavToggle');
    if (mobileNavToggle) {
      const isOpen = mobileNavToggle.getAttribute('aria-expanded') === 'true';
      mobileNavToggle.setAttribute('aria-label', EXACT_SITE_TRANSLATIONS[language].runtime[isOpen ? 'mobileMenuClose' : 'mobileMenuOpen']);
    }

    languageOptions.forEach(option => {
      const isActive = option.dataset.languageChoice === language;
      option.classList.toggle('is-active', isActive);
      option.setAttribute('aria-pressed', String(isActive));
    });

    counters.forEach(counter => {
      const progress = Number(counter.dataset.countProgress ?? 0);
      const target = Number(counter.dataset.countValue);
      counter.textContent = formatMetricCount(target * progress, counter.dataset.countFormat);
    });

    if (document.getElementById('hero')) {
      setPillar(currentPillarKey, { animate: false });
    }
    if (document.getElementById('industriesGrid')) {
      renderIndustries(currentIndustryQuery);
    }
    if (currentConsultationData && document.getElementById('contactForm')) {
      renderConsultationBrief(currentConsultationData);
    }

    if (persist && isChanging) {
      try {
        localStorage.setItem(LANGUAGE_STORAGE_KEY, language);
      } catch (error) {
        console.warn('Unable to save the language preference; the current page language remains active.', error);
      }
    }

    // Motion listens for this to re-split headings and refresh ScrollTrigger.
    window.dispatchEvent(new CustomEvent('langchange', {
      detail: { language: currentLanguage, previousLanguage: isChanging ? (language === 'en' ? 'si' : 'en') : language }
    }));

    if (shouldAnimate && fadingElement) {
      transitionTimeout = window.setTimeout(() => {
        window.requestAnimationFrame(() => fadingElement.classList.remove('is-language-hidden'));
      }, 120);
    }
  };

  languageOptions.forEach(option => {
    option.addEventListener('click', () => applyLanguage(option.dataset.languageChoice, { persist: true, animate: true }));
  });

  applyLanguage(root.dataset.lang, { persist: false, animate: false });
}

function initializeSmartNavigation() {
  const header = document.getElementById('siteHeader');
  const mobileNavToggle = document.getElementById('mobileNavToggle');
  const mobileNavPanel = document.getElementById('mobileNavPanel');
  if (!header) return;

  // The capsule stays visible (like the reference) and condenses once you scroll.
  let ticking = false;
  const syncHeaderState = () => {
    ticking = false;
    header.classList.toggle('is-scrolled', window.scrollY > 24);
  };
  syncHeaderState();
  window.addEventListener('scroll', () => {
    if (!ticking) {
      ticking = true;
      window.requestAnimationFrame(syncHeaderState);
    }
  }, { passive: true });

  const lockScroll = locked => {
    document.documentElement.style.overflow = locked ? 'hidden' : '';
    document.body.classList.toggle('menu-open', locked);
    if (window.Motion) (locked ? window.Motion.lock : window.Motion.unlock)();
  };

  function closeMobileNavigation(restoreFocus = true) {
    if (!mobileNavToggle || !mobileNavPanel) return;
    mobileNavToggle.setAttribute('aria-expanded', 'false');
    mobileNavToggle.setAttribute('aria-label', EXACT_SITE_TRANSLATIONS[currentLanguage].runtime.mobileMenuOpen);
    mobileNavPanel.hidden = true;
    lockScroll(false);
    if (restoreFocus) {
      mobileNavToggle.focus();
    }
  }

  if (mobileNavToggle && mobileNavPanel) {
    mobileNavToggle.addEventListener('click', (e) => {
      e.stopPropagation();
      const isOpen = mobileNavToggle.getAttribute('aria-expanded') === 'true';
      const willOpen = !isOpen;
      mobileNavToggle.setAttribute('aria-expanded', String(willOpen));
      mobileNavToggle.setAttribute(
        'aria-label',
        EXACT_SITE_TRANSLATIONS[currentLanguage].runtime[willOpen ? 'mobileMenuClose' : 'mobileMenuOpen']
      );
      mobileNavPanel.hidden = !willOpen;
      lockScroll(willOpen);
      if (willOpen) {
        setTimeout(() => {
          (document.getElementById('mobileNavCloseBtn') || mobileNavPanel.querySelector('a'))?.focus();
        }, 50);
      }
    });

    const mobileNavCloseBtn = document.getElementById('mobileNavCloseBtn');
    if (mobileNavCloseBtn) {
      mobileNavCloseBtn.addEventListener('click', () => closeMobileNavigation(true));
    }

    mobileNavPanel.querySelectorAll('a').forEach(link => {
      link.addEventListener('click', () => closeMobileNavigation(false));
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && !mobileNavPanel.hidden) {
        closeMobileNavigation(true);
      }
    });

    window.addEventListener('resize', () => {
      if (window.innerWidth >= 1024 && !mobileNavPanel.hidden) {
        closeMobileNavigation(false);
      }
    });
  }
}

function highlightCurrentNav() {
  const pageKey = getResolvedPageKey();
  const solutionSubpages = ['services', 'bpo', 'it-solutions', 'software', 'pos', 'companies', 'citadel-it-solutions'];
  const navItems = document.querySelectorAll('.primary-nav .nav-pill-item, .mobile-nav-panel .mobile-nav-link');

  navItems.forEach(item => {
    const navKey = item.getAttribute('data-nav');
    const href = item.getAttribute('href') || '';
    let isCurrent = false;

    if (navKey === pageKey) {
      isCurrent = true;
    } else if (navKey === 'companies' && solutionSubpages.includes(pageKey)) {
      isCurrent = true;
    } else if (pageKey !== 'home' && href.includes(`${pageKey}.html`)) {
      isCurrent = true;
    }

    item.classList.toggle('active', isCurrent);
    if (isCurrent) {
      item.setAttribute('aria-current', 'page');
    } else {
      item.removeAttribute('aria-current');
    }
  });

  // Also highlight any matching mega-menu items or mobile sublinks
  document.querySelectorAll('.mega-item, .mobile-nav-sublink').forEach(item => {
    const href = item.getAttribute('href') || '';
    const isCurrent = pageKey !== 'home' && href.includes(`${pageKey}.html`);
    item.classList.toggle('active', isCurrent);
    if (isCurrent) {
      item.setAttribute('aria-current', 'page');
    } else {
      item.removeAttribute('aria-current');
    }
  });
}

function initializeSolutionsDropdown() {
  const dropdown = document.querySelector('.nav-dropdown');
  if (!dropdown) return;

  const trigger = dropdown.querySelector('.nav-dropdown-trigger');
  const caret = dropdown.querySelector('.nav-dropdown-caret');
  const menu = dropdown.querySelector('.nav-mega-menu');

  const updateState = (isOpen) => {
    dropdown.classList.toggle('is-open', isOpen);
    if (trigger) trigger.setAttribute('aria-expanded', String(isOpen));
    if (menu) menu.setAttribute('aria-hidden', String(!isOpen));
  };

  // Hover/focus open the menu through CSS; keep ARIA in sync with it.
  dropdown.addEventListener('mouseenter', () => updateState(true));
  dropdown.addEventListener('mouseleave', () => updateState(false));

  if (caret) {
    caret.addEventListener('click', (e) => {
      e.preventDefault();
      e.stopPropagation();
      updateState(!dropdown.classList.contains('is-open'));
    });
  }

  if (trigger) {
    trigger.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowDown') {
        e.preventDefault();
        updateState(true);
        menu?.querySelector('a')?.focus();
      }
    });
  }

  document.addEventListener('click', (e) => {
    if (!dropdown.contains(e.target)) {
      updateState(false);
    }
  });

  dropdown.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      updateState(false);
      trigger?.focus();
    }
  });

  dropdown.addEventListener('focusout', (e) => {
    if (!dropdown.contains(e.relatedTarget)) {
      updateState(false);
    }
  });
}

function initializeSolutionCards() {
  document.querySelectorAll('.solution-card').forEach(card => {
    card.addEventListener('click', (e) => {
      // Allow internal links (e.g. quick pill or arrow link) to handle their own navigation
      if (e.target.closest('a')) return;
      const arrow = card.querySelector('.solution-card-arrow');
      const route = card.dataset.cardRoute || arrow?.getAttribute('href');
      if (route) {
        window.location.href = route;
      }
    });
  });
}

function initializeSmoothScroll() {
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', (e) => {
      const hash = anchor.getAttribute('href');
      if (hash && hash !== '#' && hash.length > 1) {
        const target = document.querySelector(hash);
        if (target) {
          e.preventDefault();
          if (window.Motion && typeof window.Motion.scrollTo === 'function') {
            window.Motion.scrollTo(target, { offset: hash === '#siteHeader' ? 0 : -96 });
          } else {
            target.scrollIntoView({ behavior: 'smooth', block: 'start' });
          }
        }
      }
    });
  });
}

function initializeHeroBackground() {
  const frame = document.getElementById('heroBackgroundFrame');
  const lightImage = document.getElementById('heroBackgroundLightImage');
  const darkImage = document.getElementById('heroBackgroundDarkImage');
  if (!frame) return;

  const markLoaded = () => frame.classList.add('is-loaded');

  const checkImage = img => {
    if (!img) return;
    if (img.complete) {
      if (img.naturalWidth > 0) markLoaded();
      return;
    }
    img.addEventListener('load', markLoaded, { once: true });
    img.addEventListener('error', () => {
      markLoaded();
    }, { once: true });
  };

  checkImage(lightImage);
  checkImage(darkImage);
}

// Populate Page Section: 15 Core Industries
function renderIndustries(query = '') {
  const grid = document.getElementById('industriesGrid');
  if (!grid) return;

  currentIndustryQuery = query;
  const q = query.trim().toLowerCase();
  const industries = EXACT_SITE_TRANSLATIONS[currentLanguage].industriesSection.sectors;
  const englishIndustries = EXACT_SITE_TRANSLATIONS.en.industriesSection.sectors;
  const sinhalaIndustries = EXACT_SITE_TRANSLATIONS.si.industriesSection.sectors;
  const filtered = industries
    .map((industry, index) => ({
      ...industry,
      index,
      english: englishIndustries[index],
      sinhala: sinhalaIndustries[index]
    }))
    .filter(industry =>
      !q ||
      industry.title.toLowerCase().includes(q) ||
      industry.desc.toLowerCase().includes(q) ||
      industry.english.title.toLowerCase().includes(q) ||
      industry.english.desc.toLowerCase().includes(q) ||
      industry.sinhala.title.toLowerCase().includes(q) ||
      industry.sinhala.desc.toLowerCase().includes(q)
    );

  if (filtered.length === 0) {
    grid.innerHTML = `<div class="industry-empty">${EXACT_SITE_TRANSLATIONS[currentLanguage].runtime.noIndustryResults}</div>`;
    return;
  }

  grid.innerHTML = filtered.map(ind => `
    <article class="industry-card">
      <div>
        <div class="industry-badge">${ind.badge}</div>
        <h4 class="industry-title font-sinhala-heading">${ind.title}</h4>
        <p class="industry-desc font-sinhala-body">${ind.desc}</p>
      </div>
      <button type="button" data-industry-index="${ind.index}" class="industry-inquire-btn font-sinhala-heading">
        <span>${EXACT_SITE_TRANSLATIONS[currentLanguage].industriesSection.requestPodCta}</span>
      </button>
    </article>
  `).join('');
}

function initializeIndustries() {
  const grid = document.getElementById('industriesGrid');
  if (!grid) return;

  renderIndustries('');

  // Single delegated click listener for all industry inquiry buttons
  grid.addEventListener('click', (e) => {
    const btn = e.target.closest('.industry-inquire-btn');
    if (!btn) return;
    const sectorIndex = Number(btn.getAttribute('data-industry-index'));
    const industries = EXACT_SITE_TRANSLATIONS[currentLanguage].industriesSection.sectors;
    const englishIndustries = EXACT_SITE_TRANSLATIONS.en.industriesSection.sectors;
    const sector = industries[sectorIndex]?.title || englishIndustries[sectorIndex]?.title;
    const msg = document.getElementById('formMessage');
    if (msg && sector) {
      msg.value = EXACT_SITE_TRANSLATIONS[currentLanguage].runtime.inquiryMessage.replace('{sector}', sector);
      scrollToSection('section-contact');
    } else if (sector) {
      window.location.href = `contact.html?sector=${encodeURIComponent(sector)}`;
    }
  });

  const industrySearch = document.getElementById('industrySearchInput');
  if (industrySearch) {
    industrySearch.addEventListener('input', debounce((e) => {
      renderIndustries(e.target.value);
    }, 150));
  }
}

// Pillar switcher in the hero (orb click or chips)
function setPillar(pillarKey, { animate = false } = {}) {
  currentPillarKey = Object.prototype.hasOwnProperty.call(EXACT_SITE_TRANSLATIONS.en.hero.pillarContent, pillarKey) ? pillarKey : 'all';
  const data = EXACT_SITE_TRANSLATIONS[currentLanguage].hero.pillarContent[currentPillarKey];
  const actionEl = document.getElementById('heroActionPhrase');
  const descEl = document.getElementById('heroDescription');
  const ctaLabels = document.querySelectorAll('#heroExploreBtn .roll-btn-label');

  if (actionEl) {
    actionEl.textContent = data.verb;
    // If the phrase was already split into words, split it again (and animate on user clicks).
    if (window.Motion && actionEl.dataset.splitDone !== undefined) {
      window.Motion.refreshSplit(actionEl, { animate });
    }
  }
  if (descEl) descEl.textContent = data.desc;
  ctaLabels.forEach(label => { label.textContent = data.cta; });

  document.querySelectorAll('.pillar-chip').forEach(chip => {
    const isMatch = chip.getAttribute('data-pillar') === currentPillarKey;
    chip.classList.toggle('is-active', isMatch);
    chip.setAttribute('aria-pressed', String(isMatch));
  });
}

function formatTemplate(template, values) {
  return template.replace(/\{(\w+)\}/g, (_, key) => values[key] || '');
}

function renderConsultationBrief(data) {
  const translation = EXACT_SITE_TRANSLATIONS[currentLanguage];
  const briefLabels = translation.runtime.brief;
  const serviceSelect = document.getElementById('formService');
  const selectedService = serviceSelect?.selectedOptions[0]?.textContent.trim() || '';
  const message = data.message;
  const budget = data.budget;
  const budgetLabel = currentLanguage === 'si' ? 'අයවැය පරාසය:' : 'Indicative Budget:';
  const briefText = [
    briefLabels.greeting,
    '',
    formatTemplate(briefLabels.introduction, data),
    `${briefLabels.emailLabel} ${data.email}`,
    `${briefLabels.requirementLabel} ${selectedService}`,
    ...(budget ? [`${budgetLabel} ${budget}`] : []),
    ...(message ? [`${briefLabels.scopeLabel} ${message}`] : []),
    '',
    briefLabels.closing
  ].join('\n');

  const feedback = document.getElementById('formFeedback');
  const preview = document.getElementById('whatsappBriefPreview');
  const previewBox = document.getElementById('whatsappPreviewBox');
  const whatsappLink = document.getElementById('openWhatsAppBtn');
  const copyButton = document.getElementById('copyBriefBtn');
  const emailButton = document.getElementById('emailBriefBtn');

  if (feedback) {
    feedback.textContent = `✓ ${formatTemplate(translation.runtime.formFeedback, data)}`;
    feedback.classList.remove('hidden');
  }
  if (preview) preview.textContent = briefText;
  if (previewBox) previewBox.classList.remove('hidden');
  if (whatsappLink) whatsappLink.href = citadelWhatsAppUrl(briefText);
  if (emailButton) {
    const subject = encodeURIComponent(`Consultation Brief: ${data.company || 'New Inquiry'} (${selectedService})`);
    emailButton.href = `mailto:${window.CITADEL_CONTACT.email}?subject=${subject}&body=${encodeURIComponent(briefText)}`;
  }
  if (copyButton) copyButton.textContent = isBriefCopied ? translation.runtime.copiedBrief : translation.runtime.copyBrief;
}

function initializeHeroFeatures() {
  if (!document.getElementById('hero')) return;

  // Orb cycles the pillars: All Triad → Support → Workforce → Software
  const orb = document.getElementById('triadIconBtn');
  if (orb) {
    orb.addEventListener('click', () => {
      currentPillarIndex = (currentPillarIndex + 1) % pillarOrder.length;
      setPillar(pillarOrder[currentPillarIndex], { animate: true });
    });
  }

  document.querySelectorAll('.pillar-chip').forEach(chip => {
    chip.addEventListener('click', () => {
      const key = chip.getAttribute('data-pillar');
      currentPillarIndex = Math.max(0, pillarOrder.indexOf(key));
      setPillar(key, { animate: true });
    });
  });
}

function initializeContactForm() {
  const contactForm = document.getElementById('contactForm');
  if (!contactForm) return;

  // Handle Budget Chips (if present)
  const budgetChips = document.querySelectorAll('.chip-budget');
  const budgetInput = document.getElementById('formBudget');

  budgetChips.forEach(chip => {
    chip.addEventListener('click', () => {
      budgetChips.forEach(c => {
        c.classList.remove('is-active');
        c.setAttribute('aria-pressed', 'false');
      });
      chip.classList.add('is-active');
      chip.setAttribute('aria-pressed', 'true');
      const val = chip.dataset.budget || chip.textContent.trim();
      if (budgetInput) {
        budgetInput.value = val;
      }
      if (currentConsultationData) {
        currentConsultationData.budget = val;
        renderConsultationBrief(currentConsultationData);
      }
    });
  });

  // Handle URL query parameters (e.g. ?service=pos&sector=Retail)
  try {
    const urlParams = new URLSearchParams(window.location.search);
    const serviceParam = urlParams.get('service');
    const sectorParam = urlParams.get('sector');

    const serviceAliasMap = {
      pos: ['ai cloud pos', 'pos', 'point of sale', 'iot'],
      bpo: ['customer experience', 'inbound', 'outbound', 'bpo', 'call center'],
      cx: ['customer experience', 'inbound', 'outbound'],
      workforce: ['dedicated workforce', 'hr outsourcing', 'staffing', 'manpower'],
      hr: ['dedicated workforce', 'hr outsourcing'],
      software: ['custom software', 'web/mobile', 'engineering', 'saas'],
      finance: ['financial accounting', 'bookkeeping', 'ledger'],
      accounting: ['financial accounting', 'bookkeeping', 'ledger'],
      it: ['managed it', 'cloud (aws/azure)', 'secops'],
      'it-solutions': ['managed it', 'cloud (aws/azure)', 'secops'],
      secops: ['managed it', 'secops'],
      verification: ['background verification', 'screening']
    };

    let matchedServiceText = '';

    if (serviceParam) {
      const serviceSelect = document.getElementById('formService');
      if (serviceSelect) {
        const lowerParam = serviceParam.toLowerCase().trim();
        const keywords = serviceAliasMap[lowerParam] || [lowerParam];
        let found = false;

        for (const kw of keywords) {
          for (let i = 0; i < serviceSelect.options.length; i++) {
            const optVal = serviceSelect.options[i].value.toLowerCase();
            const optText = serviceSelect.options[i].text.toLowerCase();
            if (optVal.includes(kw) || optText.includes(kw)) {
              serviceSelect.selectedIndex = i;
              matchedServiceText = serviceSelect.options[i].text;
              found = true;
              break;
            }
          }
          if (found) break;
        }
      }
    }

    const messageInput = document.getElementById('formMessage');
    if (messageInput && !messageInput.value) {
      if (serviceParam && sectorParam) {
        const serviceName = matchedServiceText || serviceParam.toUpperCase();
        messageInput.value = currentLanguage === 'si'
          ? `${sectorParam} ක්ෂේත්‍රය සඳහා ${serviceName} පිළිබඳ උපදේශනයක් ලබා ගැනීමට කැමැත්තෙමු.`
          : `Interested in Citadel Triad ${serviceName} solutions for the ${sectorParam} sector.`;
      } else if (sectorParam) {
        messageInput.value = EXACT_SITE_TRANSLATIONS[currentLanguage].runtime.inquiryMessage.replace('{sector}', sectorParam);
      } else if (serviceParam) {
        const serviceName = matchedServiceText || serviceParam.toUpperCase();
        messageInput.value = currentLanguage === 'si'
          ? `${serviceName} පිළිබඳ විශේෂඥ උපදේශනයක් සහ කණ්ඩායම් සැලසුමක් ලබා ගැනීමට කැමැත්තෙමු.`
          : `Interested in scoping requirements and dedicated pods for ${serviceName}.`;
      }
    }
  } catch (err) {
    console.warn('Unable to parse URL parameters for consultation form.', err);
  }

  // Clear validation error on field input
  const formInputs = contactForm.querySelectorAll('input, textarea, select');
  formInputs.forEach(input => {
    const clearError = () => {
      input.classList.remove('form-input-invalid');
      input.removeAttribute('aria-invalid');
      const errorMsg = document.getElementById(`${input.id}Error`);
      if (errorMsg) errorMsg.classList.add('hidden');
      const errorBanner = document.getElementById('formErrorBanner');
      if (errorBanner) errorBanner.classList.add('hidden');
    };
    input.addEventListener('input', clearError);
    input.addEventListener('change', clearError);
  });

  contactForm.addEventListener('submit', (e) => {
    e.preventDefault();
    const nameInput = document.getElementById('formName');
    const companyInput = document.getElementById('formCompany');
    const emailInput = document.getElementById('formEmail');
    const countryInput = document.getElementById('formCountry');
    const messageInput = document.getElementById('formMessage');
    const budgetInput = document.getElementById('formBudget');
    const errorBanner = document.getElementById('formErrorBanner');
    const successBanner = document.getElementById('formSuccessBanner');

    const name = nameInput ? nameInput.value.trim() : '';
    const company = companyInput ? companyInput.value.trim() : '';
    const email = emailInput ? emailInput.value.trim() : '';
    const country = countryInput ? countryInput.value.trim() : '';
    const message = messageInput ? messageInput.value.trim() : '';
    const budget = budgetInput ? budgetInput.value.trim() : '';

    let hasErrors = false;
    let firstInvalidInput = null;

    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    function setFieldError(input, errorElementId, isError) {
      if (!input) return;
      const errorSpan = document.getElementById(errorElementId);
      if (isError) {
        input.classList.add('form-input-invalid');
        input.setAttribute('aria-invalid', 'true');
        if (errorSpan) errorSpan.classList.remove('hidden');
        if (!firstInvalidInput) firstInvalidInput = input;
        hasErrors = true;
      } else {
        input.classList.remove('form-input-invalid');
        input.removeAttribute('aria-invalid');
        if (errorSpan) errorSpan.classList.add('hidden');
      }
    }

    setFieldError(nameInput, 'formNameError', name.length < 2);
    setFieldError(companyInput, 'formCompanyError', company.length < 2);
    setFieldError(emailInput, 'formEmailError', !emailRegex.test(email));
    setFieldError(countryInput, 'formCountryError', country.length < 2);

    if (hasErrors) {
      if (errorBanner) errorBanner.classList.remove('hidden');
      if (successBanner) successBanner.classList.add('hidden');
      if (firstInvalidInput) firstInvalidInput.focus();
      return;
    }

    if (errorBanner) errorBanner.classList.add('hidden');
    if (successBanner) successBanner.classList.remove('hidden');

    currentConsultationData = { name, company, email, country, message, budget };
    isBriefCopied = false;
    renderConsultationBrief(currentConsultationData);

    const previewBox = document.getElementById('whatsappPreviewBox');
    if (previewBox) {
      previewBox.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }
  });

  const copyBriefBtn = document.getElementById('copyBriefBtn');
  if (copyBriefBtn) {
    copyBriefBtn.addEventListener('click', async () => {
      const text = document.getElementById('whatsappBriefPreview').textContent;
      if (!navigator.clipboard || !navigator.clipboard.writeText) {
        console.warn('Clipboard access is unavailable in this browser context.');
        return;
      }

      try {
        await navigator.clipboard.writeText(text);
      } catch (error) {
        console.warn('Unable to copy the consultation brief.', error);
        return;
      }

      isBriefCopied = true;
      copyBriefBtn.textContent = EXACT_SITE_TRANSLATIONS[currentLanguage].runtime.copiedBrief;
      window.clearTimeout(copyResetTimeout);
      copyResetTimeout = window.setTimeout(() => {
        isBriefCopied = false;
        copyBriefBtn.textContent = EXACT_SITE_TRANSLATIONS[currentLanguage].runtime.copyBrief;
      }, 2000);
    });
  }
}

/**
 * Shared Chrome Mount Controller
 * Renders the floating-capsule header (with mega menu, roll CTA, full-screen
 * mobile overlay) and the dark footer (Citadel background scaleX(-1),
 * "Let's build" marquee, link columns) into #siteHeaderMount / #siteFooterMount.
 */
function renderChrome(pageId) {
  let headerMount = document.getElementById('siteHeaderMount');
  let footerMount = document.getElementById('siteFooterMount');

  // Progressive enhancement: if a page still contains a static header or footer,
  // replace it with a mount point so every page gets the same chrome.
  if (!headerMount) {
    const existingHeader = document.getElementById('siteHeader');
    if (existingHeader) {
      headerMount = document.createElement('div');
      headerMount.id = 'siteHeaderMount';
      existingHeader.parentNode.insertBefore(headerMount, existingHeader);
      existingHeader.remove();
      document.getElementById('mobileNavPanel')?.remove();
    }
  }

  if (!footerMount) {
    const existingFooter = document.getElementById('siteFooter') || document.querySelector('footer');
    if (existingFooter) {
      footerMount = document.createElement('div');
      footerMount.id = 'siteFooterMount';
      existingFooter.parentNode.insertBefore(footerMount, existingFooter);
      existingFooter.remove();
    }
  }

  const brandLogoHtml = () => `
  <img class="brand-logo brand-logo-hrz brand-logo-blue" src="assets/images/CTBL-HRZ.png" alt="Citadel Triad" width="4029" height="858" decoding="async">
  <img class="brand-logo brand-logo-hrz brand-logo-white" src="assets/images/CTWH-HRZ.png" alt="Citadel Triad" width="4029" height="858" decoding="async">`;

  const arrowSvg = `
    <svg class="roll-btn-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>`;

  if (headerMount) {
    const skipTarget = document.getElementById('main') ? '#main' : (document.getElementById('hero') ? '#hero' : '#appFrame');
    headerMount.innerHTML = `
      <a href="${skipTarget}" class="skip-to-content" data-i18n="runtime.skipToContent">Skip to main content</a>
      <header class="site-header" id="siteHeader">
        <div class="nav-capsule">
          <a href="index.html" id="brandHomeBtn" class="brand-dock" aria-label="Citadel Triad home" data-i18n-aria-label="runtime.brandHomeLabel">
            ${brandLogoHtml()}
          </a>

          <nav class="primary-nav" aria-label="Primary navigation" data-i18n-aria-label="runtime.navLabel">
            <div class="primary-nav-links">

              <div class="nav-dropdown">
                <a href="companies.html" data-nav="companies" id="navSolutionsTrigger" class="nav-pill-item nav-dropdown-trigger font-sinhala-heading" aria-haspopup="true" aria-expanded="false" aria-controls="solutionsMegaMenu">
                  <span data-i18n="nav.companies">Our Companies</span>
                  <svg class="nav-dropdown-caret" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M5 1v8M1 5h8"/></svg>
                </a>

                <div class="nav-mega-menu" id="solutionsMegaMenu" role="menu" aria-label="Citadel Triad group companies" aria-hidden="true" data-lenis-prevent>
                  <div class="mega-list" role="none">
                    <div class="mega-group-label font-sinhala-heading" role="none" data-i18n="nav.groupItCompany">Citadel IT Solutions</div>
                    <a href="citadel-it-solutions.html" class="mega-item mega-item-company" role="menuitem">
                      <div class="mega-item-title font-sinhala-heading" data-i18n="nav.divisions.itCompany">Citadel IT Solutions overview</div>
                      <div class="mega-item-desc font-sinhala-body" data-i18n="nav.divisions.itCompanyDesc">The group's technology company</div>
                    </a>
                    <a href="it-solutions.html" class="mega-item" role="menuitem">
                      <div class="mega-item-title font-sinhala-heading" data-i18n="nav.divisions.it">Managed IT &amp; SecOps</div>
                      <div class="mega-item-desc font-sinhala-body" data-i18n="nav.divisions.itDesc">L1–L3 Desk, Cloud &amp; Zero-Trust SecOps</div>
                    </a>
                    <a href="software.html" class="mega-item" role="menuitem">
                      <div class="mega-item-title font-sinhala-heading" data-i18n="nav.divisions.software">Custom Software &amp; Cloud</div>
                      <div class="mega-item-desc font-sinhala-body" data-i18n="nav.divisions.softwareDesc">Enterprise Web, SaaS &amp; Mobile Apps</div>
                    </a>
                    <a href="pos.html" class="mega-item" role="menuitem">
                      <div class="mega-item-title font-sinhala-heading" data-i18n="nav.divisions.pos">Citadel POS (AI Cloud POS)</div>
                      <div class="mega-item-desc font-sinhala-body" data-i18n="nav.divisions.posDesc">Next-Gen Cloud POS &amp; Smart Terminal</div>
                    </a>
                    <div class="mega-group-label font-sinhala-heading" role="none" data-i18n="nav.groupServices">Group services</div>
                    <a href="bpo.html" class="mega-item" role="menuitem">
                      <div class="mega-item-title font-sinhala-heading" data-i18n="nav.divisions.bpo">Customer Ops &amp; 24/7 BPO</div>
                      <div class="mega-item-desc font-sinhala-body" data-i18n="nav.divisions.bpoDesc">Inbound, Outbound &amp; Back-Office Ops</div>
                    </a>
                    <a href="services.html" class="mega-item" role="menuitem">
                      <div class="mega-item-title font-sinhala-heading" data-i18n="nav.allServices">All services</div>
                      <div class="mega-item-desc font-sinhala-body" data-i18n="nav.allServicesDesc">Every capability across the group</div>
                    </a>
                  </div>

                  <div>
                    <div class="mega-feature-head">
                      <span class="font-sinhala-heading" data-i18n="nav.featuredGroupHead">Our group</span>
                      <span class="badge-hot font-sinhala-heading" data-i18n="nav.featuredBadge">FEATURED</span>
                    </div>
                    <div class="mega-cards">
                      <a href="companies.html" class="mega-card" role="menuitem">
                        <div>
                          <div class="mega-card-title font-sinhala-heading" data-i18n="nav.featuredGroupTitle">The Citadel Triad Group</div>
                          <div class="mega-card-desc font-sinhala-body" data-i18n="nav.featuredGroupDesc">See how our companies fit together, and what is coming next.</div>
                        </div>
                        <div class="mega-card-visual stage-0" aria-hidden="true"></div>
                      </a>
                      <a href="pos.html" class="mega-card" role="menuitem">
                        <div>
                          <div class="mega-card-title font-sinhala-heading" data-i18n="nav.divisions.pos">Citadel POS (AI Cloud POS)</div>
                          <div class="mega-card-desc font-sinhala-body" data-i18n="nav.divisions.posDesc">Next-Gen Cloud POS &amp; Smart Terminal</div>
                        </div>
                        <div class="mega-card-visual stage-3" aria-hidden="true"></div>
                      </a>
                    </div>
                  </div>
                </div>
              </div>

              <a href="industries.html" data-nav="industries" class="nav-pill-item font-sinhala-heading">
                <span data-i18n="nav.industries">Industries</span>
                <span class="nav-count" aria-hidden="true">15</span>
              </a>
              <a href="methodology.html" data-nav="methodology" data-i18n="nav.methodology" class="nav-pill-item font-sinhala-heading">Methodology</a>
              <a href="about.html" data-nav="about" data-i18n="nav.company" class="nav-pill-item font-sinhala-heading">Company</a>
            </div>
          </nav>

          <div class="utility-dock">
            <a href="contact.html" data-nav="contact" class="roll-btn roll-btn-outline roll-btn-sm nav-roll-cta">
              <span class="roll-btn-inner">
                <span class="roll-btn-label font-sinhala-heading" data-i18n="nav.contactUs">Contact us</span>
                <span class="roll-btn-label roll-btn-duplicate font-sinhala-heading" aria-hidden="true" data-i18n="nav.contactUs">Contact us</span>
              </span>
            </a>

            <div class="header-lang-switch" role="group" aria-label="Language" data-i18n-aria-label="runtime.languageGroupLabel">
              <button type="button" class="language-switch-option" data-language-choice="en" lang="en" aria-label="English">EN</button>
              <button type="button" class="language-switch-option font-sinhala-heading" data-language-choice="si" lang="si" aria-label="සිංහල">සිං</button>
            </div>

            <button type="button" class="theme-toggle-header" data-theme-toggle aria-label="Switch to dark mode" aria-pressed="true" title="Switch to dark mode">
              <span class="sr-only">Switch to dark mode</span>
              <svg class="theme-icon theme-icon-moon" viewBox="0 0 24 24" fill="none" aria-hidden="true">
                <path d="M20.2 15.2A8.7 8.7 0 0 1 8.8 3.8 8.7 8.7 0 1 0 20.2 15.2Z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/>
              </svg>
              <svg class="theme-icon theme-icon-sun" viewBox="0 0 24 24" fill="none" aria-hidden="true">
                <circle cx="12" cy="12" r="4" stroke="currentColor" stroke-width="1.7"/>
                <path d="M12 2v2m0 16v2M4.9 4.9l1.4 1.4m11.4 11.4 1.4 1.4M2 12h2m16 0h2M4.9 19.1l1.4-1.4m11.4-11.4 1.4-1.4" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/>
              </svg>
            </button>

            <button type="button" id="mobileNavToggle" class="mobile-nav-toggle" aria-label="Open navigation menu" aria-controls="mobileNavPanel" aria-expanded="false">
              <span class="menu-bars" aria-hidden="true"><span></span><span></span></span>
            </button>
          </div>
        </div>
      </header>

      <nav id="mobileNavPanel" class="mobile-nav-panel" aria-label="Mobile Navigation" data-i18n-aria-label="runtime.navLabel" data-lenis-prevent hidden>
        <div class="mobile-nav-header">
          <a href="index.html" class="brand-dock" aria-label="Citadel Triad home" data-i18n-aria-label="runtime.brandHomeLabel">
            ${brandLogoHtml()}
          </a>
          <div class="mobile-nav-header-controls">
            <button type="button" class="theme-toggle-header" data-theme-toggle aria-label="Switch to dark mode" aria-pressed="true" title="Switch to dark mode">
              <span class="sr-only">Switch to dark mode</span>
              <svg class="theme-icon theme-icon-moon" viewBox="0 0 24 24" fill="none" aria-hidden="true">
                <path d="M20.2 15.2A8.7 8.7 0 0 1 8.8 3.8 8.7 8.7 0 1 0 20.2 15.2Z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/>
              </svg>
              <svg class="theme-icon theme-icon-sun" viewBox="0 0 24 24" fill="none" aria-hidden="true">
                <circle cx="12" cy="12" r="4" stroke="currentColor" stroke-width="1.7"/>
                <path d="M12 2v2m0 16v2M4.9 4.9l1.4 1.4m11.4 11.4 1.4 1.4M2 12h2m16 0h2M4.9 19.1l1.4-1.4m11.4-11.4 1.4-1.4" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/>
              </svg>
            </button>
            <button type="button" id="mobileNavCloseBtn" class="mobile-nav-close-btn" aria-label="Close navigation menu" data-i18n-aria-label="runtime.mobileMenuClose">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg>
            </button>
          </div>
        </div>

        <div class="mobile-nav-links-wrap">
          <div>
            <a href="companies.html" data-nav="companies" data-i18n="nav.companies" class="mobile-nav-link font-sinhala-heading">Our Companies</a>
            <div class="mobile-nav-sublinks">
              <a href="citadel-it-solutions.html" class="mobile-nav-sublink font-sinhala-heading" data-i18n="nav.groupItCompany">Citadel IT Solutions</a>
              <a href="it-solutions.html" class="mobile-nav-sublink font-sinhala-heading" data-i18n="nav.divisions.it">Managed IT &amp; SecOps</a>
              <a href="software.html" class="mobile-nav-sublink font-sinhala-heading" data-i18n="nav.divisions.software">Custom Software &amp; Cloud</a>
              <a href="pos.html" class="mobile-nav-sublink font-sinhala-heading" data-i18n="nav.divisions.pos">Citadel POS (AI Cloud POS)</a>
              <a href="bpo.html" class="mobile-nav-sublink font-sinhala-heading" data-i18n="nav.divisions.bpo">Customer Ops &amp; 24/7 BPO</a>
              <a href="services.html" class="mobile-nav-sublink font-sinhala-heading" data-i18n="nav.allServices">All services</a>
            </div>
          </div>
          <a href="industries.html" data-nav="industries" data-i18n="nav.industries" class="mobile-nav-link font-sinhala-heading">Industries</a>
          <a href="methodology.html" data-nav="methodology" data-i18n="nav.methodology" class="mobile-nav-link font-sinhala-heading">Methodology</a>
          <a href="about.html" data-nav="about" data-i18n="nav.company" class="mobile-nav-link font-sinhala-heading">Company</a>
        </div>

        <div class="mobile-nav-footer-dock">
          <div class="header-lang-switch mobile-lang-switch" role="group" aria-label="Language" data-i18n-aria-label="runtime.languageGroupLabel">
            <button type="button" class="language-switch-option" data-language-choice="en" lang="en" aria-label="English">EN</button>
            <button type="button" class="language-switch-option font-sinhala-heading" data-language-choice="si" lang="si" aria-label="සිංහල">සිං</button>
          </div>
          <a href="contact.html" data-nav="contact" class="roll-btn roll-btn-primary" style="width:100%">
            <span class="roll-btn-inner">
              <span class="roll-btn-label font-sinhala-heading" data-i18n="nav.contactUs">Contact us</span>
              <span class="roll-btn-label roll-btn-duplicate font-sinhala-heading" aria-hidden="true" data-i18n="nav.contactUs">Contact us</span>
            </span>
            ${arrowSvg}
          </a>
        </div>
      </nav>
    `;
  }

  if (footerMount) {
    const marqueeItems = `
      <span class="footer-marquee-item font-sinhala-heading" data-i18n="footer.marquee.build">LET'S BUILD TOGETHER</span>
      <span class="footer-marquee-dot" aria-hidden="true">•</span>
      <span class="footer-marquee-item is-outline font-sinhala-heading" data-i18n="footer.marquee.scale">SCALE YOUR OPERATIONS</span>
      <span class="footer-marquee-dot" aria-hidden="true">•</span>
      <span class="footer-marquee-item font-sinhala-heading" data-i18n="footer.marquee.pods">24/7 DEDICATED PODS</span>
      <span class="footer-marquee-dot" aria-hidden="true">•</span>
      <span class="footer-marquee-item is-outline font-sinhala-heading" data-i18n="footer.marquee.security">ZERO-TRUST ARCHITECTURE</span>
      <span class="footer-marquee-dot" aria-hidden="true">•</span>
      <span class="footer-marquee-item font-sinhala-heading" data-i18n="footer.marquee.tech">MANAGED IT &amp; SOFTWARE</span>
      <span class="footer-marquee-dot" aria-hidden="true">•</span>`;

    footerMount.innerHTML = `
      <footer class="site-footer" id="siteFooter">
        <div class="footer-bg-stack" aria-hidden="true">
          <picture class="footer-bg-picture footer-bg-picture-light">
            <source srcset="assets/images/599396.webp" type="image/webp">
            <img src="assets/images/599396.webp" alt="" width="2048" height="1365" loading="lazy" decoding="async" class="footer-bg-image footer-bg-image-light" />
          </picture>
          <picture class="footer-bg-picture footer-bg-picture-dark">
            <source srcset="assets/images/590915.webp" type="image/webp">
            <img src="assets/images/590915.webp" alt="" width="2048" height="1365" loading="lazy" decoding="async" class="footer-bg-image footer-bg-image-dark" />
          </picture>
          <div class="footer-bg-overlay"></div>
        </div>

        <div class="footer-top">
          <a href="index.html" class="brand-dock" aria-label="Citadel Triad home" data-i18n-aria-label="runtime.brandHomeLabel">
            ${brandLogoHtml()}
          </a>
        </div>

        <div class="footer-marquee-band" role="region" aria-label="Citadel Marquee">
          <div class="marquee marquee-slow">
            <div class="marquee-track">
              <div class="marquee-content">${marqueeItems}</div>
              <div class="marquee-content" aria-hidden="true">${marqueeItems}</div>
            </div>
          </div>
        </div>

        <div class="footer-main-container">
          <div class="footer-cta-row">
            <span class="footer-status font-sinhala-body">
              <span class="live-dot"><span class="live-dot-ping"></span><span class="live-dot-core"></span></span>
              <span data-i18n="footer.statusBadge">COLOMBO HUB // 24/7 ONLINE</span>
            </span>
            <a href="contact.html" class="roll-btn roll-btn-light">
              <span class="roll-btn-inner">
                <span class="roll-btn-label font-sinhala-heading" data-i18n="nav.contactUs">Contact us</span>
                <span class="roll-btn-label roll-btn-duplicate font-sinhala-heading" aria-hidden="true" data-i18n="nav.contactUs">Contact us</span>
              </span>
              ${arrowSvg}
            </a>
          </div>

          <div class="footer-grid">
            <div>
              <p class="footer-brand-summary font-sinhala-body" data-i18n="footer.brandSummary">Integrated Support Operations, Managed IT Infrastructure, and Bespoke Software Engineering from Sri Lanka.</p>
            </div>

            <div>
              <div class="footer-col-title font-sinhala-heading" data-i18n="footer.col1Title">Pillar 01 // CX &amp; BPO</div>
              <ul class="footer-links-list font-sinhala-body">
                <li><a href="services.html#pillar-01" data-i18n="footer.col1Links.0">24/7 Inbound Call Centers</a></li>
                <li><a href="services.html#pillar-01" data-i18n="footer.col1Links.1">Outbound Sales &amp; Lead Desks</a></li>
                <li><a href="services.html#pillar-01" data-i18n="footer.col1Links.2">Live Chat &amp; WhatsApp Support</a></li>
                <li><a href="services.html#pillar-01" data-i18n="footer.col1Links.3">Back-Office Data Processing</a></li>
                <li><a href="services.html#pillar-01" data-i18n="footer.col1Links.4">Document Verification Workflows</a></li>
              </ul>
            </div>

            <div>
              <div class="footer-col-title font-sinhala-heading" data-i18n="footer.col2Title">Pillar 02 // Workforce &amp; Fin</div>
              <ul class="footer-links-list font-sinhala-body">
                <li><a href="services.html#pillar-02" data-i18n="footer.col2Links.0">Dedicated Manpower Staffing</a></li>
                <li><a href="services.html#pillar-02" data-i18n="footer.col2Links.1">End-to-End HR Lifecycle</a></li>
                <li><a href="services.html#pillar-02" data-i18n="footer.col2Links.2">Background Employee Screening</a></li>
                <li><a href="services.html#pillar-02" data-i18n="footer.col2Links.3">AP/AR Ledger Management</a></li>
                <li><a href="services.html#pillar-02" data-i18n="footer.col2Links.4">Daily Xero/QuickBooks Books</a></li>
              </ul>
            </div>

            <div>
              <div class="footer-col-title font-sinhala-heading" data-i18n="footer.col3Title">Pillar 03 // IT &amp; Software</div>
              <ul class="footer-links-list font-sinhala-body">
                <li><a href="services.html#pillar-03" data-i18n="footer.col3Links.0">Custom Enterprise Web Portals</a></li>
                <li><a href="services.html#pillar-03" data-i18n="footer.col3Links.1">Native &amp; React Native Mobile</a></li>
                <li><a href="services.html#pillar-03" data-i18n="footer.col3Links.2">AWS, Azure &amp; GCP Cloud DevOps</a></li>
                <li><a href="services.html#pillar-03" data-i18n="footer.col3Links.3">Managed IT Helpdesk (L1–L3)</a></li>
                <li><a href="services.html#pillar-03" data-i18n="footer.col3Links.4">AI-Powered Cloud POS &amp; IoT</a></li>
              </ul>
            </div>

            <div>
              <div class="footer-col-title font-sinhala-heading" data-i18n="footer.col4Title">Company &amp; Delivery</div>
              <ul class="footer-links-list font-sinhala-body">
                <li><a href="about.html" data-i18n="footer.col4Links.0">About Citadel Triad</a></li>
                <li><a href="services.html" data-i18n="footer.col4Links.1">Four Strategic Pillars</a></li>
                <li><a href="industries.html" data-i18n="footer.col4Links.2">15 Industry Verticals</a></li>
                <li><a href="contact.html" data-i18n="footer.col4Links.3">Consultation &amp; Brief Desk</a></li>
                <li><a href="#siteHeader" data-i18n="footer.col4Links.4">Return to Top ↑</a></li>
              </ul>
            </div>
          </div>

          <div class="footer-bottom-bar">
            <div class="font-sinhala-body" data-i18n="footer.copyright">© 2026 Citadel Triad IT, Software &amp; BPO Solutions. Operating 24/7 from Colombo, Sri Lanka.</div>
            <div class="footer-badges font-sinhala-body">
              <span data-i18n="footer.complianceBadges.0">ISO/IEC 27001 Aligned</span>
              <span aria-hidden="true">·</span>
              <span data-i18n="footer.complianceBadges.1">GDPR Compliant</span>
              <span aria-hidden="true">·</span>
              <span data-i18n="footer.complianceBadges.2">Security First</span>
              <button type="button" id="reduceMotionToggle" class="footer-reduce-motion-btn" aria-pressed="false" data-i18n="runtime.reduceMotion">Reduce motion</button>
            </div>
          </div>
        </div>
      </footer>
    `;
  }
}

function initializeMarquees() {
  const tracks = document.querySelectorAll('.marquee-track');
  if (!tracks.length || !('IntersectionObserver' in window)) return;
  const io = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      entry.target.classList.toggle('is-offscreen', !entry.isIntersecting);
    });
  }, { rootMargin: '50px 0px' });
  tracks.forEach((track) => io.observe(track));
}

function initializeReduceMotionToggle() {
  const btn = document.getElementById('reduceMotionToggle');
  if (!btn) return;
  const syncLabel = () => {
    const isLite = document.documentElement.classList.contains('perf-lite');
    btn.setAttribute('aria-pressed', String(isLite));
    const key = isLite ? 'runtime.motionEnabled' : 'runtime.reduceMotion';
    const label = getTranslation(currentLanguage, key) || (isLite ? 'Motion enabled' : 'Reduce motion');
    btn.textContent = label;
    btn.dataset.i18n = key;
  };
  syncLabel();
  btn.addEventListener('click', () => {
    const nextLite = !document.documentElement.classList.contains('perf-lite');
    document.documentElement.classList.toggle('perf-lite', nextLite);
    try {
      localStorage.setItem('citadel-motion', nextLite ? 'off' : 'on');
    } catch (e) {}
    if (nextLite && window.Motion && typeof window.Motion.lock === 'function') {
      window.Motion.lock();
    } else if (!nextLite && window.Motion && typeof window.Motion.unlock === 'function') {
      window.Motion.unlock();
    }
    syncLabel();
  });
}

// Initialize All Listeners on DOM Load with Critical / Deferred Boot Split
window.addEventListener('DOMContentLoaded', () => {
  const resolvedPageId = document.querySelector('meta[name="page-id"]')?.content || getResolvedPageKey() || 'home';
  document.body.dataset.skin = resolvedPageId;

  // Critical path: chrome, theme, language, navigation, hero, marquees
  renderChrome(resolvedPageId);
  applyContactConfig();
  initializeThemeToggle();
  initializeLanguage();
  initializeSmartNavigation();
  highlightCurrentNav();
  initializeHeroBackground();
  initializeHeroFeatures();
  initializeMarquees();
  initializeReduceMotionToggle();
  initPerfHUD();

  // Deferred non-critical initialization
  const runDeferred = () => {
    initializeSolutionsDropdown();
    initializeSolutionCards();
    initializeSmoothScroll();
    initializeIndustries();
    initializeMetricsAnimation();
    initializeContactForm();

    if (typeof Motion !== 'undefined' && typeof Motion.init === 'function') {
      Motion.init(resolvedPageId);
    }
  };

  if ('requestIdleCallback' in window) {
    requestIdleCallback(runDeferred, { timeout: 300 });
  } else {
    setTimeout(runDeferred, 300);
  }
});

// bfcache restore handler
window.addEventListener('pageshow', (event) => {
  if (!event.persisted) return;
  const root = document.documentElement;
  try {
    const savedTheme = localStorage.getItem(THEME_STORAGE_KEY);
    root.dataset.theme = savedTheme === 'dark' ? 'dark' : 'light';
  } catch (e) {}
  try {
    const savedMotion = localStorage.getItem('citadel-motion');
    if (savedMotion === 'off') root.classList.add('perf-lite');
    else if (savedMotion === 'on') root.classList.remove('perf-lite');
  } catch (e) {}
  if (window.Motion && typeof window.Motion.unlock === 'function' && !root.classList.contains('perf-lite')) {
    window.Motion.unlock();
  }
});

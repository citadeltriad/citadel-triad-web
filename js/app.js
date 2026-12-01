/* ------------------------------------------------------------------
 * CONTACT DETAILS — single source of truth. Every page reads from here.
 * ------------------------------------------------------------------ */
window.CITADEL_CONTACT = window.CITADEL_CONTACT || {
  email: 'hello@citadeltriad.com',
  whatsapp: '94762441238',            // international format, digits only
  phone: '+94762441238',              // used for tel: links
  phoneDisplay: '076 244 1238'        // shown on the page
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
  const navItems = document.querySelectorAll('.primary-nav .nav-pill-item, .mobile-nav-panel .mobile-nav-link');

  navItems.forEach(item => {
    const navKey = item.getAttribute('data-nav');
    const href = item.getAttribute('href') || '';
    let isCurrent = false;

    if (navKey === pageKey || (navKey && pageKey.indexOf(navKey + '-') === 0)) {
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
    const isCurrent = pageKey !== 'home' && !href.includes('#') && !href.includes('?') && href.includes(`${pageKey}.html`);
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
/* ------------------------------------------------------------------
 * SITES — each Citadel company has its own site. A page says which
 * site it belongs to with <meta name="site" content="group|it">.
 * Group site: citadeltriad.com (repo root)
 * IT site:    it.citadeltriad.com (repo folder it/)
 * ------------------------------------------------------------------ */
const CITADEL_GROUP_URL = 'https://citadeltriad.com/';

function getSiteConfig() {
  const siteId = document.querySelector('meta[name="site"]')?.content || 'group';
  if (siteId === 'it') {
    return {
      id: 'it',
      brandLabel: 'IT Solutions',
      brandLabelKey: 'chrome.it.brandLabel',
      nav: [
        { key: 'pos', href: 'pos.html', i18n: 'chrome.it.nav.pos', label: 'Citadel POS' },
        { key: 'digital-marketing', href: 'digital-marketing.html', i18n: 'chrome.it.nav.marketing', label: 'Digital Marketing' },
        { key: 'automation', href: 'automation.html', i18n: 'chrome.it.nav.automation', label: 'Automation' },
        { key: 'it-infrastructure', href: 'it-infrastructure.html', i18n: 'chrome.it.nav.infrastructure', label: 'IT Infrastructure' },
        { key: 'industries', href: 'industries.html', i18n: 'chrome.it.nav.industries', label: 'Industries' }
      ],
      crossLink: { href: CITADEL_GROUP_URL, i18n: 'chrome.it.groupLink', label: 'A Citadel Triad company' },
      summaryKey: 'chrome.it.summary',
      summary: 'Citadel IT Solutions is the technology company of the Citadel Triad Group, based in Colombo, Sri Lanka.',
      taglineKey: 'chrome.it.tagline',
      tagline: 'Technology that runs your business.',
      copyrightKey: 'chrome.it.copyright',
      copyright: '© 2026 Citadel IT Solutions, a Citadel Triad company. All rights reserved.',
      footer: [
        { i18n: 'chrome.it.footer.servicesTitle', title: 'Services', links: [
          { href: 'pos.html', i18n: 'chrome.it.nav.pos', label: 'Citadel POS' },
          { href: 'digital-marketing.html', i18n: 'chrome.it.nav.marketing', label: 'Digital Marketing' },
          { href: 'automation.html', i18n: 'chrome.it.nav.automation', label: 'Automation' },
          { href: 'it-infrastructure.html', i18n: 'chrome.it.nav.infrastructure', label: 'IT Infrastructure' }
        ] },
        { i18n: 'chrome.it.footer.companyTitle', title: 'Company', links: [
          { href: 'industries.html', i18n: 'chrome.it.nav.industries', label: 'Industries' },
          { href: 'how-we-work.html', i18n: 'chrome.it.footer.howWeWork', label: 'How we work' },
          { href: 'contact.html', i18n: 'nav.contactUs', label: 'Contact us' }
        ] },
        { i18n: 'chrome.it.footer.groupTitle', title: 'Citadel Triad Group', links: [
          { href: CITADEL_GROUP_URL, i18n: 'chrome.it.footer.groupHome', label: 'Group home' },
          { href: CITADEL_GROUP_URL + 'sectors.html', i18n: 'chrome.it.footer.groupCompanies', label: 'Group sectors' },
          { href: CITADEL_GROUP_URL + 'news.html', i18n: 'chrome.it.footer.groupNews', label: 'Group news' },
          { href: CITADEL_GROUP_URL + 'about.html', i18n: 'chrome.it.footer.groupAbout', label: 'About the group' }
        ] }
      ]
    };
  }
  if (siteId === 'tech') {
    return {
      id: 'tech',
      brandLabel: 'Technologies',
      brandLabelKey: 'chrome.tc.brandLabel',
      nav: [
        { key: 'tc-solutions', href: 'solutions.html', i18n: 'chrome.tc.nav.solutions', label: 'Solutions', children: [
          { href: 'solutions.html#areas', i18n: 'chrome.dd.tc.areas', label: 'Solution areas', di: 'chrome.dd.tc.areasD', desc: 'Cold chain, energy, equipment and security' },
          { href: 'solutions.html#platform', i18n: 'chrome.dd.tc.platform', label: 'Platform', di: 'chrome.dd.tc.platformD', desc: 'Dashboard, alerts and reports' },
          { href: 'index.html#industries', i18n: 'chrome.dd.tc.who', label: 'Who it is for', di: 'chrome.dd.tc.whoD', desc: 'Retail, food, health and operations' }
        ] },
        { key: 'tc-pilot', href: 'pilot-program.html', i18n: 'chrome.tc.nav.pilot', label: 'Pilot Program', children: [
          { href: 'pilot-program.html#how', i18n: 'chrome.dd.tc.how', label: 'How it works', di: 'chrome.dd.tc.howD', desc: 'Four steps from problem to results' },
          { href: 'pilot-program.html#benefits', i18n: 'chrome.dd.tc.benefits', label: 'What partners get', di: 'chrome.dd.tc.benefitsD', desc: 'Early access and a say in the product' },
          { href: 'contact.html?topic=pilot', i18n: 'chrome.dd.tc.apply', label: 'Apply', di: 'chrome.dd.tc.applyD', desc: 'Become a pilot partner' }
        ] },
        { key: 'tc-group', href: 'https://citadeltriad.com/', i18n: 'chrome.tc.nav.group', label: 'Citadel Triad Group', children: [
          { href: 'https://citadeltriad.com/', ext: true, i18n: 'chrome.it.footer.groupHome', label: 'Group home', di: 'chrome.dd.tc.groupD', desc: 'The parent company' },
          { href: 'https://citadeltriad.com/sectors.html', ext: true, i18n: 'chrome.it.footer.groupCompanies', label: 'Group sectors', di: 'chrome.dd.tc.sectorsD', desc: 'All Citadel companies' },
          { href: 'https://citadeltriad.com/news.html', ext: true, i18n: 'chrome.it.footer.groupNews', label: 'Group news', di: 'chrome.dd.tc.newsD', desc: 'Announcements from the group' }
        ] }
      ],
      crossLink: { href: CITADEL_GROUP_URL, i18n: 'chrome.it.groupLink', label: 'A Citadel Triad company' },
      summaryKey: 'chrome.tc.summary',
      summary: 'Citadel Triad Technologies is the IoT and innovation company of the Citadel Triad Group, based in Colombo, Sri Lanka.',
      taglineKey: 'chrome.tc.tagline',
      tagline: 'See it sooner. Act in time.',
      copyrightKey: 'chrome.tc.copyright',
      copyright: '© 2026 Citadel Triad Technologies, a Citadel Triad company. All rights reserved.',
      footer: [
        { i18n: 'chrome.tc.footer.solutionsTitle', title: 'Solutions', links: [
          { href: 'solutions.html', i18n: 'chrome.tc.nav.solutions', label: 'Solutions' },
          { href: 'pilot-program.html', i18n: 'chrome.tc.nav.pilot', label: 'Pilot Program' }
        ] },
        { i18n: 'chrome.tc.footer.companyTitle', title: 'Company', links: [
          { href: 'contact.html', i18n: 'nav.contactUs', label: 'Contact us' }
        ] },
        { i18n: 'chrome.it.footer.groupTitle', title: 'Citadel Triad Group', links: [
          { href: CITADEL_GROUP_URL, i18n: 'chrome.it.footer.groupHome', label: 'Group home' },
          { href: CITADEL_GROUP_URL + 'sectors.html', i18n: 'chrome.it.footer.groupCompanies', label: 'Group sectors' },
          { href: CITADEL_GROUP_URL + 'news.html', i18n: 'chrome.it.footer.groupNews', label: 'Group news' }
        ] }
      ]
    };
  }
  return {
    id: 'group',
    brandLabel: '',
    nav: [
      { key: 'about', href: 'about.html', i18n: 'chrome.group.nav.about', label: 'About Us', children: [
        { href: 'about.html#overview', i18n: 'chrome.dd.about.overview', label: 'Who we are', di: 'chrome.dd.about.overviewD', desc: 'The group and how it works' },
        { href: 'about.html#vision', i18n: 'chrome.dd.about.vision', label: 'Vision and values', di: 'chrome.dd.about.visionD', desc: 'What we work towards and stand for' },
        { href: 'about.html#structure', i18n: 'chrome.dd.about.structure', label: 'Group structure', di: 'chrome.dd.about.structureD', desc: 'The parent company and its companies' },
        { href: 'about.html#journey', i18n: 'chrome.dd.about.journey', label: 'Our journey', di: 'chrome.dd.about.journeyD', desc: 'How the group is growing' }
      ] },
      { key: 'sectors', href: 'sectors.html', i18n: 'chrome.group.nav.sectors', label: 'Sectors', wide: true, children: [
        { href: 'https://it.citadeltriad.com/', ext: true, i18n: 'chrome.dd.sec.it', label: 'Citadel IT Solutions', di: 'chrome.dd.sec.itD', desc: 'Information technology' },
        { href: 'https://technologies.citadeltriad.com/', ext: true, i18n: 'chrome.dd.sec.tech', label: 'Citadel Triad Technologies', di: 'chrome.dd.sec.techD', desc: 'IoT and innovation' },
        { href: null, i18n: 'chrome.dd.sec.re', label: 'Citadel Real Estate', di: 'chrome.dd.sec.reD', desc: 'Real estate, planned' },
        { href: 'sectors.html', i18n: 'chrome.dd.sec.all', label: 'All sectors', di: 'chrome.dd.sec.allD', desc: 'Overview of the group\'s sectors' }
      ] },
      { key: 'investors', href: 'investors.html', i18n: 'chrome.group.nav.investors', label: 'Investors', children: [
        { href: 'investors.html#overview', i18n: 'chrome.dd.inv.overview', label: 'Overview', di: 'chrome.dd.inv.overviewD', desc: 'The group at a glance' },
        { href: 'investors.html#approach', i18n: 'chrome.dd.inv.approach', label: 'Our approach', di: 'chrome.dd.inv.approachD', desc: 'How the group grows' },
        { href: 'investors.html#opportunities', i18n: 'chrome.dd.inv.opp', label: 'Opportunities', di: 'chrome.dd.inv.oppD', desc: 'Ways to work with the group' },
        { href: 'contact.html?topic=investor', i18n: 'chrome.dd.inv.contact', label: 'Investor contact', di: 'chrome.dd.inv.contactD', desc: 'Discuss an investment or partnership' }
      ] },
      { key: 'news', href: 'news.html', i18n: 'chrome.group.nav.news', label: 'News' },
      { key: 'blog', href: 'blog.html', i18n: 'chrome.group.nav.blog', label: 'Blog' }
    ],
    crossLink: null,
    summaryKey: 'chrome.group.summary',
    summary: 'Citadel Triad is a Sri Lankan group of companies, headquartered in Colombo.',
    taglineKey: 'chrome.group.tagline',
    tagline: 'Specialist companies. One trusted group.',
    copyrightKey: 'chrome.group.copyright',
    copyright: '© 2026 Citadel Triad. All rights reserved. Colombo, Sri Lanka.',
    footer: [
      { i18n: 'chrome.group.footer.companiesTitle', title: 'Our sectors', links: [
        { href: 'https://it.citadeltriad.com/', i18n: 'chrome.group.footer.it', label: 'Citadel IT Solutions' },
        { href: 'https://technologies.citadeltriad.com/', i18n: 'chrome.group.footer.tech', label: 'Citadel Triad Technologies' },
        { href: null, i18n: 'chrome.group.footer.realEstate', label: 'Citadel Real Estate (planned)' }
      ] },
      { i18n: 'chrome.group.footer.groupTitle', title: 'The group', links: [
        { href: 'about.html', i18n: 'chrome.group.nav.about', label: 'About Us' },
        { href: 'sectors.html', i18n: 'chrome.group.nav.sectors', label: 'Sectors' },
        { href: 'investors.html', i18n: 'chrome.group.nav.investors', label: 'Investors' },
        { href: 'news.html', i18n: 'chrome.group.nav.news', label: 'News' },
        { href: 'blog.html', i18n: 'chrome.group.nav.blog', label: 'Blog' },
        { href: 'contact.html', i18n: 'nav.contactUs', label: 'Contact us' }
      ] }
    ]
  };
}

const NAV_CHEVRON = '<svg class="nav-dd-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>';
const NAV_EXT = '<svg class="nav-dd-ext" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>';

function navChildHtml(c, cls) {
  const body = `<span class="nav-dd-title" data-i18n="${c.i18n}">${c.label}</span>${c.di ? `<span class="nav-dd-desc font-sinhala-body" data-i18n="${c.di}">${c.desc}</span>` : ''}`;
  if (!c.href) return `<span class="${cls} is-muted">${body}</span>`;
  return `<a class="${cls}" href="${c.href}"${c.ext ? ' target="_blank" rel="noopener"' : ''}>${body}${c.ext ? NAV_EXT : ''}</a>`;
}

function desktopNavItemHtml(item) {
  if (!item.children) {
    return `<a href="${item.href}" data-nav="${item.key}" class="nav-pill-item font-sinhala-heading"><span data-i18n="${item.i18n}">${item.label}</span></a>`;
  }
  return `<div class="nav-dd${item.wide ? ' nav-dd-wide' : ''}" data-nav-dd>
    <button type="button" class="nav-pill-item nav-dd-trigger font-sinhala-heading" data-nav="${item.key}" aria-expanded="false" aria-controls="navdd-${item.key}"><span data-i18n="${item.i18n}">${item.label}</span>${NAV_CHEVRON}</button>
    <div class="nav-dd-panel" id="navdd-${item.key}">
      <div class="nav-dd-list font-sinhala-heading">${item.children.map(c => navChildHtml(c, 'nav-dd-link')).join('')}</div>
    </div>
  </div>`;
}

function mobileNavItemHtml(item) {
  if (!item.children) {
    return `<a href="${item.href}" data-nav="${item.key}" data-i18n="${item.i18n}" class="mobile-nav-link font-sinhala-heading">${item.label}</a>`;
  }
  return `<details class="mobile-nav-group">
    <summary class="mobile-nav-link mobile-nav-summary font-sinhala-heading" data-nav="${item.key}"><span data-i18n="${item.i18n}">${item.label}</span>${NAV_CHEVRON}</summary>
    <div class="mobile-nav-sublinks">${item.children.map(c => navChildHtml(c, 'mobile-nav-sublink')).join('')}</div>
  </details>`;
}

function initializeNavMenus() {
  const menus = [...document.querySelectorAll('[data-nav-dd]')];
  if (!menus.length) return;
  const setOpen = (dd, open) => {
    dd.classList.toggle('is-open', open);
    dd.querySelector('.nav-dd-trigger')?.setAttribute('aria-expanded', String(open));
  };
  const closeAll = (except) => menus.forEach(m => { if (m !== except) setOpen(m, false); });
  menus.forEach(dd => {
    const trigger = dd.querySelector('.nav-dd-trigger');
    let timer;
    dd.addEventListener('pointerenter', (e) => { if (e.pointerType !== 'mouse') return; clearTimeout(timer); closeAll(dd); setOpen(dd, true); });
    dd.addEventListener('pointerleave', (e) => { if (e.pointerType !== 'mouse') return; timer = setTimeout(() => setOpen(dd, false), 160); });
    trigger.addEventListener('click', () => { const open = !dd.classList.contains('is-open'); closeAll(dd); setOpen(dd, open); });
    trigger.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowDown') { e.preventDefault(); closeAll(dd); setOpen(dd, true); dd.querySelector('.nav-dd-link[href]')?.focus(); }
    });
    dd.addEventListener('keydown', (e) => {
      const links = [...dd.querySelectorAll('.nav-dd-link[href]')];
      const i = links.indexOf(document.activeElement);
      if (e.key === 'Escape') { setOpen(dd, false); trigger.focus(); }
      else if (e.key === 'ArrowDown' && i > -1) { e.preventDefault(); links[(i + 1) % links.length].focus(); }
      else if (e.key === 'ArrowUp' && i > -1) { e.preventDefault(); (i === 0 ? trigger : links[i - 1]).focus(); }
    });
    dd.addEventListener('focusout', (e) => { if (!dd.contains(e.relatedTarget)) setOpen(dd, false); });
  });
  document.addEventListener('click', (e) => { if (!e.target.closest('[data-nav-dd]')) closeAll(); });
}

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

  const site = getSiteConfig();
  // Lets css/site.css give the header extra room on phones for sites that show
  // a company label beside the logo (Citadel Triad | IT Solutions).
  document.documentElement.classList.toggle('has-brand-label', Boolean(site.brandLabel));
  const logo = site.logo || { blue: 'assets/images/logo-citadel-blue.png', white: 'assets/images/logo-citadel-white.png', alt: 'Citadel Triad', w: 4093, h: 770 };
  const brandLogoHtml = () => `
  <img class="brand-logo brand-logo-hrz brand-logo-blue${site.logo ? ' brand-logo-company' : ''}" src="${logo.blue}" alt="${logo.alt}" width="${logo.w}" height="${logo.h}" decoding="async">
  <img class="brand-logo brand-logo-hrz brand-logo-white${site.logo ? ' brand-logo-company' : ''}" src="${logo.white}" alt="${logo.alt}" width="${logo.w}" height="${logo.h}" decoding="async">${site.brandLabel ? `<span class="brand-company-label" data-i18n="${site.brandLabelKey}">${site.brandLabel}</span>` : ''}`;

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
              ${site.nav.map(desktopNavItemHtml).join('')}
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
          ${site.nav.map(mobileNavItemHtml).join('')}
          ${site.crossLink ? `<a href="${site.crossLink.href}" class="mobile-nav-sublink font-sinhala-heading" data-i18n="${site.crossLink.i18n}">${site.crossLink.label}</a>` : ''}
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

        <div class="footer-main-container">
          <div class="footer-cta-row">
            <span class="footer-tagline font-sinhala-heading" data-i18n="${site.taglineKey}">${site.tagline}</span>
            <a href="contact.html" class="roll-btn roll-btn-light">
              <span class="roll-btn-inner">
                <span class="roll-btn-label font-sinhala-heading" data-i18n="nav.contactUs">Contact us</span>
                <span class="roll-btn-label roll-btn-duplicate font-sinhala-heading" aria-hidden="true" data-i18n="nav.contactUs">Contact us</span>
              </span>
              ${arrowSvg}
            </a>
          </div>

          <div class="footer-grid footer-grid-site">
            <div>
              <p class="footer-brand-summary font-sinhala-body" data-i18n="${site.summaryKey}">${site.summary}</p>
            </div>
            ${site.footer.map(col => `
            <div>
              <div class="footer-col-title font-sinhala-heading" data-i18n="${col.i18n}">${col.title}</div>
              <ul class="footer-links-list font-sinhala-body">
                ${col.links.map(l => l.href
                  ? `<li><a href="${l.href}" data-i18n="${l.i18n}">${l.label}</a></li>`
                  : `<li><span class="footer-link-muted" data-i18n="${l.i18n}">${l.label}</span></li>`).join('')}
              </ul>
            </div>`).join('')}
          </div>

          <div class="footer-bottom-bar">
            <div class="font-sinhala-body" data-i18n="${site.copyrightKey}">${site.copyright}</div>
            <div class="footer-badges font-sinhala-body">
              ${site.crossLink ? `<a href="${site.crossLink.href}" class="footer-cross-link" data-i18n="${site.crossLink.i18n}">${site.crossLink.label}</a>` : ''}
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
  initializeNavMenus();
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

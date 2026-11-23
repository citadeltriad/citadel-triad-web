const THEME_STORAGE_KEY = 'citadel-theme';
const LANGUAGE_STORAGE_KEY = 'citadel-lang';
const pageId = document.querySelector('meta[name="page-id"]')?.content || 'home';

const EXACT_SITE_TRANSLATIONS = window.EXACT_SITE_TRANSLATIONS;

EXACT_SITE_TRANSLATIONS.en.runtime = {
  pageTitle: 'Citadel Triad — Support Operations, Managed IT & Custom Software',
  navLabel: 'Primary navigation',
  languageGroupLabel: 'Language',
  brandHomeLabel: 'Citadel Triad home',
  mobileMenuOpen: 'Open navigation menu',
  mobileMenuClose: 'Close navigation menu',
  cyclePillarsTitle: 'Click to cycle Citadel Triad pillars',
  trustStripLabel: 'Operational standards and capabilities',
  industrySearchPlaceholder: 'Search 15 industries (e.g. FinTech, Healthcare, Retail)...',
  noIndustryResults: 'No matching industry vertical found. Try searching "Finance", "Healthcare", or "Retail".',
  inquiryMessage: 'Interested in Citadel Triad operational pods for the {sector} industry.',
  formFeedback: 'Consultation brief ready for {company} ({country})',
  previewHeading: 'Consultation Brief Generated',
  copyBrief: 'Copy Brief',
  copiedBrief: '✓ Copied',
  openInWhatsApp: 'Open in WhatsApp',
  solutionCapabilityLabels: [
    'Customer experience capabilities',
    'Workforce and finance capabilities',
    'Managed IT capabilities',
    'Software and automation capabilities'
  ],
  solutionDiscussLabels: [
    'Discuss Customer Ops and 24/7 BPO',
    'Discuss Workforce and Finance Ops',
    'Discuss Managed IT and Cloud Infrastructure',
    'Discuss Custom Software and Automation'
  ],
  metrics: {
    m1BadgeAccessible: 'Metric 01',
    m2BadgeAccessible: 'Metric 02',
    m3BadgeAccessible: 'Metric 03',
    m4BadgeAccessible: 'Metric 04',
    m2ValueAccessible: '3 Pillars',
    m3ValueAccessible: '99.8%',
    m4ValueAccessible: 'Zero-Trust'
  },
  brief: {
    greeting: 'Hello Citadel Triad,',
    introduction: 'I am {name} from {company} ({country}).',
    emailLabel: 'Email:',
    requirementLabel: 'Requirement:',
    scopeLabel: 'Scope Notes:',
    closing: 'We would like to schedule an introductory consultation call.'
  }
};

EXACT_SITE_TRANSLATIONS.si.runtime = {
  pageTitle: 'Citadel Triad — සහාය මෙහෙයුම්, කළමනාකරණය කළ IT සහ මෘදුකාංග',
  navLabel: 'ප්‍රධාන සංචාලනය',
  languageGroupLabel: 'භාෂාව',
  brandHomeLabel: 'Citadel Triad මුල් පිටුව',
  mobileMenuOpen: 'සංචාලන මෙනුව විවෘත කරන්න',
  mobileMenuClose: 'සංචාලන මෙනුව වසන්න',
  cyclePillarsTitle: 'Citadel Triad අංශ අතර මාරු වීමට ක්ලික් කරන්න',
  trustStripLabel: 'මෙහෙයුම් ප්‍රමිති සහ හැකියාවන්',
  industrySearchPlaceholder: 'ක්ෂේත්‍ර 15ක් සොයන්න (උදා: මූල්‍ය, සෞඛ්‍ය සේවා, සිල්ලර වෙළඳාම)...',
  noIndustryResults: 'ගැළපෙන ක්ෂේත්‍රයක් හමු නොවීය. "මූල්‍ය", "සෞඛ්‍ය සේවා" හෝ "සිල්ලර වෙළඳාම" සොයන්න.',
  inquiryMessage: 'මෙම ක්ෂේත්‍රය සඳහා Citadel Triad මෙහෙයුම් කණ්ඩායම් පිළිබඳ උනන්දුවක් ඇත: {sector}.',
  formFeedback: '{company} ({country}) සඳහා උපදේශන සාරාංශය සූදානම්.',
  previewHeading: 'උපදේශන සාරාංශය සකස් කර ඇත',
  copyBrief: 'සාරාංශය පිටපත් කරන්න',
  copiedBrief: '✓ පිටපත් කරන ලදී',
  openInWhatsApp: 'WhatsApp තුළ විවෘත කරන්න',
  solutionCapabilityLabels: [
    'පාරිභෝගික අත්දැකීම් හැකියාවන්',
    'කාර්ය මණ්ඩල සහ මූල්‍ය හැකියාවන්',
    'කළමනාකරණය කළ IT හැකියාවන්',
    'මෘදුකාංග සහ ස්වයංක්‍රීයකරණ හැකියාවන්'
  ],
  solutionDiscussLabels: [
    'පාරිභෝගික මෙහෙයුම් සහ 24/7 BPO පිළිබඳ විමසන්න',
    'කාර්ය මණ්ඩල සහ මූල්‍ය මෙහෙයුම් පිළිබඳ විමසන්න',
    'කළමනාකරණය කළ IT සහ Cloud යටිතල පහසුකම් පිළිබඳ විමසන්න',
    'අභිරුචි මෘදුකාංග සහ ස්වයංක්‍රීයකරණය පිළිබඳ විමසන්න'
  ],
  metrics: {
    m1BadgeAccessible: 'මිනුම 01',
    m2BadgeAccessible: 'මිනුම 02',
    m3BadgeAccessible: 'මිනුම 03',
    m4BadgeAccessible: 'මිනුම 04',
    m2ValueAccessible: '3 ප්‍රධාන අංශ',
    m3ValueAccessible: '99.8%',
    m4ValueAccessible: 'පූර්ණ-ආරක්ෂිත'
  },
  brief: {
    greeting: 'ආයුබෝවන් Citadel Triad,',
    introduction: 'මම {name}, {company} ({country}) වෙතින්.',
    emailLabel: 'විද්‍යුත් තැපෑල:',
    requirementLabel: 'අවශ්‍යතාවය:',
    scopeLabel: 'විෂය පථ සටහන්:',
    closing: 'හඳුන්වාදීමේ උපදේශන ඇමතුමක් සැලසුම් කිරීමට අපි කැමැත්තෙමු.'
  }
};

EXACT_SITE_TRANSLATIONS.en.hero.pillarContent = {
  all: {
    verb: EXACT_SITE_TRANSLATIONS.en.hero.headlineLine3,
    cta: EXACT_SITE_TRANSLATIONS.en.hero.exploreCta,
    desc: EXACT_SITE_TRANSLATIONS.en.hero.subheadline
  },
  support: {
    verb: 'to Support 24/7.',
    cta: 'Build Your Support Pod',
    desc: '24/7 Inbound, Outbound, and Non-Voice customer experience paired with structured Back-Office, HR, and Financial Accounting teams operating from Sri Lanka.'
  },
  workforce: {
    verb: 'to Staff & Scale.',
    cta: 'Scope Workforce Pod',
    desc: 'Dedicated manpower outsourcing, certified payroll specialists, UK-accredited CIMA/ACCA bookkeepers, and employee background verification workflows.'
  },
  software: {
    verb: 'to Engineer & Secure.',
    cta: 'Scope Custom Software',
    desc: 'Bespoke enterprise web and mobile applications, cloud migration (AWS/Azure/GCP), IoT hardware integration, AI-powered POS systems, and zero-trust SecOps.'
  }
};

EXACT_SITE_TRANSLATIONS.si.hero.pillarContent = {
  all: {
    verb: EXACT_SITE_TRANSLATIONS.si.hero.headlineLine3,
    cta: EXACT_SITE_TRANSLATIONS.si.hero.exploreCta,
    desc: EXACT_SITE_TRANSLATIONS.si.hero.subheadline
  },
  support: {
    verb: '24/7 සහාය සඳහා.',
    cta: 'ඔබේ සහාය කණ්ඩායම ගොඩනඟන්න',
    desc: 'ශ්‍රී ලංකාවේ සිට ක්‍රියාත්මක වන 24/7 පැමිණෙන සහ පිටතට යන පාරිභෝගික ඇමතුම්, ඩිජිටල් සහාය, පසු කාර්යාල, මානව සම්පත් සහ මූල්‍ය ගිණුම්කරණ සේවා.'
  },
  workforce: {
    verb: 'කාර්ය මණ්ඩලය හා ව්‍යාප්තිය සඳහා.',
    cta: 'ඔබේ කණ්ඩායම ව්‍යාප්ත කරන්න',
    desc: 'විශේෂිත කාර්ය මණ්ඩල බඳවාගැනීම, සහතිකලත් වැටුප් ගෙවීම් විශේෂඥයන්, CIMA/ACCA ගණකාධිකාරීවරුන් සහ සේවක පසුබිම් පරීක්ෂණ සේවා.'
  },
  software: {
    verb: 'ඉංජිනේරුකරණය සහ ආරක්ෂාව සඳහා.',
    cta: 'අභිරුචි මෘදුකාංග සැලසුම් කරන්න',
    desc: 'ව්‍යාපාරික වෙබ් හා ජංගම යෙදුම්, cloud migration, IoT ඒකාබද්ධ කිරීම, AI-සහාය POS පද්ධති සහ zero-trust ආරක්ෂක මෙහෙයුම්.'
  }
};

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

// Smooth Scrolling Helper
function scrollToSection(sectionId) {
  const el = document.getElementById(sectionId);
  if (el) {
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
    const prefix = metrics.m1Badge.replace(/\s+01$/, '');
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
      themeColorMeta.content = theme === 'light' ? '#EEF2F6' : '#05070A';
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
  };

  applyTheme(root.dataset.theme === 'light' ? 'light' : 'dark');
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
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let node;

  while ((node = walker.nextNode())) {
    const parent = node.parentElement;
    if (!parent || parent.closest('script, style, svg, [data-count-value]')) continue;

    if (!originalTextNodeValues.has(node)) {
      originalTextNodeValues.set(node, node.nodeValue);
    }

    const original = originalTextNodeValues.get(node);
    const match = original.match(/^(\s*)([\s\S]*?)(\s*)$/);
    const englishText = match[2];
    if (!englishText) continue;

    const translationKey = parent.closest('[data-i18n]')?.dataset.i18n;
    const keyedTranslation = translationKey ? getTranslation(language, translationKey) : null;
    const translatedText = language === 'en'
      ? (typeof keyedTranslation === 'string' ? keyedTranslation : englishText)
      : (typeof keyedTranslation === 'string' ? keyedTranslation : ENGLISH_TO_SINHALA.get(englishText));

    if (typeof translatedText === 'string') {
      node.nodeValue = `${match[1]}${translatedText}${match[3]}`;
    }
  }

  // Explicitly hydrate all select options with data-i18n
  document.querySelectorAll('option[data-i18n]').forEach(opt => {
    const key = opt.dataset.i18n;
    const translation = getTranslation(language, key);
    if (typeof translation === 'string') {
      opt.textContent = translation;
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
        ? original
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
      setPillar(currentPillarKey);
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

    // Dispatch "langchange" CustomEvent after updating DOM text so Motion re-splits headings and recalculates ScrollTrigger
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

  let lastScrollY = window.scrollY;
  window.addEventListener('scroll', () => {
    const currentScrollY = window.scrollY;
    const scrollDelta = currentScrollY - lastScrollY;
    const mobileMenuOpen = mobileNavToggle?.getAttribute('aria-expanded') === 'true';

    if (mobileMenuOpen || currentScrollY <= 50) {
      header.classList.remove('is-nav-hidden');
      lastScrollY = currentScrollY;
    } else if (scrollDelta > 8) {
      header.classList.add('is-nav-hidden');
      lastScrollY = currentScrollY;
    } else if (scrollDelta < -8) {
      header.classList.remove('is-nav-hidden');
      lastScrollY = currentScrollY;
    }
  }, { passive: true });

  function closeMobileNavigation(restoreFocus = true) {
    if (!mobileNavToggle || !mobileNavPanel) return;
    mobileNavToggle.setAttribute('aria-expanded', 'false');
    mobileNavToggle.setAttribute('aria-label', EXACT_SITE_TRANSLATIONS[currentLanguage].runtime.mobileMenuOpen);
    mobileNavPanel.hidden = true;
    document.body.style.overflow = '';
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
      if (willOpen) {
        header.classList.remove('is-nav-hidden');
        document.body.style.overflow = 'hidden';
        setTimeout(() => {
          (document.getElementById('mobileNavCloseBtn') || mobileNavPanel.querySelector('a'))?.focus();
        }, 50);
      } else {
        document.body.style.overflow = '';
      }
    });

    const mobileNavCloseBtn = document.getElementById('mobileNavCloseBtn');
    if (mobileNavCloseBtn) {
      mobileNavCloseBtn.addEventListener('click', () => closeMobileNavigation(true));
    }

    mobileNavPanel.querySelectorAll('a').forEach(link => {
      link.addEventListener('click', () => closeMobileNavigation(false));
    });

    document.addEventListener('click', (e) => {
      if (!mobileNavPanel.contains(e.target) && !mobileNavToggle.contains(e.target)) {
        closeMobileNavigation(false);
      }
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
  const solutionSubpages = ['services', 'bpo', 'it-solutions', 'software', 'pos'];
  const navItems = document.querySelectorAll('.primary-nav .nav-pill-item, .mobile-nav-panel .mobile-nav-link');

  navItems.forEach(item => {
    const navKey = item.getAttribute('data-nav');
    const href = item.getAttribute('href') || '';
    let isCurrent = false;

    if (navKey === pageKey) {
      isCurrent = true;
    } else if (navKey === 'services' && solutionSubpages.includes(pageKey)) {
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

  // Also highlight any matching dropdown items or mobile sublinks
  document.querySelectorAll('.nav-dropdown-item, .mobile-nav-sublink').forEach(item => {
    const href = item.getAttribute('href') || '';
    const isCurrent = href.includes(`${pageKey}.html`);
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

  if (caret) {
    caret.addEventListener('click', (e) => {
      e.preventDefault();
      e.stopPropagation();
      const nextOpen = !dropdown.classList.contains('is-open');
      updateState(nextOpen);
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
          target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
      }
    });
  });
}

function initializeHeroBackground() {
  const frame = document.getElementById('heroBackgroundFrame');
  const images = [
    document.getElementById('heroBackgroundDarkImage'),
    document.getElementById('heroBackgroundLightImage')
  ].filter(image => Boolean(image) && (typeof HTMLImageElement === 'undefined' || image instanceof HTMLImageElement));

  if (!frame || images.length !== 2) return;

  let pendingImages = images.length;
  const markImageSettled = () => {
    pendingImages -= 1;
    if (pendingImages === 0) frame.classList.add('is-loaded');
  };

  images.forEach(image => {
    let settled = false;
    const settle = () => {
      if (settled) return;
      settled = true;
      markImageSettled();
    };

    image.addEventListener('load', settle, { once: true });
    image.addEventListener('error', () => {
      console.error('Unable to load a Citadel Triad hero background image.', image.src);
      settle();
    }, { once: true });

    if (image.complete) {
      if (image.naturalWidth > 0) {
        settle();
      } else {
        console.error('Unable to load a Citadel Triad hero background image.', image.src);
        settle();
      }
    }
  });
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
    grid.innerHTML = `<div class="col-span-full text-xs text-slate-500 py-6">${EXACT_SITE_TRANSLATIONS[currentLanguage].runtime.noIndustryResults}</div>`;
    return;
  }

  grid.innerHTML = filtered.map(ind => `
    <div class="bg-[#0F172A] p-4 sm:p-5 rounded-xl border border-slate-800 hover:border-[#2563EB]/60 transition flex flex-col justify-between group">
      <div>
        <div class="font-mono-tech text-[10.5px] text-[#2563EB]">${ind.badge}</div>
        <h4 class="font-display text-base font-medium text-white mt-1 font-sinhala-heading">${ind.title}</h4>
        <p class="text-xs text-slate-400 mt-2 leading-relaxed font-sinhala-body">${ind.desc}</p>
      </div>
      <button type="button" data-industry-index="${ind.index}" class="industry-inquire-btn mt-4 pt-3 border-t border-slate-800 text-left text-[11px] font-mono-tech text-slate-400 hover:text-[#3B82F6] flex items-center justify-between transition">
        <span>${EXACT_SITE_TRANSLATIONS[currentLanguage].industriesSection.requestPodCta}</span>
      </button>
    </div>
  `).join('');

  document.querySelectorAll('.industry-inquire-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const sectorIndex = Number(btn.getAttribute('data-industry-index'));
      const sector = industries[sectorIndex]?.title || englishIndustries[sectorIndex]?.title;
      const msg = document.getElementById('formMessage');
      if (msg && sector) {
        msg.value = EXACT_SITE_TRANSLATIONS[currentLanguage].runtime.inquiryMessage.replace('{sector}', sector);
        scrollToSection('section-contact');
      } else if (sector) {
        window.location.href = `contact.html?sector=${encodeURIComponent(sector)}`;
      }
    });
  });
}

function initializeIndustries() {
  const grid = document.getElementById('industriesGrid');
  if (!grid) return;

  renderIndustries('');

  const industrySearch = document.getElementById('industrySearchInput');
  if (industrySearch) {
    industrySearch.addEventListener('input', (e) => {
      renderIndustries(e.target.value);
    });
  }
}

// Pillar Switcher Logic in Hero
function setPillar(pillarKey) {
  currentPillarKey = Object.prototype.hasOwnProperty.call(EXACT_SITE_TRANSLATIONS.en.hero.pillarContent, pillarKey) ? pillarKey : 'all';
  const data = EXACT_SITE_TRANSLATIONS[currentLanguage].hero.pillarContent[currentPillarKey];
  const actionEl = document.getElementById('heroActionPhrase');
  const ctaEl = document.getElementById('heroCtaLabel');
  const descEl = document.getElementById('heroDescription');
  if (actionEl) actionEl.textContent = data.verb;
  if (ctaEl) ctaEl.textContent = data.cta;
  if (descEl) descEl.textContent = data.desc;

  document.querySelectorAll('.pillar-chip').forEach(chip => {
    const isMatch = chip.getAttribute('data-pillar') === currentPillarKey;
    chip.className = isMatch
      ? 'pillar-chip active px-2.5 py-1 rounded-full text-[11.5px] font-medium bg-[#2563EB] text-white transition font-sinhala-heading'
      : 'pillar-chip px-2.5 py-1 rounded-full text-[11.5px] font-medium bg-white/[0.05] hover:bg-white/[0.1] text-slate-300 transition font-sinhala-heading';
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
  if (whatsappLink) whatsappLink.href = `https://wa.me/94770000000?text=${encodeURIComponent(briefText)}`;
  if (emailButton) {
    const subject = encodeURIComponent(`Consultation Brief: ${data.company || 'New Inquiry'} (${selectedService})`);
    emailButton.href = `mailto:hello@citadeltriad.com?subject=${subject}&body=${encodeURIComponent(briefText)}`;
  }
  if (copyButton) copyButton.textContent = isBriefCopied ? translation.runtime.copiedBrief : translation.runtime.copyBrief;
}

function initializeHeroFeatures() {
  const heroCanvas = document.getElementById('hero');
  if (!heroCanvas) return;

  // Hero Explore Button
  const heroExplore = document.getElementById('heroExploreBtn');
  if (heroExplore && heroExplore.tagName === 'BUTTON') {
    heroExplore.addEventListener('click', () => {
      window.location.href = 'services.html';
    });
  }

  // Triad Icon cycling
  const triadIcon = document.getElementById('triadIconBtn');
  if (triadIcon) {
    triadIcon.addEventListener('click', () => {
      currentPillarIndex = (currentPillarIndex + 1) % pillarOrder.length;
      setPillar(pillarOrder[currentPillarIndex]);
    });
  }

  // Pillar Chips in Hero
  document.querySelectorAll('.pillar-chip').forEach(chip => {
    chip.addEventListener('click', () => {
      const key = chip.getAttribute('data-pillar');
      currentPillarIndex = pillarOrder.indexOf(key);
      setPillar(key);
    });
  });

  const motionPreference = window.matchMedia('(prefers-reduced-motion: reduce)');
  if (heroCanvas.parentElement) {
    const pointerHost = heroCanvas.parentElement;
    let targetX = -500;
    let targetY = -500;
    let currentX = -500;
    let currentY = -500;
    let targetPanX = 0;
    let targetPanY = 0;
    let currentPanX = 0;
    let currentPanY = 0;
    let spotlightFrame = 0;

    const applySpotlightPosition = () => {
      heroCanvas.style.setProperty('--mouse-x', `${currentX.toFixed(1)}px`);
      heroCanvas.style.setProperty('--mouse-y', `${currentY.toFixed(1)}px`);
      heroCanvas.style.setProperty('--background-pan-x', `${currentPanX.toFixed(2)}px`);
      heroCanvas.style.setProperty('--background-pan-y', `${currentPanY.toFixed(2)}px`);
    };

    const animateSpotlight = () => {
      currentX += (targetX - currentX) * 0.15;
      currentY += (targetY - currentY) * 0.15;
      currentPanX += (targetPanX - currentPanX) * 0.15;
      currentPanY += (targetPanY - currentPanY) * 0.15;

      if (
        Math.abs(targetX - currentX) < 0.1 &&
        Math.abs(targetY - currentY) < 0.1 &&
        Math.abs(targetPanX - currentPanX) < 0.01 &&
        Math.abs(targetPanY - currentPanY) < 0.01
      ) {
        currentX = targetX;
        currentY = targetY;
        currentPanX = targetPanX;
        currentPanY = targetPanY;
        applySpotlightPosition();
        spotlightFrame = 0;
        return;
      }

      applySpotlightPosition();
      spotlightFrame = requestAnimationFrame(animateSpotlight);
    };

    const scheduleSpotlight = () => {
      if (!spotlightFrame) spotlightFrame = requestAnimationFrame(animateSpotlight);
    };

    pointerHost.addEventListener('mousemove', (e) => {
      const target = e.target instanceof Element ? e.target : null;
      const overCanvas = target && target.closest('#hero');
      if (!overCanvas) {
        heroCanvas.style.setProperty('--spotlight-opacity', '0');
        targetPanX = 0;
        targetPanY = 0;
        if (motionPreference.matches) {
          currentPanX = 0;
          currentPanY = 0;
          applySpotlightPosition();
        } else {
          scheduleSpotlight();
        }
        return;
      }

      const rect = heroCanvas.getBoundingClientRect();
      targetX = e.clientX - rect.left;
      targetY = e.clientY - rect.top;
      targetPanX = Math.max(-4, Math.min(4, (targetX / rect.width - 0.5) * 8));
      targetPanY = Math.max(-4, Math.min(4, (targetY / rect.height - 0.5) * 8));
      heroCanvas.style.setProperty('--spotlight-opacity', '1');

      if (motionPreference.matches) {
        currentX = targetX;
        currentY = targetY;
        currentPanX = targetPanX;
        currentPanY = targetPanY;
        applySpotlightPosition();
      } else {
        scheduleSpotlight();
      }
    }, { passive: true });

    pointerHost.addEventListener('mouseleave', () => {
      heroCanvas.style.setProperty('--spotlight-opacity', '0');
      targetPanX = 0;
      targetPanY = 0;
      if (motionPreference.matches) {
        currentPanX = 0;
        currentPanY = 0;
        applySpotlightPosition();
      } else {
        scheduleSpotlight();
      }
    }, { passive: true });
  }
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
 * Shared Chrome Mount Controller (Phase 2)
 * Renders the shared modern header (with mega-menu, roll CTA, mobile overlay)
 * and footer (with Citadel scaleX(-1) background, "Let's build" marquee, links)
 * into #siteHeaderMount and #siteFooterMount.
 */
function renderChrome(pageId) {
  let headerMount = document.getElementById('siteHeaderMount');
  let footerMount = document.getElementById('siteFooterMount');

  // Progressive enhancement: if a page still contains static header or footer,
  // replace them with mount points so all 10 pages get consistent chrome immediately.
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

  if (headerMount) {
    headerMount.classList.add('chrome-header-mount');
    headerMount.innerHTML = `
      <header class="site-header" id="siteHeader">
        <div class="nav-capsule">
          <!-- Brand Link -->
          <a href="index.html" id="brandHomeBtn" class="brand-dock" aria-label="Citadel Triad home" data-i18n-aria-label="runtime.brandHomeLabel">
            <span class="brand-mark" aria-hidden="true">
              <svg viewBox="0 0 32 32" fill="none">
                <path d="M16 2.5 28 9.2 16 15.8 4 9.2 16 2.5Z" fill="#F8FAFC"/>
                <path d="m4 12.5 12 6.7 12-6.7v10L16 29 4 22.5v-10Z" fill="#2563EB"/>
                <path d="M11 16.4v-3.1l5-2.8 5 2.8v3.1l-5 2.8-5-2.8Z" fill="#0B111E" fill-opacity=".72"/>
              </svg>
            </span>
            <span class="brand-wordmark">CITADEL<span>TRIAD</span></span>
          </a>

          <!-- Primary Desktop Nav with Mega Menu -->
          <nav class="primary-nav" aria-label="Primary navigation" data-i18n-aria-label="runtime.navLabel">
            <div class="primary-nav-links">
              <!-- Solutions Mega Dropdown -->
              <div class="nav-dropdown">
                <a href="services.html" data-nav="services" id="navSolutionsTrigger" class="nav-pill-item nav-dropdown-trigger font-sinhala-heading" aria-haspopup="true" aria-expanded="false" aria-controls="solutionsMegaMenu">
                  <span data-i18n="nav.solutions">Solutions</span>
                  <svg class="nav-dropdown-caret" viewBox="0 0 10 6" fill="none" aria-hidden="true">
                    <path d="M1 1L5 5L9 1" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                  </svg>
                </a>
                <!-- Mega Menu Dropdown -->
                <div class="nav-mega-menu" id="solutionsMegaMenu" role="menu" aria-label="Solutions Divisions" aria-hidden="true">
                  <!-- 4 Divisions Grid -->
                  <div class="mega-grid">
                    <a href="bpo.html" class="mega-item" role="menuitem">
                      <span class="mega-item-num">01</span>
                      <div>
                        <div class="mega-item-title font-sinhala-heading" data-i18n="nav.divisions.bpo">Customer Ops &amp; 24/7 BPO</div>
                        <div class="mega-item-desc font-sinhala-body" data-i18n="nav.divisions.bpoDesc">Inbound, Outbound &amp; Back-Office Ops</div>
                      </div>
                    </a>
                    <a href="it-solutions.html" class="mega-item" role="menuitem">
                      <span class="mega-item-num">02</span>
                      <div>
                        <div class="mega-item-title font-sinhala-heading" data-i18n="nav.divisions.it">Managed IT &amp; SecOps</div>
                        <div class="mega-item-desc font-sinhala-body" data-i18n="nav.divisions.itDesc">L1–L3 Desk, Cloud &amp; Zero-Trust SecOps</div>
                      </div>
                    </a>
                    <a href="software.html" class="mega-item" role="menuitem">
                      <span class="mega-item-num">03</span>
                      <div>
                        <div class="mega-item-title font-sinhala-heading" data-i18n="nav.divisions.software">Custom Software &amp; Cloud</div>
                        <div class="mega-item-desc font-sinhala-body" data-i18n="nav.divisions.softwareDesc">Enterprise Web, SaaS &amp; Mobile Apps</div>
                      </div>
                    </a>
                    <a href="pos.html" class="mega-item" role="menuitem">
                      <span class="mega-item-num">04</span>
                      <div>
                        <div class="mega-item-title font-sinhala-heading" data-i18n="nav.divisions.pos">Citadel POS (AI Cloud POS)</div>
                        <div class="mega-item-desc font-sinhala-body" data-i18n="nav.divisions.posDesc">Next-Gen Cloud POS &amp; Smart Terminal</div>
                      </div>
                    </a>
                  </div>

                  <!-- Featured Card -->
                  <div class="mega-featured">
                    <div>
                      <span class="mega-featured-badge">
                        <span class="live-dot live-dot-cyan"><span class="live-dot-ping"></span><span class="live-dot-core"></span></span>
                        <span data-i18n="nav.featuredBadge">FEATURED</span>
                      </span>
                      <div class="mega-featured-title font-sinhala-heading mt-2" data-i18n="nav.featuredTitle">24/7 Dedicated Pods</div>
                      <p class="mega-featured-desc font-sinhala-body mt-1" data-i18n="nav.featuredDesc">Engineered SLA delivery, zero-trust cloud security, and bilingual technical teams.</p>
                    </div>
                    <a href="contact.html" class="roll-btn roll-btn-primary roll-btn-sm w-full">
                      <span class="roll-btn-inner">
                        <span class="roll-btn-label" data-i18n="nav.featuredCta">Scope Your Pod</span>
                        <span class="roll-btn-label roll-btn-duplicate" aria-hidden="true" data-i18n="nav.featuredCta">Scope Your Pod</span>
                      </span>
                    </a>
                  </div>
                </div>
              </div>

              <a href="industries.html" data-nav="industries" data-i18n="nav.industries" class="nav-pill-item font-sinhala-heading">Industries</a>
              <a href="methodology.html" data-nav="methodology" data-i18n="nav.methodology" class="nav-pill-item font-sinhala-heading">Methodology</a>
              <a href="about.html" data-nav="about" data-i18n="nav.company" class="nav-pill-item font-sinhala-heading">Company</a>
            </div>
          </nav>

          <!-- Utility & Action Dock -->
          <div class="utility-dock">
            <!-- Roll Button Contact CTA -->
            <a href="contact.html" data-nav="contact" class="roll-btn roll-btn-primary roll-btn-sm nav-roll-cta hidden sm:inline-flex">
              <span class="roll-btn-inner">
                <span class="roll-btn-label" data-i18n="nav.contactUs">Contact us</span>
                <span class="roll-btn-label roll-btn-duplicate" aria-hidden="true" data-i18n="nav.contactUs">Contact us</span>
              </span>
              <svg class="roll-btn-icon" viewBox="0 0 16 16" fill="none" aria-hidden="true">
                <path d="M3.333 8h9.334M8 3.333 12.667 8 8 12.667" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"/>
              </svg>
            </a>

            <!-- Language Switch -->
            <div class="header-lang-switch" role="group" aria-label="Language" data-i18n-aria-label="runtime.languageGroupLabel">
              <button type="button" class="language-switch-option" data-language-choice="en" lang="en" aria-label="English">EN</button>
              <button type="button" class="language-switch-option font-sinhala-heading" data-language-choice="si" lang="si" aria-label="සිංහල">සිං</button>
            </div>

            <span class="header-divider" aria-hidden="true"></span>

            <!-- Theme Toggle -->
            <button type="button" class="theme-toggle-header" data-theme-toggle aria-label="Switch to light mode" aria-pressed="false" title="Switch to light mode">
              <span class="sr-only">Switch to light mode</span>
              <svg class="theme-icon theme-icon-moon" viewBox="0 0 24 24" fill="none" aria-hidden="true">
                <path d="M20.2 15.2A8.7 8.7 0 0 1 8.8 3.8 8.7 8.7 0 1 0 20.2 15.2Z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/>
                <path d="m17.5 3 .55 1.45L19.5 5l-1.45.55L17.5 7l-.55-1.45L15.5 5l1.45-.55L17.5 3Z" fill="currentColor"/>
              </svg>
              <svg class="theme-icon theme-icon-sun" viewBox="0 0 24 24" fill="none" aria-hidden="true">
                <path d="M4 17h16M6 17a6 6 0 0 1 12 0M12 3v2m6.36.64-1.42 1.42M21 12h-2M5 12H3m2.64-6.36 1.42 1.42" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>
              </svg>
            </button>

            <!-- Mobile Nav Toggle -->
            <button type="button" id="mobileNavToggle" class="mobile-nav-toggle" aria-label="Open navigation menu" aria-controls="mobileNavPanel" aria-expanded="false">
              <span class="menu-bars" aria-hidden="true"><span></span><span></span><span></span></span>
            </button>
          </div>
        </div>
      </header>

      <!-- Full-Screen Mobile Navigation Overlay -->
      <nav id="mobileNavPanel" class="mobile-nav-panel" aria-label="Mobile Navigation" data-i18n-aria-label="runtime.navLabel" hidden>
        <div class="mobile-nav-header">
          <a href="index.html" class="brand-dock">
            <span class="brand-mark" aria-hidden="true">
              <svg viewBox="0 0 32 32" fill="none">
                <path d="M16 2.5 28 9.2 16 15.8 4 9.2 16 2.5Z" fill="#F8FAFC"/>
                <path d="m4 12.5 12 6.7 12-6.7v10L16 29 4 22.5v-10Z" fill="#2563EB"/>
                <path d="M11 16.4v-3.1l5-2.8 5 2.8v3.1l-5 2.8-5-2.8Z" fill="#0B111E" fill-opacity=".72"/>
              </svg>
            </span>
            <span class="brand-wordmark">CITADEL<span>TRIAD</span></span>
          </a>
          <button type="button" id="mobileNavCloseBtn" class="mobile-nav-close-btn" aria-label="Close navigation menu">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <line x1="18" y1="6" x2="6" y2="18"></line>
              <line x1="6" y1="6" x2="18" y2="18"></line>
            </svg>
          </button>
        </div>

        <div class="mobile-nav-links-wrap">
          <div>
            <a href="services.html" data-nav="services" data-i18n="nav.solutions" class="mobile-nav-link font-sinhala-heading">Solutions</a>
            <div class="mobile-nav-sublinks">
              <a href="bpo.html" class="mobile-nav-sublink font-sinhala-heading" data-i18n="nav.divisions.bpo">Customer Ops &amp; 24/7 BPO</a>
              <a href="it-solutions.html" class="mobile-nav-sublink font-sinhala-heading" data-i18n="nav.divisions.it">Managed IT &amp; SecOps</a>
              <a href="software.html" class="mobile-nav-sublink font-sinhala-heading" data-i18n="nav.divisions.software">Custom Software &amp; Cloud</a>
              <a href="pos.html" class="mobile-nav-sublink font-sinhala-heading" data-i18n="nav.divisions.pos">Citadel POS (AI Cloud POS)</a>
            </div>
          </div>
          <a href="industries.html" data-nav="industries" data-i18n="nav.industries" class="mobile-nav-link font-sinhala-heading">Industries</a>
          <a href="methodology.html" data-nav="methodology" data-i18n="nav.methodology" class="mobile-nav-link font-sinhala-heading">Methodology</a>
          <a href="about.html" data-nav="about" data-i18n="nav.company" class="mobile-nav-link font-sinhala-heading">Company</a>
          <a href="contact.html" data-nav="contact" data-i18n="nav.contactUs" class="mobile-nav-link font-sinhala-heading">Contact us</a>
        </div>

        <div class="mobile-nav-footer-dock">
          <a href="contact.html" class="roll-btn roll-btn-primary w-full text-center">
            <span class="roll-btn-inner">
              <span class="roll-btn-label" data-i18n="nav.contactUs">Contact us</span>
              <span class="roll-btn-label roll-btn-duplicate" aria-hidden="true" data-i18n="nav.contactUs">Contact us</span>
            </span>
          </a>
        </div>
      </nav>
    `;
  }

  if (footerMount) {
    footerMount.classList.add('chrome-footer-mount');
    footerMount.innerHTML = `
      <footer class="site-footer" id="siteFooter">
        <!-- Citadel Background Stack with scaleX(-1) -->
        <div class="footer-bg-stack" aria-hidden="true">
          <picture class="footer-bg-picture footer-bg-picture-dark">
            <source srcset="assets/images/590915.webp" type="image/webp">
            <img src="assets/images/590915.jpg" alt="" width="2048" height="1365" loading="lazy" class="footer-bg-image" />
          </picture>
          <picture class="footer-bg-picture footer-bg-picture-light">
            <source srcset="assets/images/599396.webp" type="image/webp">
            <img src="assets/images/599396.jpg" alt="" width="2048" height="1365" loading="lazy" class="footer-bg-image" />
          </picture>
          <div class="footer-bg-overlay"></div>
        </div>

        <!-- Giant "Let's build" Marquee Banner across top of footer -->
        <div class="footer-marquee-band" role="region" aria-label="Citadel Marquee">
          <div class="marquee">
            <div class="marquee-track">
              <div class="marquee-content">
                <span class="footer-marquee-item font-sinhala-heading" data-i18n="footer.marquee.build">LET'S BUILD TOGETHER</span>
                <span class="footer-marquee-dot" aria-hidden="true">•</span>
                <span class="footer-marquee-item font-sinhala-heading" data-i18n="footer.marquee.scale">SCALE YOUR OPERATIONS</span>
                <span class="footer-marquee-dot" aria-hidden="true">•</span>
                <span class="footer-marquee-item font-sinhala-heading" data-i18n="footer.marquee.pods">24/7 DEDICATED PODS</span>
                <span class="footer-marquee-dot" aria-hidden="true">•</span>
                <span class="footer-marquee-item font-sinhala-heading" data-i18n="footer.marquee.security">ZERO-TRUST ARCHITECTURE</span>
                <span class="footer-marquee-dot" aria-hidden="true">•</span>
                <span class="footer-marquee-item font-sinhala-heading" data-i18n="footer.marquee.tech">MANAGED IT &amp; SOFTWARE</span>
                <span class="footer-marquee-dot" aria-hidden="true">•</span>
              </div>
              <div class="marquee-content" aria-hidden="true">
                <span class="footer-marquee-item font-sinhala-heading" data-i18n="footer.marquee.build">LET'S BUILD TOGETHER</span>
                <span class="footer-marquee-dot">•</span>
                <span class="footer-marquee-item font-sinhala-heading" data-i18n="footer.marquee.scale">SCALE YOUR OPERATIONS</span>
                <span class="footer-marquee-dot">•</span>
                <span class="footer-marquee-item font-sinhala-heading" data-i18n="footer.marquee.pods">24/7 DEDICATED PODS</span>
                <span class="footer-marquee-dot">•</span>
                <span class="footer-marquee-item font-sinhala-heading" data-i18n="footer.marquee.security">ZERO-TRUST ARCHITECTURE</span>
                <span class="footer-marquee-dot">•</span>
                <span class="footer-marquee-item font-sinhala-heading" data-i18n="footer.marquee.tech">MANAGED IT &amp; SOFTWARE</span>
                <span class="footer-marquee-dot">•</span>
              </div>
            </div>
          </div>
        </div>

        <!-- Footer Main Content 5 Columns -->
        <div class="footer-main-container">
          <div class="footer-grid">
            <!-- Column 1: Brand & Mission -->
            <div class="space-y-4">
              <a href="index.html" class="flex items-center gap-2.5 text-decoration-none">
                <span class="w-7 h-7 rounded-[8px] border border-white/20 flex items-center justify-center bg-[#05070A]">
                  <svg width="12" height="12" viewBox="0 0 14 14" fill="none">
                    <rect x="1" y="1" width="5" height="5" rx="1" fill="#2563EB"/>
                    <rect x="8" y="1" width="5" height="5" rx="1" fill="#F8FAFC"/>
                    <rect x="1" y="8" width="5" height="5" rx="1" fill="#F8FAFC"/>
                    <rect x="8" y="8" width="5" height="5" rx="1" fill="#06B6D4"/>
                  </svg>
                </span>
                <span class="font-display text-white font-semibold tracking-wider uppercase text-sm">CITADEL TRIAD</span>
              </a>
              <p class="text-xs text-slate-400 leading-relaxed font-sinhala-body" data-i18n="footer.brandSummary">
                Integrated Support Operations, Managed IT Infrastructure, and Bespoke Software Engineering from Sri Lanka.
              </p>
              <div class="flex items-center gap-2 text-[11px] font-mono-tech text-emerald-400">
                <span class="live-dot"><span class="live-dot-ping"></span><span class="live-dot-core"></span></span>
                <span data-i18n="footer.statusBadge">COLOMBO HUB // 24/7 ONLINE</span>
              </div>
            </div>

            <!-- Column 2: Pillar 01 CX & BPO -->
            <div class="space-y-3">
              <div class="footer-col-title font-sinhala-heading" data-i18n="footer.col1Title">Pillar 01 // CX &amp; BPO</div>
              <ul class="footer-links-list font-sinhala-body">
                <li><a href="services.html#pillar-01" data-i18n="footer.col1Links.0">24/7 Inbound Call Centers</a></li>
                <li><a href="services.html#pillar-01" data-i18n="footer.col1Links.1">Outbound Sales &amp; Lead Desks</a></li>
                <li><a href="services.html#pillar-01" data-i18n="footer.col1Links.2">Live Chat &amp; WhatsApp Support</a></li>
                <li><a href="services.html#pillar-01" data-i18n="footer.col1Links.3">Back-Office Data Processing</a></li>
                <li><a href="services.html#pillar-01" data-i18n="footer.col1Links.4">Document Verification Workflows</a></li>
              </ul>
            </div>

            <!-- Column 3: Pillar 02 Workforce & Finance -->
            <div class="space-y-3">
              <div class="footer-col-title font-sinhala-heading" data-i18n="footer.col2Title">Pillar 02 // Workforce &amp; Fin</div>
              <ul class="footer-links-list font-sinhala-body">
                <li><a href="services.html#pillar-02" data-i18n="footer.col2Links.0">Dedicated Manpower Staffing</a></li>
                <li><a href="services.html#pillar-02" data-i18n="footer.col2Links.1">End-to-End HR Lifecycle</a></li>
                <li><a href="services.html#pillar-02" data-i18n="footer.col2Links.2">Background Employee Screening</a></li>
                <li><a href="services.html#pillar-02" data-i18n="footer.col2Links.3">AP/AR Ledger Management</a></li>
                <li><a href="services.html#pillar-02" data-i18n="footer.col2Links.4">Daily Xero/QuickBooks Books</a></li>
              </ul>
            </div>

            <!-- Column 4: Pillar 03 IT & Software -->
            <div class="space-y-3">
              <div class="footer-col-title font-sinhala-heading" data-i18n="footer.col3Title">Pillar 03 // IT &amp; Software</div>
              <ul class="footer-links-list font-sinhala-body">
                <li><a href="services.html#pillar-03" data-i18n="footer.col3Links.0">Custom Enterprise Web Portals</a></li>
                <li><a href="services.html#pillar-03" data-i18n="footer.col3Links.1">Native &amp; React Native Mobile</a></li>
                <li><a href="services.html#pillar-03" data-i18n="footer.col3Links.2">AWS, Azure &amp; GCP Cloud DevOps</a></li>
                <li><a href="services.html#pillar-03" data-i18n="footer.col3Links.3">Managed IT Helpdesk (L1–L3)</a></li>
                <li><a href="services.html#pillar-03" data-i18n="footer.col3Links.4">AI-Powered Cloud POS &amp; IoT</a></li>
              </ul>
            </div>

            <!-- Column 5: Company & Delivery -->
            <div class="space-y-3">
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

          <!-- Bottom Bar -->
          <div class="footer-bottom-bar">
            <div data-i18n="footer.copyright" class="font-sinhala-body text-slate-400">
              © 2026 Citadel Triad IT, Software &amp; BPO Solutions. Operating 24/7 from Colombo, Sri Lanka.
            </div>
            <div class="footer-badges font-sinhala-body text-slate-400">
              <span class="hover:text-slate-200 cursor-pointer" data-i18n="footer.complianceBadges.0">ISO/IEC 27001 Aligned</span>
              <span>·</span>
              <span class="hover:text-slate-200 cursor-pointer" data-i18n="footer.complianceBadges.1">GDPR Compliant</span>
              <span>·</span>
              <span class="hover:text-slate-200 cursor-pointer" data-i18n="footer.complianceBadges.2">Security First</span>
            </div>
          </div>
        </div>
      </footer>
    `;
  }
}

// Initialize All Listeners on DOM Load with Strict Boot Sequence
window.addEventListener('DOMContentLoaded', () => {
  const resolvedPageId = document.querySelector('meta[name="page-id"]')?.content || getResolvedPageKey() || 'home';

  // 1. Strict boot order step 1: renderChrome(pageId)
  renderChrome(resolvedPageId);

  // Initialize theme state
  initializeThemeToggle();

  // 2. Strict boot order step 2: applyLanguage() (invoked via initializeLanguage)
  initializeLanguage();

  // Initialize page-specific features and listeners
  initializeSmartNavigation();
  initializeSolutionsDropdown();
  initializeSolutionCards();
  highlightCurrentNav();
  initializeSmoothScroll();
  initializeHeroBackground();
  initializeHeroFeatures();
  initializeIndustries();
  initializeMetricsAnimation();
  initializeContactForm();

  // 3. Strict boot order step 3: Motion.init(pageId)
  if (typeof Motion !== 'undefined' && typeof Motion.init === 'function') {
    Motion.init(resolvedPageId);
  }
});

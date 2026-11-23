/**
 * ==========================================================================
 * CITADEL TRIAD — CORE APPLICATION RUNTIME
 * js/app.js
 *
 * Strict Boot Sequence:
 * 1. renderChrome(pageId)
 * 2. initializeLanguage() / applyLanguage()
 * 3. Motion.init(pageId)
 *
 * Defensive DOM guards on all page-specific elements to ensure ZERO console errors.
 * Synchronized light/dark theme state with #themeColorMeta and aria-pressed.
 * ==========================================================================
 */

'use strict';

const THEME_STORAGE_KEY = 'citadel-theme';
const LANGUAGE_STORAGE_KEY = 'citadel-lang';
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

// Map english strings to sinhala for fallback text-node translation
function collectTranslationPairs(english, sinhala) {
  if (typeof english === 'string' && typeof sinhala === 'string') {
    if (english !== sinhala) ENGLISH_TO_SINHALA.set(english, sinhala);
    return;
  }
  if (Array.isArray(english) && Array.isArray(sinhala)) {
    english.forEach((val, idx) => collectTranslationPairs(val, sinhala[idx]));
    return;
  }
  if (english && sinhala && typeof english === 'object' && typeof sinhala === 'object') {
    Object.keys(english).forEach(key => collectTranslationPairs(english[key], sinhala[key]));
  }
}

if (typeof window.EXACT_SITE_TRANSLATIONS !== 'undefined' && window.EXACT_SITE_TRANSLATIONS.en && window.EXACT_SITE_TRANSLATIONS.si) {
  collectTranslationPairs(window.EXACT_SITE_TRANSLATIONS.en, window.EXACT_SITE_TRANSLATIONS.si);
}

function getResolvedPageKey() {
  const metaPage = document.querySelector('meta[name="page-id"]')?.content;
  if (metaPage && metaPage !== 'home') return metaPage;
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
  return metaPage || 'home';
}

function scrollToSection(sectionId) {
  const el = document.getElementById(sectionId);
  if (el) {
    el.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
}

/**
 * Theme Controller
 * Light Mode is the foundation default (:root).
 * Dark Mode is opt-in via html[data-theme="dark"].
 */
function initializeThemeToggle() {
  const toggles = document.querySelectorAll('[data-theme-toggle]');
  const themeColorMeta = document.getElementById('themeColorMeta');
  const root = document.documentElement;

  const applyTheme = (theme) => {
    const isDark = theme === 'dark';
    if (isDark) {
      root.dataset.theme = 'dark';
    } else {
      delete root.dataset.theme;
      root.dataset.theme = 'light';
    }

    if (themeColorMeta) {
      themeColorMeta.content = isDark ? '#0A0B0D' : '#FFFFFF';
    }

    const labelKey = isDark ? 'switchToLight' : 'switchToDark';
    const label = window.EXACT_SITE_TRANSLATIONS?.[currentLanguage]?.nav?.[labelKey] ||
                  (isDark ? 'Switch to light mode' : 'Switch to dark mode');

    toggles.forEach(toggle => {
      toggle.setAttribute('aria-label', label);
      toggle.setAttribute('aria-pressed', String(isDark));
      toggle.title = label;
      const sr = toggle.querySelector('.sr-only');
      if (sr) sr.textContent = label;
    });
  };

  const initialTheme = root.dataset.theme === 'dark' ? 'dark' : 'light';
  applyTheme(initialTheme);

  toggles.forEach(toggle => {
    if (toggle.dataset.themeBound) return;
    toggle.dataset.themeBound = 'true';
    toggle.addEventListener('click', () => {
      const currentTheme = root.dataset.theme === 'dark' ? 'dark' : 'light';
      const nextTheme = currentTheme === 'dark' ? 'light' : 'dark';
      applyTheme(nextTheme);
      try {
        localStorage.setItem(THEME_STORAGE_KEY, nextTheme);
      } catch (err) {
        console.warn('Unable to save theme preference', err);
      }
    });
  });
}

/**
 * Translation & Internationalization
 */
function getTranslation(language, key) {
  if (!window.EXACT_SITE_TRANSLATIONS || !window.EXACT_SITE_TRANSLATIONS[language]) return null;
  return key.split('.').reduce((val, part) => val?.[part], window.EXACT_SITE_TRANSLATIONS[language]);
}

const originalTextNodes = new WeakMap();
const originalAttrs = new WeakMap();

function translateDocumentText(language) {
  if (!document.body) return;
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let node;

  while ((node = walker.nextNode())) {
    const parent = node.parentElement;
    if (!parent || parent.closest('script, style, svg, [data-count-value], pre, code')) continue;

    if (!originalTextNodes.has(node)) {
      originalTextNodes.set(node, node.nodeValue);
    }

    const original = originalTextNodes.get(node);
    const match = original.match(/^(\s*)([\s\S]*?)(\s*)$/);
    if (!match) continue;
    const text = match[2];
    if (!text) continue;

    const dataKey = parent.closest('[data-i18n]')?.dataset?.i18n;
    const keyed = dataKey ? getTranslation(language, dataKey) : null;
    const translated = language === 'en'
      ? (typeof keyed === 'string' ? keyed : text)
      : (typeof keyed === 'string' ? keyed : (ENGLISH_TO_SINHALA.get(text) || text));

    if (typeof translated === 'string') {
      node.nodeValue = `${match[1]}${translated}${match[3]}`;
    }
  }

  // Hydrate explicit data-i18n attributes
  document.querySelectorAll('[data-i18n]').forEach(el => {
    const key = el.dataset.i18n;
    const val = getTranslation(language, key);
    if (typeof val === 'string' && el.children.length === 0) {
      el.textContent = val;
    }
  });

  document.querySelectorAll('option[data-i18n]').forEach(opt => {
    const key = opt.dataset.i18n;
    const val = getTranslation(language, key);
    if (typeof val === 'string') opt.textContent = val;
  });
}

function translateDocumentAttributes(language) {
  const translatable = ['aria-label', 'placeholder', 'title'];
  document.querySelectorAll('[data-i18n-aria-label], [data-i18n-placeholder], [data-i18n-title]').forEach(el => {
    translatable.forEach(attr => {
      const datasetKey = attr === 'aria-label' ? 'i18nAriaLabel' : (attr === 'placeholder' ? 'i18nPlaceholder' : 'i18nTitle');
      const key = el.dataset[datasetKey];
      if (key) {
        const val = getTranslation(language, key);
        if (typeof val === 'string') el.setAttribute(attr, val);
      }
    });
  });
}

function initializeLanguage() {
  const root = document.documentElement;
  const langOptions = document.querySelectorAll('[data-language-choice]');

  const applyLanguage = (language, { persist = false, animate = false } = {}) => {
    if (!LANGUAGE_OPTIONS.includes(language)) language = 'en';
    const isChanging = currentLanguage !== language;
    currentLanguage = language;

    root.dataset.lang = language;
    root.lang = language;

    const pageKey = getResolvedPageKey();
    const resolvedTitle = window.EXACT_SITE_TRANSLATIONS?.[language]?.pageTitles?.[pageKey];
    if (resolvedTitle) {
      document.title = resolvedTitle;
    }

    translateDocumentText(language);
    translateDocumentAttributes(language);

    langOptions.forEach(opt => {
      const isActive = opt.dataset.languageChoice === language;
      opt.classList.toggle('is-active', isActive);
      opt.setAttribute('aria-pressed', String(isActive));
    });

    if (document.getElementById('industriesGrid')) {
      renderIndustries(currentIndustryQuery);
    }
    if (currentConsultationData && document.getElementById('contactForm')) {
      renderConsultationBrief(currentConsultationData);
    }

    if (persist && isChanging) {
      try {
        localStorage.setItem(LANGUAGE_STORAGE_KEY, language);
      } catch (err) {
        console.warn('Unable to persist language choice', err);
      }
    }

    window.dispatchEvent(new CustomEvent('langchange', {
      detail: { language: currentLanguage }
    }));
  };

  langOptions.forEach(opt => {
    if (opt.dataset.langBound) return;
    opt.dataset.langBound = 'true';
    opt.addEventListener('click', () => {
      applyLanguage(opt.dataset.languageChoice, { persist: true, animate: true });
    });
  });

  applyLanguage(root.dataset.lang || 'en', { persist: false, animate: false });
}

/**
 * Smart Navigation & Morphing Floating Pill Navbar
 * - Scrolled past 120px: adds .is-scrolled-compact (condensed pill matching Screenshot 2)
 * - Fast scroll down: hides header
 * - Scroll up: reveals header immediately
 */
function initializeSmartNavigation() {
  const header = document.getElementById('siteHeader');
  const mobileNavToggle = document.getElementById('mobileNavToggle');
  const mobileNavPanel = document.getElementById('mobileNavPanel');
  if (!header) return;

  let lastScrollY = window.scrollY;

  window.addEventListener('scroll', () => {
    const currentScrollY = window.scrollY;
    const scrollDelta = currentScrollY - lastScrollY;
    const isMobileMenuOpen = mobileNavToggle?.getAttribute('aria-expanded') === 'true';

    // Morphing compact state (Screenshot 2)
    if (currentScrollY > 120) {
      header.classList.add('is-scrolled-compact');
    } else {
      header.classList.remove('is-scrolled-compact');
    }

    // Hide/show on scroll delta
    if (isMobileMenuOpen || currentScrollY <= 60) {
      header.classList.remove('is-nav-hidden');
    } else if (scrollDelta > 8 && currentScrollY > 160) {
      header.classList.add('is-nav-hidden');
    } else if (scrollDelta < -6) {
      header.classList.remove('is-nav-hidden');
    }

    lastScrollY = currentScrollY;
  }, { passive: true });

  // Mobile navigation overlay logic
  if (mobileNavToggle && mobileNavPanel) {
    const closeMobileMenu = () => {
      mobileNavToggle.setAttribute('aria-expanded', 'false');
      mobileNavPanel.hidden = true;
      document.body.style.overflow = '';
    };

    mobileNavToggle.addEventListener('click', (e) => {
      e.stopPropagation();
      const isOpen = mobileNavToggle.getAttribute('aria-expanded') === 'true';
      const willOpen = !isOpen;
      mobileNavToggle.setAttribute('aria-expanded', String(willOpen));
      mobileNavPanel.hidden = !willOpen;
      document.body.style.overflow = willOpen ? 'hidden' : '';
    });

    const closeBtn = document.getElementById('mobileNavCloseBtn');
    if (closeBtn) closeBtn.addEventListener('click', closeMobileMenu);

    mobileNavPanel.querySelectorAll('a').forEach(link => {
      link.addEventListener('click', closeMobileMenu);
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && !mobileNavPanel.hidden) closeMobileMenu();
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

    if (navKey === pageKey) {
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
}

function initializeSolutionsDropdown() {
  const dropdown = document.querySelector('.nav-dropdown');
  if (!dropdown) return;

  const trigger = dropdown.querySelector('.nav-dropdown-trigger');
  const menu = dropdown.querySelector('.nav-mega-menu');

  const updateState = (isOpen) => {
    dropdown.classList.toggle('is-open', isOpen);
    if (trigger) trigger.setAttribute('aria-expanded', String(isOpen));
    if (menu) menu.setAttribute('aria-hidden', String(!isOpen));
  };

  dropdown.addEventListener('mouseenter', () => updateState(true));
  dropdown.addEventListener('mouseleave', () => updateState(false));

  if (trigger) {
    trigger.addEventListener('click', (e) => {
      if (window.innerWidth < 1024) return;
      // Allow navigation on click or toggle on caret
    });
  }

  document.addEventListener('click', (e) => {
    if (!dropdown.contains(e.target)) updateState(false);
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
  ].filter(img => Boolean(img));

  if (!frame || images.length === 0) return;

  let loadedCount = 0;
  images.forEach(img => {
    if (img.complete && img.naturalWidth > 0) {
      loadedCount++;
      if (loadedCount === images.length) frame.classList.add('is-loaded');
    } else {
      img.addEventListener('load', () => {
        loadedCount++;
        if (loadedCount === images.length) frame.classList.add('is-loaded');
      }, { once: true });
    }
  });
}

/**
 * 15 Industries Sleek Minimal 3x5 Grid Rendering
 * Shows: 01, Industry Name, 2-word capability tag, and ↗
 */
const INDUSTRY_TAGS_MAP = {
  0: { en: 'FinOps & Audit', si: 'මූල්‍ය සහ විගණන' },
  1: { en: 'Clinical Desks', si: 'රෝගී සහ බිල්පත්' },
  2: { en: 'Omnichannel & POS', si: 'වෙළඳ සහ POS' },
  3: { en: 'Tier-1/2 & DevOps', si: 'තාක්ෂණ සහ DevOps' },
  4: { en: 'Guest & Booking', si: 'සත්කාරක සහ වෙන්කිරීම්' },
  5: { en: 'Fleet & Dispatch', si: 'ප්‍රවාහන සහ සැපයුම්' },
  6: { en: 'Leasing & CRM', si: 'දේපළ සහ CRM' },
  7: { en: 'NOC & Billing', si: 'විදුලිසන්දේශ සහ NOC' },
  8: { en: 'Admissions & LMS', si: 'අධ්‍යාපන සහ LMS' },
  9: { en: 'Intake & Contracts', si: 'නීතිමය සහ ගිවිසුම්' },
  10: { en: 'Claims & Policy', si: 'රක්ෂණ සහ හිමිකම්' },
  11: { en: 'Supply & ERP Ops', si: 'නිෂ්පාදන සහ ERP' },
  12: { en: 'Moderation & Ads', si: 'මාධ්‍ය සහ දැන්වීම්' },
  13: { en: 'Donor & Grants', si: 'ප්‍රදාන සහ පරිත්‍යාග' },
  14: { en: 'Field & Metering', si: 'බලශක්ති සහ ක්ෂේත්‍ර' }
};

function renderIndustries(query = '') {
  const grid = document.getElementById('industriesGrid');
  if (!grid) return;

  currentIndustryQuery = query;
  const q = query.trim().toLowerCase();
  const translations = window.EXACT_SITE_TRANSLATIONS?.[currentLanguage]?.industriesSection?.sectors || [];
  const enTranslations = window.EXACT_SITE_TRANSLATIONS?.en?.industriesSection?.sectors || [];

  const items = translations.map((sector, index) => {
    const num = String(index + 1).padStart(2, '0');
    const tag = INDUSTRY_TAGS_MAP[index]?.[currentLanguage] || INDUSTRY_TAGS_MAP[index]?.en || 'Enterprise Pod';
    return {
      index,
      num,
      title: sector.title,
      tag,
      searchStr: `${sector.title} ${tag} ${enTranslations[index]?.title || ''}`.toLowerCase()
    };
  });

  const filtered = items.filter(item => !q || item.searchStr.includes(q));

  if (filtered.length === 0) {
    grid.innerHTML = `<div class="col-span-full text-sm text-[var(--text-muted)] py-6 text-center">No industries found.</div>`;
    return;
  }

  grid.innerHTML = filtered.map(item => `
    <a href="contact.html?sector=${encodeURIComponent(item.title)}" class="industry-minimal-tile group" data-industry-index="${item.index}">
      <div>
        <span class="industry-tile-num">${item.num}</span>
        <h3 class="industry-tile-name font-sinhala-heading">${item.title}</h3>
      </div>
      <div class="industry-tile-footer">
        <span class="industry-tile-tag font-sinhala-body">${item.tag}</span>
        <span class="industry-tile-arrow" aria-hidden="true">↗</span>
      </div>
    </a>
  `).join('');
}

function initializeIndustries() {
  const grid = document.getElementById('industriesGrid');
  if (!grid) return;

  renderIndustries('');

  const searchInput = document.getElementById('industrySearchInput');
  if (searchInput) {
    searchInput.addEventListener('input', (e) => {
      renderIndustries(e.target.value);
    });
  }
}

/**
 * Hero Features & Triad Cycling
 */
function setPillar(pillarKey) {
  currentPillarKey = Object.prototype.hasOwnProperty.call(window.EXACT_SITE_TRANSLATIONS?.en?.hero?.pillarContent || {}, pillarKey) ? pillarKey : 'all';
  const data = window.EXACT_SITE_TRANSLATIONS?.[currentLanguage]?.hero?.pillarContent?.[currentPillarKey];
  if (!data) return;

  const actionPhrase = document.getElementById('heroActionPhrase');
  const ctaLabel = document.getElementById('heroCtaLabel');
  const heroDesc = document.getElementById('heroDescription');

  if (actionPhrase) actionPhrase.textContent = data.verb || 'Built as One.';
  if (ctaLabel) ctaLabel.textContent = data.cta || 'Explore Triad';
  if (heroDesc) heroDesc.textContent = data.desc || '';

  document.querySelectorAll('.pillar-chip').forEach(chip => {
    const isMatch = chip.getAttribute('data-pillar') === currentPillarKey;
    chip.classList.toggle('active', isMatch);
  });
}

function initializeHeroFeatures() {
  const heroCanvas = document.getElementById('hero');
  if (!heroCanvas) return;

  const triadBtn = document.getElementById('triadIconBtn');
  if (triadBtn) {
    triadBtn.addEventListener('click', () => {
      currentPillarIndex = (currentPillarIndex + 1) % pillarOrder.length;
      setPillar(pillarOrder[currentPillarIndex]);
    });
  }

  document.querySelectorAll('.pillar-chip').forEach(chip => {
    chip.addEventListener('click', () => {
      const key = chip.getAttribute('data-pillar');
      currentPillarIndex = pillarOrder.indexOf(key);
      setPillar(key);
    });
  });

  // Whisper-quiet hex cursor glow
  const hexOverlay = document.getElementById('hexGridOverlay');
  if (hexOverlay && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    heroCanvas.addEventListener('mousemove', (e) => {
      const rect = heroCanvas.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      heroCanvas.style.setProperty('--mouse-x', `${x.toFixed(1)}px`);
      heroCanvas.style.setProperty('--mouse-y', `${y.toFixed(1)}px`);
      heroCanvas.style.setProperty('--spotlight-opacity', '1');
    }, { passive: true });

    heroCanvas.addEventListener('mouseleave', () => {
      heroCanvas.style.setProperty('--spotlight-opacity', '0');
    }, { passive: true });
  }
}

/**
 * Contact Section Form (Flexy Screenshot 2 Layout)
 */
function renderConsultationBrief(data) {
  const t = window.EXACT_SITE_TRANSLATIONS?.[currentLanguage]?.runtime || {};
  const brief = t.brief || {};
  const greeting = brief.greeting || 'Hello Citadel Triad Operations Team,';
  const intro = (brief.introduction || 'My name is {name} from {company}.')
    .replace('{name}', data.name || '')
    .replace('{company}', data.company || '');
  const emailLine = `${brief.emailLabel || 'Email:'} ${data.email || ''}`;
  const serviceLine = `${brief.requirementLabel || 'Requirement:'} ${data.service || 'Full Triad'}`;
  const scopeLine = data.message ? `${brief.scopeLabel || 'Scope:'} ${data.message}` : '';
  const closing = brief.closing || 'Please provide a scoping quote range.';

  const fullBrief = [greeting, '', intro, emailLine, serviceLine, scopeLine, '', closing].filter(Boolean).join('\n');

  const preview = document.getElementById('whatsappBriefPreview');
  const previewBox = document.getElementById('whatsappPreviewBox');
  const waLink = document.getElementById('openWhatsAppBtn');
  const copyBtn = document.getElementById('copyBriefBtn');

  if (preview) preview.textContent = fullBrief;
  if (previewBox) previewBox.classList.remove('hidden');
  if (waLink) waLink.href = `https://wa.me/94770000000?text=${encodeURIComponent(fullBrief)}`;
  if (copyBtn) copyBtn.textContent = isBriefCopied ? (t.copiedBrief || 'Copied!') : (t.copyBrief || 'Copy Brief');
}

function initializeContactForm() {
  const form = document.getElementById('contactForm');
  if (!form) return;

  // Handle service chips (Screenshot 2 Row 2)
  const serviceChips = document.querySelectorAll('.contact-service-chip');
  const serviceSelect = document.getElementById('formService');
  let selectedService = 'Full Triad';

  serviceChips.forEach(chip => {
    chip.addEventListener('click', () => {
      serviceChips.forEach(c => c.classList.remove('active'));
      chip.classList.add('active');
      selectedService = chip.dataset.service || chip.textContent.trim();
      if (serviceSelect) serviceSelect.value = selectedService;
    });
  });

  // URL query parameter support (e.g. ?sector=Healthcare)
  try {
    const urlParams = new URLSearchParams(window.location.search);
    const sectorParam = urlParams.get('sector');
    const msgInput = document.getElementById('formMessage');
    if (sectorParam && msgInput && !msgInput.value) {
      msgInput.value = currentLanguage === 'si'
        ? `${sectorParam} ක්ෂේත්‍රය සඳහා විශේෂඥ උපදේශනයක් සහ කණ්ඩායම් සැලසුමක් ලබා ගැනීමට කැමැත්තෙමු.`
        : `Interested in Citadel Triad dedicated pods and architecture review for the ${sectorParam} sector.`;
    }
  } catch (err) {
    console.warn('URL param parse error', err);
  }

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const name = document.getElementById('formName')?.value.trim() || '';
    const email = document.getElementById('formEmail')?.value.trim() || '';
    const company = document.getElementById('formCompany')?.value.trim() || '';
    const message = document.getElementById('formMessage')?.value.trim() || '';

    currentConsultationData = { name, email, company, service: selectedService, message };
    isBriefCopied = false;
    renderConsultationBrief(currentConsultationData);

    const previewBox = document.getElementById('whatsappPreviewBox');
    if (previewBox) {
      previewBox.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }
  });

  const copyBtn = document.getElementById('copyBriefBtn');
  if (copyBtn) {
    copyBtn.addEventListener('click', async () => {
      const previewText = document.getElementById('whatsappBriefPreview')?.textContent || '';
      if (!navigator.clipboard || !navigator.clipboard.writeText) return;
      try {
        await navigator.clipboard.writeText(previewText);
        isBriefCopied = true;
        copyBtn.textContent = window.EXACT_SITE_TRANSLATIONS?.[currentLanguage]?.runtime?.copiedBrief || 'Copied!';
        clearTimeout(copyResetTimeout);
        copyResetTimeout = setTimeout(() => {
          isBriefCopied = false;
          copyBtn.textContent = window.EXACT_SITE_TRANSLATIONS?.[currentLanguage]?.runtime?.copyBrief || 'Copy Brief';
        }, 2000);
      } catch (err) {
        console.warn('Copy failed', err);
      }
    });
  }
}

/**
 * Shared Chrome Mount Controller (Header & Footer)
 * Reserved header space (min-height: 88px;) prevents layout shift.
 * Morphing floating pill navbar matches Screenshot 1 at top and Screenshot 2 on scroll.
 */
function renderChrome(pageId) {
  let headerMount = document.getElementById('siteHeaderMount');
  let footerMount = document.getElementById('siteFooterMount');

  // Progressive enhancement: replace legacy static mounts if present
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
    headerMount.style.minHeight = '88px';
    headerMount.innerHTML = `
      <header class="site-header" id="siteHeader">
        <div class="nav-capsule">
          <!-- Left: Citadel Triad Brand Mark + Wordmark -->
          <a href="index.html" class="brand-dock" aria-label="Citadel Triad Home">
            <span class="brand-mark" aria-hidden="true">
              <svg viewBox="0 0 32 32" fill="none">
                <path d="M16 2.5 28 9.2 16 15.8 4 9.2 16 2.5Z" fill="#F8FAFC"/>
                <path d="m4 12.5 12 6.7 12-6.7v10L16 29 4 22.5v-10Z" fill="#2563EB"/>
                <path d="M11 16.4v-3.1l5-2.8 5 2.8v3.1l-5 2.8-5-2.8Z" fill="#0A0A0A" fill-opacity=".72"/>
              </svg>
            </span>
            <span class="brand-wordmark">CITADEL <span>TRIAD</span></span>
          </a>

          <!-- Center: Minimal Nav Links (Services +, Industries [15], Methodology, About) -->
          <nav class="primary-nav" aria-label="Primary navigation">
            <ul class="primary-nav-links">
              <!-- Services Mega-Menu Dropdown -->
              <li class="nav-dropdown">
                <a href="services.html" data-nav="services" class="nav-pill-item nav-dropdown-trigger font-sinhala-heading" aria-haspopup="true" aria-expanded="false">
                  <span data-i18n="nav.solutions">Services</span>
                  <svg class="nav-dropdown-caret" viewBox="0 0 10 6" fill="none" aria-hidden="true">
                    <path d="M1 1L5 5L9 1" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                  </svg>
                </a>
                <div class="nav-mega-menu" role="menu" aria-label="Services Mega Menu">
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
                  <div class="mega-featured">
                    <div>
                      <span class="mega-featured-badge">
                        <span class="live-dot live-dot-cyan"><span class="live-dot-ping"></span><span class="live-dot-core"></span></span>
                        <span data-i18n="nav.featuredBadge">FEATURED</span>
                      </span>
                      <div class="mega-featured-title font-sinhala-heading mt-2" data-i18n="nav.featuredTitle">24/7 Dedicated Pods</div>
                      <p class="mega-featured-desc font-sinhala-body mt-1" data-i18n="nav.featuredDesc">Engineered SLA delivery, zero-trust cloud security, and bilingual teams.</p>
                    </div>
                    <a href="contact.html" class="roll-btn roll-btn-primary roll-btn-sm w-full mt-3">
                      <span class="roll-btn-inner">
                        <span class="roll-btn-label" data-i18n="nav.featuredCta">Scope Your Pod</span>
                        <span class="roll-btn-label roll-btn-duplicate" aria-hidden="true" data-i18n="nav.featuredCta">Scope Your Pod</span>
                      </span>
                    </a>
                  </div>
                </div>
              </li>

              <!-- Industries with tiny circular count pill 15 matching Screenshot 1 -->
              <li>
                <a href="industries.html" data-nav="industries" class="nav-pill-item font-sinhala-heading">
                  <span data-i18n="nav.industries">Industries</span>
                  <span class="inline-flex items-center justify-center w-5 h-5 text-[10px] font-bold rounded-full bg-[#2563EB] text-white shrink-0 ml-0.5">15</span>
                </a>
              </li>

              <!-- Methodology -->
              <li>
                <a href="methodology.html" data-nav="methodology" data-i18n="nav.methodology" class="nav-pill-item font-sinhala-heading">Methodology</a>
              </li>

              <!-- About -->
              <li>
                <a href="about.html" data-nav="about" data-i18n="nav.company" class="nav-pill-item font-sinhala-heading">About</a>
              </li>
            </ul>
          </nav>

          <!-- Right Group: Compact EN/SI switch + Theme Toggle + Outlined Contact Us Button -->
          <div class="utility-dock">
            <div class="header-lang-switch" role="group" aria-label="Language selection">
              <button type="button" class="language-switch-option" data-language-choice="en" lang="en">EN</button>
              <button type="button" class="language-switch-option font-sinhala-heading" data-language-choice="si" lang="si">සිං</button>
            </div>

            <span class="header-divider" aria-hidden="true"></span>

            <button type="button" class="theme-toggle-header" data-theme-toggle aria-label="Switch to dark mode" aria-pressed="false" title="Switch to dark mode">
              <span class="sr-only">Switch theme</span>
              <svg class="theme-icon theme-icon-moon" viewBox="0 0 24 24" fill="none" aria-hidden="true">
                <path d="M20.2 15.2A8.7 8.7 0 0 1 8.8 3.8 8.7 8.7 0 1 0 20.2 15.2Z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/>
              </svg>
              <svg class="theme-icon theme-icon-sun" viewBox="0 0 24 24" fill="none" aria-hidden="true">
                <circle cx="12" cy="12" r="4" stroke="currentColor" stroke-width="1.7"/>
                <path d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32 1.41 1.41M2 12h2m16 0h2M6.34 17.66l-1.41 1.41m14.14-14.14-1.41 1.41" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/>
              </svg>
            </button>

            <!-- Outlined Roll Button Contact Us matching Screenshot 1 -->
            <a href="contact.html" data-nav="contact" class="roll-btn roll-btn-outline roll-btn-sm hidden sm:inline-flex">
              <span class="roll-btn-inner">
                <span class="roll-btn-label" data-i18n="nav.contactUs">Contact Us</span>
                <span class="roll-btn-label roll-btn-duplicate" aria-hidden="true" data-i18n="nav.contactUs">Contact Us</span>
              </span>
            </a>

            <!-- Mobile Menu Toggle -->
            <button type="button" id="mobileNavToggle" class="mobile-nav-toggle" aria-label="Open navigation menu" aria-expanded="false">
              <span class="menu-bars" aria-hidden="true"><span></span><span></span><span></span></span>
            </button>
          </div>
        </div>
      </header>

      <!-- Full-screen Mobile Navigation Drawer -->
      <nav id="mobileNavPanel" class="mobile-nav-panel" aria-label="Mobile Navigation" hidden>
        <div class="mobile-nav-header">
          <a href="index.html" class="brand-dock">
            <span class="brand-mark" aria-hidden="true">
              <svg viewBox="0 0 32 32" fill="none">
                <path d="M16 2.5 28 9.2 16 15.8 4 9.2 16 2.5Z" fill="#F8FAFC"/>
                <path d="m4 12.5 12 6.7 12-6.7v10L16 29 4 22.5v-10Z" fill="#2563EB"/>
              </svg>
            </span>
            <span class="brand-wordmark">CITADEL <span>TRIAD</span></span>
          </a>
          <button type="button" id="mobileNavCloseBtn" class="mobile-nav-close-btn" aria-label="Close navigation menu">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <line x1="18" y1="6" x2="6" y2="18"></line>
              <line x1="6" y1="6" x2="18" y2="18"></line>
            </svg>
          </button>
        </div>

        <div class="mobile-nav-links-wrap">
          <a href="services.html" class="mobile-nav-link font-sinhala-heading" data-i18n="nav.solutions">Services</a>
          <div class="mobile-nav-sublinks">
            <a href="bpo.html" class="mobile-nav-sublink font-sinhala-heading" data-i18n="nav.divisions.bpo">Customer Ops &amp; 24/7 BPO</a>
            <a href="it-solutions.html" class="mobile-nav-sublink font-sinhala-heading" data-i18n="nav.divisions.it">Managed IT &amp; SecOps</a>
            <a href="software.html" class="mobile-nav-sublink font-sinhala-heading" data-i18n="nav.divisions.software">Custom Software &amp; Cloud</a>
            <a href="pos.html" class="mobile-nav-sublink font-sinhala-heading" data-i18n="nav.divisions.pos">Citadel POS (AI Cloud POS)</a>
          </div>
          <a href="industries.html" class="mobile-nav-link font-sinhala-heading" data-i18n="nav.industries">Industries</a>
          <a href="methodology.html" class="mobile-nav-link font-sinhala-heading" data-i18n="nav.methodology">Methodology</a>
          <a href="about.html" class="mobile-nav-link font-sinhala-heading" data-i18n="nav.company">About</a>
          <a href="contact.html" class="mobile-nav-link font-sinhala-heading" data-i18n="nav.contactUs">Contact Us</a>
        </div>

        <div class="pt-4 border-t border-[var(--border-subtle)]">
          <a href="contact.html" class="roll-btn roll-btn-primary w-full text-center">
            <span class="roll-btn-inner">
              <span class="roll-btn-label" data-i18n="nav.contactUs">Contact Us</span>
              <span class="roll-btn-label roll-btn-duplicate" aria-hidden="true" data-i18n="nav.contactUs">Contact Us</span>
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
        <div class="footer-background-stack" aria-hidden="true">
          <img src="assets/images/590915.jpg" alt="" class="footer-background-image footer-background-image-dark" loading="lazy" />
          <img src="assets/images/599396.jpg" alt="" class="footer-background-image footer-background-image-light" loading="lazy" />
          <div class="footer-background-overlay"></div>
          <div class="footer-background-atmosphere"></div>
        </div>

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
              </div>
            </div>
          </div>
        </div>

        <div class="footer-main-container">
          <div class="footer-grid">
            <div class="space-y-3">
              <a href="index.html" class="flex items-center gap-2.5 text-decoration-none">
                <span class="w-7 h-7 rounded-full bg-[#2563EB] flex items-center justify-center text-white">
                  <svg width="14" height="14" viewBox="0 0 32 32" fill="none">
                    <path d="M16 2.5 28 9.2 16 15.8 4 9.2 16 2.5Z" fill="#FFFFFF"/>
                  </svg>
                </span>
                <span class="font-display font-semibold tracking-wider text-sm text-white">CITADEL TRIAD</span>
              </a>
              <p class="text-xs text-slate-400 leading-relaxed font-sinhala-body" data-i18n="footer.brandSummary">
                Dedicated 24/7 support teams, resilient IT infrastructure, and custom software from Colombo, Sri Lanka.
              </p>
              <div class="flex items-center gap-2 text-[11px] font-mono-tech text-emerald-400">
                <span class="live-dot"><span class="live-dot-ping"></span><span class="live-dot-core"></span></span>
                <span data-i18n="footer.statusBadge">COLOMBO HUB // 24/7 ONLINE</span>
              </div>
            </div>

            <div class="space-y-3">
              <div class="footer-col-title font-sinhala-heading" data-i18n="footer.col1Title">01 CX &amp; BPO</div>
              <ul class="footer-links-list font-sinhala-body">
                <li><a href="bpo.html" data-i18n="footer.col1Links.0">Inbound Call Centers</a></li>
                <li><a href="bpo.html" data-i18n="footer.col1Links.1">Outbound &amp; Sales Desks</a></li>
                <li><a href="bpo.html" data-i18n="footer.col1Links.2">Live Chat &amp; Omnichannel</a></li>
                <li><a href="bpo.html" data-i18n="footer.col1Links.3">Back-Office Processing</a></li>
              </ul>
            </div>

            <div class="space-y-3">
              <div class="footer-col-title font-sinhala-heading" data-i18n="footer.col2Title">02 Workforce &amp; Fin</div>
              <ul class="footer-links-list font-sinhala-body">
                <li><a href="bpo.html#workforce-finance" data-i18n="footer.col2Links.0">Dedicated Talent Pods</a></li>
                <li><a href="bpo.html#workforce-finance" data-i18n="footer.col2Links.1">End-to-End HR Operations</a></li>
                <li><a href="bpo.html#workforce-finance" data-i18n="footer.col2Links.2">Background Verification</a></li>
                <li><a href="bpo.html#workforce-finance" data-i18n="footer.col2Links.3">AP/AR Ledger Management</a></li>
              </ul>
            </div>

            <div class="space-y-3">
              <div class="footer-col-title font-sinhala-heading" data-i18n="footer.col3Title">03 IT &amp; Software</div>
              <ul class="footer-links-list font-sinhala-body">
                <li><a href="it-solutions.html" data-i18n="footer.col3Links.0">Managed IT Helpdesk (L1–L3)</a></li>
                <li><a href="it-solutions.html" data-i18n="footer.col3Links.1">Cloud &amp; DevOps (AWS/Azure)</a></li>
                <li><a href="software.html" data-i18n="footer.col3Links.2">Enterprise Web &amp; Mobile</a></li>
                <li><a href="pos.html" data-i18n="footer.col3Links.3">Citadel POS &amp; Smart Terminal</a></li>
              </ul>
            </div>

            <div class="space-y-3">
              <div class="footer-col-title font-sinhala-heading" data-i18n="footer.col4Title">Company</div>
              <ul class="footer-links-list font-sinhala-body">
                <li><a href="about.html" data-i18n="footer.col4Links.0">About Citadel Triad</a></li>
                <li><a href="industries.html" data-i18n="footer.col4Links.2">15 Industry Verticals</a></li>
                <li><a href="methodology.html" data-i18n="footer.col4Links.1">Our Delivery Model</a></li>
                <li><a href="contact.html" data-i18n="footer.col4Links.3">Contact &amp; Scoping Desk</a></li>
              </ul>
            </div>
          </div>

          <div class="footer-bottom-bar">
            <div data-i18n="footer.copyright" class="font-sinhala-body">
              © 2026 Citadel Triad IT, Software &amp; BPO Solutions. Operating 24/7 from Colombo, Sri Lanka.
            </div>
            <div class="flex items-center gap-3 font-sinhala-body text-xs">
              <span data-i18n="footer.complianceBadges.0">ISO/IEC 27001 Aligned</span>
              <span>·</span>
              <span data-i18n="footer.complianceBadges.1">GDPR Compliant</span>
              <span>·</span>
              <span data-i18n="footer.complianceBadges.2">Zero-Trust Security</span>
            </div>
          </div>
        </div>
      </footer>
    `;
  }
}

/**
 * Strict Boot Sequence on DOMContentLoaded:
 * 1. renderChrome(resolvedPageId)
 * 2. initializeLanguage()
 * 3. Motion.init(resolvedPageId)
 */
window.addEventListener('DOMContentLoaded', () => {
  const resolvedPageId = document.querySelector('meta[name="page-id"]')?.content || getResolvedPageKey() || 'home';

  // 1. Render Chrome first
  renderChrome(resolvedPageId);

  // Initialize theme state
  initializeThemeToggle();

  // 2. Apply translations and language
  initializeLanguage();

  // Initialize navigation & page-specific interactions
  initializeSmartNavigation();
  initializeSolutionsDropdown();
  highlightCurrentNav();
  initializeSmoothScroll();
  initializeHeroBackground();
  initializeHeroFeatures();
  initializeIndustries();
  initializeContactForm();

  // 3. Initialize motion controller
  if (typeof window.Motion !== 'undefined' && typeof window.Motion.init === 'function') {
    window.Motion.init(resolvedPageId);
  }
});

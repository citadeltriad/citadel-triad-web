

const THEME_STORAGE_KEY = 'citadel-theme';

const INDUSTRIES_LIST = [
  { name: 'Finance & Accounting', focus: 'AP/AR processing, Xero/QuickBooks bookkeeping, and audit-ready back-office pods.' },
  { name: 'Healthcare', focus: 'Patient scheduling, medical billing support, and HIPAA-aligned IT infrastructure.' },
  { name: 'Retail & E-commerce', focus: '24/7 omnichannel order support, catalog ops, and custom AI-powered Cloud POS.' },
  { name: 'Telecommunications', focus: 'High-volume Tier-1/Tier-2 technical support and subscriber retention outreach.' },
  { name: 'Technology & IT', focus: 'Dedicated engineering pods, QA testing, DevOps, and SaaS customer success.' },
  { name: 'Logistics & Supply Chain', focus: '24/7 dispatch tracking, freight documentation, and IoT fleet portals.' },
  { name: 'Insurance', focus: 'Claims intake processing, policy verification, and structured risk screening.' },
  { name: 'Real Estate', focus: 'Inbound lead qualification, tenant helpdesks, and custom property portals.' },
  { name: 'Education & EdTech', focus: 'Student enrollment desks, LMS administration, and interactive web platforms.' },
  { name: 'Travel & Tourism', focus: 'Multilingual 24/7 booking support, itinerary changes, and non-voice live chat.' },
  { name: 'Banking', focus: 'KYC background verification, compliant document processing, and SecOps.' },
  { name: 'Legal', focus: 'Case file indexing, client intake coordination, and encrypted IT setups.' },
  { name: 'Automotive', focus: 'Dealer support lines, service booking automation, and CRM management.' },
  { name: 'Energy & Utilities', focus: 'Outage response desks, billing inquiries, and field-service software.' },
  { name: 'Media & Entertainment', focus: 'Subscription support, community moderation, and high-traffic web apps.' }
];

const PILLAR_CONTENT = {
  all: {
    verb: 'Engineered as One.',
    cta: 'Explore The Triad',
    desc: 'Citadel Triad builds dedicated 24/7 support teams, resilient IT infrastructure, and custom software from Sri Lanka for fast-moving global businesses.'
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

const pillarOrder = ['all', 'support', 'workforce', 'software'];
let currentPillarIndex = 0;
let hudModeActive = false;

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
  if (format === 'metric-index') return `METRIC ${String(Math.round(value)).padStart(2, '0')}`;
  return String(Math.floor(value));
}

function setMetricsToFinalState(cards) {
  cards.forEach(card => {
    card.querySelectorAll('[data-count-value]').forEach(counter => {
      const target = Number(counter.dataset.countValue);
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

    const nextTheme = theme === 'light' ? 'dark' : 'light';
    const label = `Switch to ${nextTheme} mode`;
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

function initializeSmartNavigation() {
  const header = document.getElementById('siteHeader');
  const mobileNavToggle = document.getElementById('mobileNavToggle');
  if (!header) return;

  let lastScrollY = window.scrollY;
  window.addEventListener('scroll', () => {
    const currentScrollY = window.scrollY;
    const scrollDelta = currentScrollY - lastScrollY;
    const mobileMenuOpen = mobileNavToggle?.getAttribute('aria-expanded') === 'true';

    if (mobileMenuOpen || currentScrollY < 40) {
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
}

function initializeHeroBackground() {
  const frame = document.getElementById('heroBackgroundFrame');
  const images = [
    document.getElementById('heroBackgroundDarkImage'),
    document.getElementById('heroBackgroundLightImage')
  ].filter(image => image instanceof HTMLImageElement);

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

  const q = query.trim().toLowerCase();
  const filtered = INDUSTRIES_LIST.filter(ind =>
    ind.name.toLowerCase().includes(q) || ind.focus.toLowerCase().includes(q)
  );

  if (filtered.length === 0) {
    grid.innerHTML = `<div class="col-span-full text-xs text-slate-500 py-6">No matching industry vertical found. Try searching "Finance", "Healthcare", or "Retail".</div>`;
    return;
  }

  grid.innerHTML = filtered.map((ind, idx) => `
    <div class="bg-[#0F172A] p-4 sm:p-5 rounded-xl border border-slate-800 hover:border-[#2563EB]/60 transition flex flex-col justify-between group">
      <div>
        <div class="font-mono-tech text-[10.5px] text-[#2563EB]">SECTOR ${String(idx + 1).padStart(2, '0')}</div>
        <h4 class="font-display text-base font-medium text-white mt-1">${ind.name}</h4>
        <p class="text-xs text-slate-400 mt-2 leading-relaxed">${ind.focus}</p>
      </div>
      <button type="button" data-industry="${ind.name}" class="industry-inquire-btn mt-4 pt-3 border-t border-slate-800 text-left text-[11px] font-mono-tech text-slate-400 hover:text-[#3B82F6] flex items-center justify-between transition">
        <span>Request Pod →</span>
      </button>
    </div>
  `).join('');

  document.querySelectorAll('.industry-inquire-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const sector = btn.getAttribute('data-industry');
      const msg = document.getElementById('formMessage');
      if (msg) msg.value = `Interested in Citadel Triad operational pods for the ${sector} industry.`;
      scrollToSection('section-contact');
    });
  });
}

// Pillar Switcher Logic in Hero
function setPillar(pillarKey) {
  const data = PILLAR_CONTENT[pillarKey] || PILLAR_CONTENT.all;
  const actionEl = document.getElementById('heroActionPhrase');
  const ctaEl = document.getElementById('heroCtaLabel');
  const descEl = document.getElementById('heroDescription');
  if (actionEl) actionEl.textContent = data.verb;
  if (ctaEl) ctaEl.textContent = data.cta;
  if (descEl) descEl.textContent = data.desc;

  document.querySelectorAll('.pillar-chip').forEach(chip => {
    const isMatch = chip.getAttribute('data-pillar') === pillarKey;
    chip.className = isMatch
      ? 'pillar-chip active px-2.5 py-1 rounded-full text-[11.5px] font-medium bg-[#2563EB] text-white transition'
      : 'pillar-chip px-2.5 py-1 rounded-full text-[11.5px] font-medium bg-white/[0.05] hover:bg-white/[0.1] text-slate-300 transition';
  });
}

// Tactical HUD and Grid Overdrive Toggle
function setHudMode(enable) {
  hudModeActive = enable;
  const frame = document.getElementById('appFrame');

  if (frame) frame.classList.toggle('hud-overdrive-active', hudModeActive);

  // Update toggle button states
  document.querySelectorAll('.hud-mode-btn').forEach(btn => {
    const isBtnOn = btn.getAttribute('data-hud-mode') === 'on';
    const active = (hudModeActive && isBtnOn) || (!hudModeActive && !isBtnOn);
    btn.setAttribute('aria-pressed', String(active));
    if (active) {
      btn.className = 'hud-mode-btn h-[30px] px-3.5 rounded-full bg-[#2563EB] text-white font-medium text-[12px] transition';
    } else {
      btn.className = 'hud-mode-btn h-[30px] px-3.5 rounded-full border border-slate-700 text-slate-300 hover:text-white text-[12px] transition';
    }
  });
}

// Initialize All Listeners on DOM Load
window.addEventListener('DOMContentLoaded', () => {
  initializeThemeToggle();
  initializeSmartNavigation();
  initializeHeroBackground();
  renderIndustries('');
  initializeMetricsAnimation();

  // Nav triggers (Pill Buttons)
  document.querySelectorAll('.nav-trigger').forEach(btn => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      const target = btn.getAttribute('data-target');
      if (target) {
        scrollToSection(target);
      }
      const navKey = btn.getAttribute('data-nav');
      if (navKey) {
        document.querySelectorAll('.primary-nav .nav-pill-item').forEach(item => {
          item.classList.toggle('active', item.getAttribute('data-nav') === navKey);
        });
      }
      closeMobileNavigation();
    });
  });

  const mobileNavToggle = document.getElementById('mobileNavToggle');
  const mobileNavPanel = document.getElementById('mobileNavPanel');
  function closeMobileNavigation() {
    if (!mobileNavToggle || !mobileNavPanel) return;
    mobileNavToggle.setAttribute('aria-expanded', 'false');
    mobileNavToggle.setAttribute('aria-label', 'Open navigation menu');
    mobileNavPanel.hidden = true;
  }

  if (mobileNavToggle && mobileNavPanel) {
    mobileNavToggle.addEventListener('click', (e) => {
      e.stopPropagation();
      const isOpen = mobileNavToggle.getAttribute('aria-expanded') === 'true';
      mobileNavToggle.setAttribute('aria-expanded', String(!isOpen));
      mobileNavToggle.setAttribute('aria-label', isOpen ? 'Open navigation menu' : 'Close navigation menu');
      mobileNavPanel.hidden = isOpen;
      if (!isOpen) document.getElementById('siteHeader')?.classList.remove('is-nav-hidden');
    });

    document.addEventListener('click', (e) => {
      if (!mobileNavPanel.contains(e.target) && !mobileNavToggle.contains(e.target)) {
        closeMobileNavigation();
      }
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') closeMobileNavigation();
    });

    window.addEventListener('resize', () => {
      if (window.innerWidth >= 1024) closeMobileNavigation();
    });
  }

  // Target-based scroll buttons
  document.querySelectorAll('[data-target]:not(.nav-trigger)').forEach(btn => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      scrollToSection(btn.getAttribute('data-target'));
    });
  });

  // Brand home button
  const brandBtn = document.getElementById('brandHomeBtn');
  if (brandBtn) {
    brandBtn.addEventListener('click', (e) => {
      e.preventDefault();
      scrollToSection('hero');
    });
  }

  // Hero Explore Button
  const heroExplore = document.getElementById('heroExploreBtn');
  if (heroExplore) heroExplore.addEventListener('click', () => scrollToSection('section-services'));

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

  // Industry Search Filter
  const industrySearch = document.getElementById('industrySearchInput');
  if (industrySearch) {
    industrySearch.addEventListener('input', (e) => {
      renderIndustries(e.target.value);
    });
  }

  // 3D Layer Hotspots
  document.querySelectorAll('[data-open-service]').forEach(hotspot => {
    hotspot.addEventListener('click', () => {
      scrollToSection('section-services');
    });
  });

  // Tactical HUD / Grid Overdrive Buttons
  document.querySelectorAll('.hud-mode-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      setHudMode(btn.getAttribute('data-hud-mode') === 'on');
    });
  });

  const heroCanvas = document.getElementById('hero');
  const motionPreference = window.matchMedia('(prefers-reduced-motion: reduce)');
  if (heroCanvas && heroCanvas.parentElement) {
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

  // Contact Form Submission & WhatsApp Brief Builder
  const contactForm = document.getElementById('contactForm');
  if (contactForm) {
    contactForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const name = document.getElementById('formName').value.trim();
      const company = document.getElementById('formCompany').value.trim();
      const email = document.getElementById('formEmail').value.trim();
      const service = document.getElementById('formService').value;
      const country = document.getElementById('formCountry').value.trim();
      const message = document.getElementById('formMessage').value.trim();
      const feedback = document.getElementById('formFeedback');
      const waPreview = document.getElementById('whatsappBriefPreview');
      const waLink = document.getElementById('openWhatsAppBtn');

      if (feedback) {
        feedback.textContent = `✓ Consultation brief ready for ${company} (${country})`;
        feedback.classList.remove('hidden');
      }

      const briefText = `Hello Citadel Triad,\n\nI am ${name} from ${company} (${country}).\nEmail: ${email}\nRequirement: ${service}${message ? '\nScope Notes: ' + message : ''}\n\nWe would like to schedule an introductory consultation call.`;

      if (waPreview) {
        waPreview.textContent = briefText;
        document.getElementById('whatsappPreviewBox').classList.remove('hidden');
      }

      if (waLink) {
        waLink.href = `https://wa.me/94770000000?text=${encodeURIComponent(briefText)}`;
      }
    });
  }

  // Copy Brief Button
  const copyBriefBtn = document.getElementById('copyBriefBtn');
  if (copyBriefBtn) {
    copyBriefBtn.addEventListener('click', () => {
      const text = document.getElementById('whatsappBriefPreview').textContent;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).catch(() => {});
      }
      copyBriefBtn.textContent = '✓ Copied';
      setTimeout(() => {
        copyBriefBtn.textContent = 'Copy Brief';
      }, 2000);
    });
  }
});

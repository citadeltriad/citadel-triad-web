/**
 * Citadel POS — Interactive Product Engine (js/pos.js)
 * Manages Industry Module Tabs, Quote Configurator, and Interactive Demo Modal.
 */

(function () {
  'use strict';

  let currentVertical = 'supermarket';
  let outletsCount = 1;
  let terminalsPerOutlet = 1;
  let selectedBundle = 'turnkey';
  let selectedBusinessType = 'supermarket';

  // Demo register state
  let demoCart = [
    { id: 1, name: 'Fresh Milk 1L', price: 480, qty: 2 },
    { id: 2, name: 'Brown Bread 400g', price: 210, qty: 1 }
  ];

  function getLang() {
    return document.documentElement.dataset.lang === 'si' ? 'si' : 'en';
  }

  function getPosTranslations() {
    const lang = getLang();
    return window.EXACT_SITE_TRANSLATIONS?.[lang]?.pos || window.EXACT_SITE_TRANSLATIONS?.en?.pos;
  }

  // ==========================================================================
  // 1. INDUSTRY MODULES TAB CONTROLLER
  // ==========================================================================
  function renderModuleTab(verticalKey) {
    currentVertical = verticalKey;
    const trans = getPosTranslations();
    if (!trans?.modules?.[verticalKey]) return;

    const data = trans.modules[verticalKey];

    // Update active tab buttons
    document.querySelectorAll('.pos-tab-btn').forEach(btn => {
      const match = btn.getAttribute('data-pos-tab') === verticalKey;
      btn.classList.toggle('active', match);
      btn.setAttribute('aria-selected', String(match));
    });

    const contentStage = document.getElementById('posModuleContent');
    if (!contentStage) return;

    contentStage.style.opacity = '0';
    contentStage.style.transform = 'translateY(6px)';

    setTimeout(() => {
      contentStage.innerHTML = `
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start p-6 sm:p-8 lg:p-10">
          <!-- Left Column: Specs & Features -->
          <div class="lg:col-span-7 space-y-6">
            <div>
              <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-[11px] font-mono-tech uppercase font-semibold text-[#3B82F6] bg-[#2563EB]/10 border border-[#2563EB]/25 mb-3 font-sinhala-heading">
                ${data.badge}
              </span>
              <h3 class="font-display text-2xl sm:text-3xl text-white font-medium font-sinhala-heading">
                ${data.title}
              </h3>
              <p class="text-sm text-slate-400 mt-2.5 leading-relaxed font-sinhala-body">
                ${data.desc}
              </p>
            </div>

            <div class="border-t border-slate-800 pt-5">
              <h4 class="text-xs font-mono-tech uppercase tracking-wider text-slate-300 mb-3 font-sinhala-heading">
                Key Workflow Capabilities
              </h4>
              <ul class="space-y-2.5 text-xs text-slate-300 font-sinhala-body">
                <li class="flex items-start gap-2.5">
                  <span class="w-4 h-4 rounded-full bg-[#2563EB]/20 text-[#60A5FA] flex items-center justify-center text-[10px] shrink-0 mt-0.5">✓</span>
                  <span>${data.f1}</span>
                </li>
                <li class="flex items-start gap-2.5">
                  <span class="w-4 h-4 rounded-full bg-[#2563EB]/20 text-[#60A5FA] flex items-center justify-center text-[10px] shrink-0 mt-0.5">✓</span>
                  <span>${data.f2}</span>
                </li>
                <li class="flex items-start gap-2.5">
                  <span class="w-4 h-4 rounded-full bg-[#2563EB]/20 text-[#60A5FA] flex items-center justify-center text-[10px] shrink-0 mt-0.5">✓</span>
                  <span>${data.f3}</span>
                </li>
                <li class="flex items-start gap-2.5">
                  <span class="w-4 h-4 rounded-full bg-[#2563EB]/20 text-[#60A5FA] flex items-center justify-center text-[10px] shrink-0 mt-0.5">✓</span>
                  <span>${data.f4}</span>
                </li>
                <li class="flex items-start gap-2.5">
                  <span class="w-4 h-4 rounded-full bg-[#2563EB]/20 text-[#60A5FA] flex items-center justify-center text-[10px] shrink-0 mt-0.5">✓</span>
                  <span>${data.f5}</span>
                </li>
              </ul>
            </div>
          </div>

          <!-- Right Column: KPI Metric & Recommended Hardware Box -->
          <div class="lg:col-span-5 bg-[#0B111E] p-6 rounded-2xl border border-slate-800 space-y-5">
            <!-- Featured KPI Callout -->
            <div class="bg-gradient-to-br from-[#2563EB]/15 to-[#06B6D4]/10 p-5 rounded-xl border border-blue-500/25">
              <span class="text-[10.5px] font-mono-tech uppercase text-slate-400 font-sinhala-heading">Modules</span>
              <div class="font-display text-4xl text-white font-semibold mt-1 tracking-tight text-[#38BDF8]">
                ${data.kpiValue}
              </div>
              <div class="text-xs text-slate-300 font-medium mt-1 font-sinhala-body">
                ${data.kpiLabel}
              </div>
            </div>

            <!-- Hardware Recommendation -->
            <div class="space-y-2 border-t border-slate-800/80 pt-4">
              <span class="text-[11px] font-mono-tech uppercase text-slate-400 font-sinhala-heading">Suggested hardware</span>
              <p class="text-xs text-slate-300 leading-relaxed font-sinhala-body">
                ${data.hardware}
              </p>
            </div>

            <div class="pt-2">
              <a href="#pos-quote" class="inline-flex items-center justify-center w-full gap-2 px-5 py-3 rounded-xl bg-[#2563EB] hover:bg-[#3B82F6] text-white text-xs font-semibold transition shadow-[0_0_16px_rgba(37,99,235,0.35)] font-sinhala-heading">
                <span>Configure ${data.title} System</span>
                <span>→</span>
              </a>
            </div>
          </div>
        </div>
      `;

      contentStage.style.opacity = '1';
      contentStage.style.transform = 'translateY(0)';
    }, 150);
  }

  function initializeIndustryTabs() {
    const tabButtons = document.querySelectorAll('.pos-tab-btn');
    if (tabButtons.length === 0) return;

    tabButtons.forEach(btn => {
      btn.addEventListener('click', () => {
        const key = btn.getAttribute('data-pos-tab');
        if (key && key !== currentVertical) {
          renderModuleTab(key);
        }
      });
    });

    renderModuleTab('supermarket');
  }

  // ==========================================================================
  // 2. POS QUOTE CONFIGURATOR
  // ==========================================================================
  function updateQuoteSummary() {
    const trans = getPosTranslations()?.quote || {};

    const outletsDisplay = document.getElementById('outletsValDisplay');
    const summaryBranches = document.getElementById('summaryBranchesVal');
    const summaryTerminals = document.getElementById('summaryTerminalsVal');
    const summaryHardware = document.getElementById('summaryHardwareVal');
    const summarySoftware = document.getElementById('summarySoftwareVal');

    const totalTerminals = outletsCount * terminalsPerOutlet;

    if (outletsDisplay) outletsDisplay.textContent = outletsCount >= 50 ? '50+ Branches' : `${outletsCount} ${outletsCount === 1 ? 'Branch' : 'Branches'}`;
    if (summaryBranches) summaryBranches.textContent = outletsCount >= 50 ? '50+ outlets' : `${outletsCount} ${outletsCount === 1 ? 'outlet' : 'outlets'}`;
    if (summaryTerminals) summaryTerminals.textContent = `${totalTerminals} ${totalTerminals === 1 ? 'terminal' : 'terminals'}`;

    if (summaryHardware) {
      summaryHardware.textContent = selectedBundle === 'turnkey'
        ? (trans.bundleFullKit || 'Turnkey Hardware Kit + Software')
        : (trans.bundleSoftwareOnly || 'Software Only (Own Hardware)');
    }

    if (summarySoftware) {
      summarySoftware.textContent = outletsCount > 1 ? `Citadel POS (${outletsCount} outlets)` : 'Citadel POS';
    }
  }

  function initializeQuoteConfigurator() {
    const outletsSlider = document.getElementById('posOutletsSlider');
    const terminalsSelect = document.getElementById('posTerminalsSelect');
    const businessTypeSelect = document.getElementById('posBusinessTypeSelect');
    const bundleButtons = document.querySelectorAll('.pos-bundle-btn');
    const quoteForm = document.getElementById('posQuoteForm');

    if (!quoteForm) return;

    if (outletsSlider) {
      outletsSlider.addEventListener('input', (e) => {
        outletsCount = Number(e.target.value);
        updateQuoteSummary();
      });
    }

    if (terminalsSelect) {
      terminalsSelect.addEventListener('change', (e) => {
        terminalsPerOutlet = Number(e.target.value);
        updateQuoteSummary();
      });
    }

    if (businessTypeSelect) {
      businessTypeSelect.addEventListener('change', (e) => {
        selectedBusinessType = e.target.value;
      });
    }

    bundleButtons.forEach(btn => {
      btn.addEventListener('click', () => {
        bundleButtons.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        selectedBundle = btn.getAttribute('data-bundle') || 'turnkey';
        updateQuoteSummary();
      });
    });

    updateQuoteSummary();

    // Form submission
    quoteForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const name = document.getElementById('posFormName')?.value.trim() || '';
      const company = document.getElementById('posFormCompany')?.value.trim() || '';
      const email = document.getElementById('posFormEmail')?.value.trim() || '';
      const phone = document.getElementById('posFormPhone')?.value.trim() || '';
      const city = document.getElementById('posFormCity')?.value.trim() || '';

      const totalTerminals = outletsCount * terminalsPerOutlet;
      const bundleText = selectedBundle === 'turnkey' ? 'Full Turnkey Hardware Kit + Cloud Software' : 'Software Only (Bring Own Hardware)';

      const briefText = [
        'Hello Citadel IT Solutions (Citadel POS),',
        '',
        `I would like to request an official quotation for Citadel POS.`,
        `Client: ${name} (${company})`,
        `Location: ${city}`,
        `Contact Phone / WhatsApp: ${phone}`,
        `Email: ${email}`,
        `Business Vertical: ${selectedBusinessType.toUpperCase()}`,
        `Branches / Outlets: ${outletsCount}`,
        `Terminals per Branch: ${terminalsPerOutlet} (Total Terminals: ${totalTerminals})`,
        `Package Preference: ${bundleText}`,
        '',
        'Please provide pricing schedule and schedule a system demonstration.'
      ].join('\n');

      const previewBox = document.getElementById('posWhatsappPreviewBox');
      const previewText = document.getElementById('posWhatsappBriefPreview');
      const whatsappLink = document.getElementById('posOpenWhatsAppBtn');

      if (previewText) previewText.textContent = briefText;
      if (previewBox) previewBox.classList.remove('hidden');
      if (whatsappLink) {
        whatsappLink.href = citadelWhatsAppUrl(briefText);
      }

      previewBox?.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });

    const copyBtn = document.getElementById('posCopyBriefBtn');
    if (copyBtn) {
      copyBtn.addEventListener('click', async () => {
        const text = document.getElementById('posWhatsappBriefPreview')?.textContent || '';
        if (navigator.clipboard?.writeText) {
          await navigator.clipboard.writeText(text);
          copyBtn.textContent = '✓ Copied';
          setTimeout(() => { copyBtn.textContent = 'Copy Brief'; }, 2000);
        }
      });
    }
  }

  // ==========================================================================
  // 3. INTERACTIVE DEMO MODAL CONTROLLER
  // ==========================================================================
  function renderDemoCart() {
    const cartContainer = document.getElementById('demoCartItems');
    const subtotalEl = document.getElementById('demoSubtotal');
    const totalEl = document.getElementById('demoTotal');
    if (!cartContainer) return;

    if (demoCart.length === 0) {
      cartContainer.innerHTML = '<div class="text-xs text-slate-500 py-4 text-center">Cart is empty. Click catalog items above to add.</div>';
      if (subtotalEl) subtotalEl.textContent = 'Rs. 0';
      if (totalEl) totalEl.textContent = 'Rs. 0';
      return;
    }

    let subtotal = 0;
    cartContainer.innerHTML = demoCart.map((item, idx) => {
      const lineTotal = item.price * item.qty;
      subtotal += lineTotal;
      return `
        <div class="flex items-center justify-between py-1.5 border-b border-slate-800 text-xs">
          <div class="flex items-center gap-2">
            <span class="w-5 h-5 rounded bg-blue-500/20 text-[#60A5FA] font-mono-tech flex items-center justify-center text-[10px]">${item.qty}x</span>
            <span class="text-slate-200">${item.name}</span>
          </div>
          <div class="flex items-center gap-3">
            <span class="font-mono-tech text-slate-300">Rs. ${lineTotal.toLocaleString()}</span>
            <button type="button" data-demo-remove="${idx}" class="text-red-400 hover:text-red-300 text-xs" title="Remove">✕</button>
          </div>
        </div>
      `;
    }).join('');

    if (subtotalEl) subtotalEl.textContent = `Rs. ${subtotal.toLocaleString()}`;
    if (totalEl) totalEl.textContent = `Rs. ${subtotal.toLocaleString()}`;

    // Remove buttons
    cartContainer.querySelectorAll('[data-demo-remove]').forEach(btn => {
      btn.addEventListener('click', () => {
        const index = Number(btn.getAttribute('data-demo-remove'));
        demoCart.splice(index, 1);
        renderDemoCart();
      });
    });
  }

  function initializeDemoModal() {
    const modal = document.getElementById('demoModal');
    if (!modal) return;

    const openButtons = document.querySelectorAll('[data-open-demo]');
    const closeButtons = modal.querySelectorAll('[data-close-demo]');
    const closeBtn = document.getElementById('demoCloseBtn');
    let lastActiveElement = null;

    const openModal = (e) => {
      lastActiveElement = e?.currentTarget || document.activeElement;
      modal.classList.add('is-active');
      document.body.style.overflow = 'hidden';
      renderDemoCart();
      setTimeout(() => {
        closeBtn?.focus();
      }, 50);
    };

    const closeModal = () => {
      modal.classList.remove('is-active');
      document.body.style.overflow = '';
      if (lastActiveElement && typeof lastActiveElement.focus === 'function') {
        lastActiveElement.focus();
      }
    };

    openButtons.forEach(btn => btn.addEventListener('click', openModal));
    closeButtons.forEach(btn => btn.addEventListener('click', closeModal));

    modal.addEventListener('click', (e) => {
      if (e.target === modal) closeModal();
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && modal.classList.contains('is-active')) {
        closeModal();
      }
    });

    // Catalog items click to add
    document.querySelectorAll('[data-demo-add]').forEach(btn => {
      btn.addEventListener('click', () => {
        const id = Number(btn.getAttribute('data-demo-id'));
        const name = btn.getAttribute('data-demo-name');
        const price = Number(btn.getAttribute('data-demo-price'));

        const existing = demoCart.find(i => i.id === id);
        if (existing) {
          existing.qty += 1;
        } else {
          demoCart.push({ id, name, price, qty: 1 });
        }
        renderDemoCart();
      });
    });

    // Simulated Print Receipt Button
    const printBtn = document.getElementById('demoPrintReceiptBtn');
    const receiptBox = document.getElementById('demoReceiptBox');
    if (printBtn && receiptBox) {
      printBtn.addEventListener('click', () => {
        receiptBox.classList.remove('hidden');
        receiptBox.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      });
    }

    const clearCartBtn = document.getElementById('demoClearCartBtn');
    if (clearCartBtn) {
      clearCartBtn.addEventListener('click', () => {
        demoCart = [];
        renderDemoCart();
      });
    }
  }

  // ==========================================================================
  // INITIALIZATION
  // ==========================================================================
  window.addEventListener('DOMContentLoaded', () => {
    initializeIndustryTabs();
    initializeQuoteConfigurator();
    initializeDemoModal();

    // Re-render tabs on language switch button click
    document.querySelectorAll('[data-language-choice]').forEach(btn => {
      btn.addEventListener('click', () => {
        setTimeout(() => {
          renderModuleTab(currentVertical);
          updateQuoteSummary();
        }, 150);
      });
    });
  });
})();

/**
 * Citadel Triad — 15 Global Industries Architecture Engine (js/industries.js)
 * Manages Category Filter Pills, Keyword Search, Compliance Badging, and POS Cross-Linking.
 */

(function () {
  'use strict';

  let currentCategory = 'all';
  let currentSearchQuery = '';

  const SECTOR_METADATA = [
    {
      category: 'finance-legal',
      compliance: [],
      opsCoverage: 'AP/AR Bookkeeping, Daily Ledger Recs, Statutory Filings'
    },
    {
      category: 'ops-health',
      compliance: [],
      opsCoverage: 'Medical Billing Desks, Patient Care Coordination, EHR Audits'
    },
    {
      category: 'retail-consumer',
      compliance: ['SSL 256'],
      opsCoverage: 'Omnichannel CX, Order Dispute Mediation, Catalog Cleansing',
      hasPosLink: true
    },
    {
      category: 'tech-media',
      compliance: ['NOC 24/7'],
      opsCoverage: 'L1–L3 Subscriber Helpdesk, Network Telemetry, SIM Onboarding'
    },
    {
      category: 'tech-media',
      compliance: ['AWS/Azure'],
      opsCoverage: 'Managed IT Helpdesk, Cloud DevOps, Zero-Trust SecOps'
    },
    {
      category: 'ops-health',
      compliance: ['GPS Telemetry', 'EDI'],
      opsCoverage: 'Fleet Dispatch Desks, Real-Time Tracking, Inventory Reconciliations'
    },
    {
      category: 'finance-legal',
      compliance: ['Fraud Shield'],
      opsCoverage: 'Claims Triage, Policy Administration, First Notice of Loss'
    },
    {
      category: 'retail-consumer',
      compliance: ['AML/KYC'],
      opsCoverage: 'Tenant Inquiries, Lease Audits, Property Management Back-Office'
    },
    {
      category: 'tech-media',
      compliance: ['FERPA-Aligned', 'COPPA'],
      opsCoverage: 'Admissions Helpdesk, Student Query Mediation, LMS Support'
    },
    {
      category: 'retail-consumer',
      compliance: ['IATA-Aligned'],
      opsCoverage: '24/7 Flight/Hotel Reservations, Itinerary Changes, VIP Concierge'
    },
    {
      category: 'finance-legal',
      compliance: ['AML/KYC'],
      opsCoverage: 'Card Fraud Triage, Account Verification, Tier-1 Inbound Calls'
    },
    {
      category: 'finance-legal',
      compliance: ['Attorney-Client Priv'],
      opsCoverage: 'Legal Document Scrubbing, Case Filing Support, Transcription'
    },
    {
      category: 'retail-consumer',
      compliance: ['Dealer CRM'],
      opsCoverage: 'Dealership Lead Follow-up, Service Appointments, Warranty Claims'
    },
    {
      category: 'ops-health',
      compliance: ['Critical Infra'],
      opsCoverage: 'Smart Meter Ingestion, Emergency Dispatch Desks, Ledger Recs'
    },
    {
      category: 'tech-media',
      compliance: ['DMCA', 'Trust & Safety'],
      opsCoverage: '24/7 Live Content Moderation, Copyright Tagging, Audience Desk'
    }
  ];

  function getLang() {
    return document.documentElement.dataset.lang === 'si' ? 'si' : 'en';
  }

  function renderSectorGrid() {
    const grid = document.getElementById('industriesGrid');
    if (!grid) return;

    const lang = getLang();
    const trans = window.EXACT_SITE_TRANSLATIONS || {};
    const sectors = trans[lang]?.industriesSection?.sectors || trans.en?.industriesSection?.sectors || [];
    const enSectors = trans.en?.industriesSection?.sectors || [];
    const siSectors = trans.si?.industriesSection?.sectors || [];

    const query = currentSearchQuery.trim().toLowerCase();

    const filtered = sectors
      .map((sec, idx) => ({
        ...sec,
        index: idx,
        meta: SECTOR_METADATA[idx] || {},
        en: enSectors[idx] || sec,
        si: siSectors[idx] || sec
      }))
      .filter(item => {
        // Category check
        if (currentCategory !== 'all' && item.meta.category !== currentCategory) {
          return false;
        }

        // Keyword search check across English, Sinhala, title, and desc
        if (!query) return true;

        const matchesEn = item.en.title.toLowerCase().includes(query) || item.en.desc.toLowerCase().includes(query);
        const matchesSi = item.si.title.toLowerCase().includes(query) || item.si.desc.toLowerCase().includes(query);
        const matchesCurrent = item.title.toLowerCase().includes(query) || item.desc.toLowerCase().includes(query);
        const matchesBadge = item.badge.toLowerCase().includes(query);

        return matchesEn || matchesSi || matchesCurrent || matchesBadge;
      });

    if (filtered.length === 0) {
      grid.innerHTML = `
        <div class="col-span-full text-center py-12 text-slate-500 font-mono-tech text-xs">
          No industry specializations matching "${currentSearchQuery}". Try clearing filters.
        </div>
      `;
      return;
    }

    grid.innerHTML = filtered.map(item => {
      const complianceBadges = (item.meta.compliance || [])
        .map(c => `<span class="ind-compliance-tag">${c}</span>`)
        .join('');

      const posLinkHtml = item.meta.hasPosLink
        ? `
          <a href="pos.html" class="ind-pos-crosslink">
            <span>Explore Citadel POS</span>
            <span>→</span>
          </a>
        `
        : '';

      const requestCtaText = lang === 'si' ? 'කණ්ඩායමක් ඉල්ලන්න →' : 'Request Pod →';

      return `
        <div class="ind-sector-card group">
          <div class="space-y-3">
            <div class="flex items-center justify-between">
              <span class="font-mono-tech text-[10.5px] text-[#3B82F6] font-semibold">${item.badge}</span>
              <div class="flex items-center gap-1">${complianceBadges}</div>
            </div>

            <h3 class="font-display text-lg text-white font-semibold font-sinhala-heading group-hover:text-[#38BDF8] transition">
              ${item.title}
            </h3>

            <p class="text-xs text-slate-400 leading-relaxed font-sinhala-body">
              ${item.desc}
            </p>

            <div class="pt-2 border-t border-slate-800/80">
              <span class="text-[10px] font-mono-tech text-slate-500 uppercase tracking-wider">Operational Focus</span>
              <div class="text-[11px] text-slate-300 font-mono-tech mt-0.5">
                ${item.meta.opsCoverage || 'Dedicated 24/7 Support & Infrastructure Pods'}
              </div>
            </div>
          </div>

          <div class="mt-5 pt-3 border-t border-slate-800 flex items-center justify-between gap-2">
            <a href="contact.html?sector=${encodeURIComponent(item.en.title)}" class="text-xs font-mono-tech font-semibold text-[#38BDF8] hover:text-white transition">
              ${requestCtaText}
            </a>
            ${posLinkHtml}
          </div>
        </div>
      `;
    }).join('');
  }

  function initializeIndustryControls() {
    const filterButtons = document.querySelectorAll('.ind-filter-btn');
    const searchInput = document.getElementById('industrySearchInput');

    filterButtons.forEach(btn => {
      btn.addEventListener('click', () => {
        filterButtons.forEach(b => {
          b.classList.remove('active');
          b.setAttribute('aria-selected', 'false');
        });
        btn.classList.add('active');
        btn.setAttribute('aria-selected', 'true');

        currentCategory = btn.getAttribute('data-ind-cat') || 'all';
        renderSectorGrid();
      });
    });

    if (searchInput) {
      searchInput.addEventListener('input', (e) => {
        currentSearchQuery = e.target.value;
        renderSectorGrid();
      });
    }

    renderSectorGrid();
  }

  window.addEventListener('DOMContentLoaded', () => {
    initializeIndustryControls();

    document.querySelectorAll('[data-language-choice]').forEach(btn => {
      btn.addEventListener('click', () => {
        setTimeout(renderSectorGrid, 150);
      });
    });
  });
})();

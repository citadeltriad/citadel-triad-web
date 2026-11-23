/**
 * Citadel Triad — CX, Workforce & Finance Pods Interactive Engine (js/bpo.js)
 * Manages Follow-the-Sun Visualizer, Dedicated Pod Calculator, and WhatsApp Brief Generator.
 */

(function () {
  'use strict';

  let podRole = 'cx';
  let podSize = 5;
  let podCoverage = '24/7';

  function getLang() {
    return document.documentElement.dataset.lang === 'si' ? 'si' : 'en';
  }

  function getBpoTranslations() {
    const lang = getLang();
    return window.EXACT_SITE_TRANSLATIONS?.[lang]?.bpo || window.EXACT_SITE_TRANSLATIONS?.en?.bpo;
  }

  function updatePodSummary() {
    const trans = getBpoTranslations()?.calculator || {};

    const sizeDisplay = document.getElementById('bpoSizeValDisplay');
    const summaryRole = document.getElementById('summaryRoleVal');
    const summarySize = document.getElementById('summarySizeVal');
    const summaryCoverage = document.getElementById('summaryCoverageVal');

    if (sizeDisplay) {
      sizeDisplay.textContent = podSize >= 50 ? '50+ Specialists' : `${podSize} Specialists`;
    }
    if (summarySize) {
      summarySize.textContent = podSize >= 50 ? '50+ Dedicated Specialists' : `${podSize} Dedicated Specialists`;
    }

    if (summaryRole) {
      const roleMap = {
        cx: trans.roleCX || 'Customer Support & Helpdesk Pod',
        bo: trans.roleBO || 'Back-Office & Document Processing Pod',
        finance: trans.roleFinance || 'Finance, AP/AR & Bookkeeping Pod',
        hybrid: trans.roleHybrid || 'Hybrid Frontline & Finance Squad'
      };
      summaryRole.textContent = roleMap[podRole] || roleMap.cx;
    }

    if (summaryCoverage) {
      const covMap = {
        '8/5': trans.cov8 || '8/5 Business Hours (Standard)',
        '16/5': trans.cov16 || '16/5 Extended Multi-Shift',
        '24/7': trans.cov24 || '24/7/365 Follow-the-Sun Continuous'
      };
      summaryCoverage.textContent = covMap[podCoverage] || covMap['24/7'];
    }
  }

  function initializePodCalculator() {
    const roleSelect = document.getElementById('bpoRoleSelect');
    const sizeSlider = document.getElementById('bpoSizeSlider');
    const covSelect = document.getElementById('bpoCoverageSelect');
    const podForm = document.getElementById('bpoPodForm');

    if (!podForm) return;

    if (roleSelect) {
      roleSelect.addEventListener('change', (e) => {
        podRole = e.target.value;
        updatePodSummary();
      });
    }

    if (sizeSlider) {
      sizeSlider.addEventListener('input', (e) => {
        podSize = Number(e.target.value);
        updatePodSummary();
      });
    }

    if (covSelect) {
      covSelect.addEventListener('change', (e) => {
        podCoverage = e.target.value;
        updatePodSummary();
      });
    }

    updatePodSummary();

    podForm.addEventListener('submit', (e) => {
      e.preventDefault();

      const name = document.getElementById('bpoFormName')?.value.trim() || '';
      const company = document.getElementById('bpoFormCompany')?.value.trim() || '';
      const email = document.getElementById('bpoFormEmail')?.value.trim() || '';
      const phone = document.getElementById('bpoFormPhone')?.value.trim() || '';
      const notes = document.getElementById('bpoFormNotes')?.value.trim() || 'No additional software stack specified.';

      const roleText = document.getElementById('summaryRoleVal')?.textContent || podRole;
      const covText = document.getElementById('summaryCoverageVal')?.textContent || podCoverage;

      const briefLines = [
        'Hello Citadel Triad (BPO, Manpower & Finance Pods Desk),',
        '',
        'I would like to request a quotation for a dedicated remote operations pod.',
        `Client: ${name} (${company})`,
        `Work Email: ${email}`,
        `Phone / WhatsApp: ${phone}`,
        `Pod Type: ${roleText}`,
        `Team Size: ${podSize} Dedicated Specialists`,
        `Coverage Window: ${covText}`,
        '',
        'Notes & Software Requirements:',
        notes,
        '',
        'Please provide pod rate cards and initiate talent profile reviews.'
      ];

      const briefText = briefLines.join('\n');

      const previewBox = document.getElementById('bpoWhatsappPreviewBox');
      const previewPre = document.getElementById('bpoWhatsappBriefPreview');
      const whatsappBtn = document.getElementById('bpoOpenWhatsAppBtn');

      if (previewPre) previewPre.textContent = briefText;
      if (previewBox) previewBox.classList.remove('hidden');
      if (whatsappBtn) {
        whatsappBtn.href = `https://wa.me/94770000000?text=${encodeURIComponent(briefText)}`;
      }

      previewBox?.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });

    const copyBtn = document.getElementById('bpoCopyBriefBtn');
    if (copyBtn) {
      copyBtn.addEventListener('click', async () => {
        const text = document.getElementById('bpoWhatsappBriefPreview')?.textContent || '';
        if (navigator.clipboard?.writeText) {
          await navigator.clipboard.writeText(text);
          const original = copyBtn.textContent;
          copyBtn.textContent = '✓ Copied';
          setTimeout(() => { copyBtn.textContent = original; }, 2000);
        }
      });
    }
  }

  window.addEventListener('DOMContentLoaded', () => {
    initializePodCalculator();

    document.querySelectorAll('[data-language-choice]').forEach(btn => {
      btn.addEventListener('click', () => {
        setTimeout(updatePodSummary, 150);
      });
    });
  });
})();

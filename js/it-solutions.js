/**
 * Citadel Triad — Managed IT & SecOps Interactive Engine (js/it-solutions.js)
 * Manages Infrastructure Readiness Checklist, SLA Plan Selection, and Audit Brief Generator.
 */

(function () {
  'use strict';

  function getLang() {
    return document.documentElement.dataset.lang === 'si' ? 'si' : 'en';
  }

  function getItTranslations() {
    const lang = getLang();
    return window.EXACT_SITE_TRANSLATIONS?.[lang]?.itSolutions || window.EXACT_SITE_TRANSLATIONS?.en?.itSolutions;
  }

  function initializeChecklistPills() {
    // Pill selection styling
    document.querySelectorAll('.it-check-pill').forEach(pill => {
      const input = pill.querySelector('input');
      if (!input) return;

      const updateState = () => {
        if (input.type === 'radio') {
          const name = input.name;
          document.querySelectorAll(`input[name="${name}"]`).forEach(radio => {
            radio.closest('.it-check-pill')?.classList.toggle('is-selected', radio.checked);
          });
        } else {
          pill.classList.toggle('is-selected', input.checked);
        }
      };

      input.addEventListener('change', updateState);
      updateState();
    });

    // Quick select buttons from SLA table
    document.querySelectorAll('[data-select-sla]').forEach(btn => {
      btn.addEventListener('click', (e) => {
        e.preventDefault();
        const tier = btn.getAttribute('data-select-sla');
        const auditSection = document.getElementById('it-audit');
        if (auditSection) {
          auditSection.scrollIntoView({ behavior: 'smooth' });
          const slaField = document.getElementById('itFormSelectedSla');
          if (slaField) slaField.value = tier;
        }
      });
    });
  }

  function initializeAuditForm() {
    const form = document.getElementById('itAuditForm');
    if (!form) return;

    form.addEventListener('submit', (e) => {
      e.preventDefault();

      const name = document.getElementById('itFormName')?.value.trim() || '';
      const company = document.getElementById('itFormCompany')?.value.trim() || '';
      const email = document.getElementById('itFormEmail')?.value.trim() || '';
      const phone = document.getElementById('itFormPhone')?.value.trim() || '';
      const selectedSla = document.getElementById('itFormSelectedSla')?.value || '24/7 Enterprise Pod';

      // Collect checked environment
      const envRadio = document.querySelector('input[name="itEnv"]:checked');
      const envVal = envRadio ? envRadio.value : 'Cloud';

      // Collect checked scale
      const scaleRadio = document.querySelector('input[name="itScale"]:checked');
      const scaleVal = scaleRadio ? scaleRadio.value : '50 - 249 Endpoints';

      // Collect checked priorities
      const checkedPains = [];
      document.querySelectorAll('input[name="itPain"]:checked').forEach(cb => {
        checkedPains.push(cb.value);
      });

      const briefLines = [
        'Hello Citadel Triad (Managed IT & SecOps Solutions Desk),',
        '',
        'I would like to request an Infrastructure Readiness Assessment & Technical Audit.',
        `Contact: ${name} (${company})`,
        `Corporate Email: ${email}`,
        `Phone / WhatsApp: ${phone}`,
        `Preferred SLA Tier: ${selectedSla}`,
        `Primary Infrastructure: ${envVal}`,
        `Scale / Endpoints: ${scaleVal}`,
        `Current Priorities & Vulnerabilities: ${checkedPains.length > 0 ? checkedPains.join(', ') : 'General Security & Performance Review'}`,
        '',
        'Please advise on audit scheduling and initial assessment steps.'
      ];

      const briefText = briefLines.join('\n');

      const previewBox = document.getElementById('itWhatsappPreviewBox');
      const previewPre = document.getElementById('itWhatsappBriefPreview');
      const whatsappBtn = document.getElementById('itOpenWhatsAppBtn');

      if (previewPre) previewPre.textContent = briefText;
      if (previewBox) previewBox.classList.remove('hidden');
      if (whatsappBtn) {
        whatsappBtn.href = `https://wa.me/94770000000?text=${encodeURIComponent(briefText)}`;
      }

      previewBox?.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });

    const copyBtn = document.getElementById('itCopyBriefBtn');
    if (copyBtn) {
      copyBtn.addEventListener('click', async () => {
        const text = document.getElementById('itWhatsappBriefPreview')?.textContent || '';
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
    initializeChecklistPills();
    initializeAuditForm();
  });
})();

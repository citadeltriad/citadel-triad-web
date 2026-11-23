/**
 * Citadel Triad — Custom Software & Engineering Interactive Engine (js/software.js)
 * Manages Tech Stack Matrix Filtering and Project Scoping Brief Generator.
 */

(function () {
  'use strict';

  function initializeStackFilter() {
    const filterButtons = document.querySelectorAll('.soft-stack-btn');
    const techCards = document.querySelectorAll('.soft-tech-card');

    if (filterButtons.length === 0 || techCards.length === 0) return;

    filterButtons.forEach(btn => {
      btn.addEventListener('click', () => {
        const category = btn.getAttribute('data-stack-filter');

        filterButtons.forEach(b => {
          b.classList.remove('active');
          b.setAttribute('aria-selected', 'false');
        });
        btn.classList.add('active');
        btn.setAttribute('aria-selected', 'true');

        techCards.forEach(card => {
          const cardCat = card.getAttribute('data-tech-cat') || '';
          const match = category === 'all' || cardCat.includes(category);

          if (match) {
            card.style.display = 'flex';
            setTimeout(() => {
              card.style.opacity = '1';
              card.style.transform = 'translateY(0) scale(1)';
            }, 30);
          } else {
            card.style.opacity = '0';
            card.style.transform = 'translateY(4px) scale(0.98)';
            setTimeout(() => {
              card.style.display = 'none';
            }, 180);
          }
        });
      });
    });
  }

  function initializeScopeForm() {
    const form = document.getElementById('softScopeForm');
    if (!form) return;

    form.addEventListener('submit', (e) => {
      e.preventDefault();

      const name = document.getElementById('softFormName')?.value.trim() || '';
      const company = document.getElementById('softFormCompany')?.value.trim() || '';
      const email = document.getElementById('softFormEmail')?.value.trim() || '';
      const phone = document.getElementById('softFormPhone')?.value.trim() || '';
      const type = document.getElementById('softFormType')?.value || 'Custom Web Application / SaaS';
      const timeline = document.getElementById('softFormTimeline')?.value || 'Standard Production (2 – 4 Months)';
      const budget = document.getElementById('softFormBudget')?.value || 'To Be Scoped';
      const details = document.getElementById('softFormDetails')?.value.trim() || 'No additional details provided.';

      const briefLines = [
        'Hello Citadel Triad (Custom Software & Engineering Pod),',
        '',
        'I would like to scope a software engineering project.',
        `Client: ${name} (${company})`,
        `Work Email: ${email}`,
        `Phone / WhatsApp: ${phone}`,
        `Project Category: ${type}`,
        `Expected Timeline: ${timeline}`,
        `Estimated Budget Band: ${budget}`,
        '',
        'Project Goal & Scope Notes:',
        details,
        '',
        'Please schedule an initial technical discovery session.'
      ];

      const briefText = briefLines.join('\n');

      const previewBox = document.getElementById('softWhatsappPreviewBox');
      const previewPre = document.getElementById('softWhatsappBriefPreview');
      const whatsappBtn = document.getElementById('softOpenWhatsAppBtn');

      if (previewPre) previewPre.textContent = briefText;
      if (previewBox) previewBox.classList.remove('hidden');
      if (whatsappBtn) {
        whatsappBtn.href = `https://wa.me/94770000000?text=${encodeURIComponent(briefText)}`;
      }

      previewBox?.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });

    const copyBtn = document.getElementById('softCopyBriefBtn');
    if (copyBtn) {
      copyBtn.addEventListener('click', async () => {
        const text = document.getElementById('softWhatsappBriefPreview')?.textContent || '';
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
    initializeStackFilter();
    initializeScopeForm();
  });
})();

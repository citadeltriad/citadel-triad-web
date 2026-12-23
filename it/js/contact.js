/* Contact form: builds a message and opens it in WhatsApp or the visitor's
   email app. Nothing is sent to or stored on this website. */
(function () {
  var form = document.getElementById('enquiryForm');
  if (!form) return;

  function lang() { return document.documentElement.dataset.lang === 'si' ? 'si' : 'en'; }
  function t(key, fallback) {
    try {
      var v = key.split('.').reduce(function (o, k) { return o && o[k]; }, window.EXACT_SITE_TRANSLATIONS[lang()]);
      return typeof v === 'string' ? v : fallback;
    } catch (e) { return fallback; }
  }
  function contact() { return window.CITADEL_CONTACT || { whatsapp: '94762441238', email: 'hello@citadeltriad.com' }; }

  var nameEl = document.getElementById('enqName');
  var companyEl = document.getElementById('enqCompany');
  var topicEl = document.getElementById('enqTopic');
  var msgEl = document.getElementById('enqMessage');
  var errEl = document.getElementById('enqError');

  // Pre-select a topic from ?topic=pos etc.
  try {
    var params = new URLSearchParams(location.search);
    var q = params.get('topic') || params.get('service');
    if (q) {
      q = q.toLowerCase();
      for (var i = 0; i < topicEl.options.length; i++) {
        if (topicEl.options[i].value.toLowerCase().indexOf(q) !== -1) { topicEl.selectedIndex = i; break; }
      }
    }
  } catch (e) {}

  function valid() {
    var ok = true;
    [nameEl, msgEl].forEach(function (el) {
      var bad = el.value.trim().length < 2;
      if (bad) { el.setAttribute('aria-invalid', 'true'); ok = false; } else { el.removeAttribute('aria-invalid'); }
    });
    errEl.hidden = ok;
    if (!ok) (nameEl.value.trim().length < 2 ? nameEl : msgEl).focus();
    return ok;
  }

  function body() {
    var topic = topicEl.options[topicEl.selectedIndex];
    var lines = [
      t('chrome.contact.waGreeting', 'Hello Citadel, I am contacting you from your website.'),
      '',
      t('chrome.contact.waName', 'Name') + ': ' + nameEl.value.trim()
    ];
    if (companyEl.value.trim()) lines.push(t('chrome.contact.waCompany', 'Business') + ': ' + companyEl.value.trim());
    lines.push(t('chrome.contact.waTopic', 'Topic') + ': ' + (topic ? topic.textContent.trim() : ''));
    lines.push('', msgEl.value.trim());
    return lines.join('\n');
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!valid()) return;
    window.open('https://wa.me/' + contact().whatsapp + '?text=' + encodeURIComponent(body()), '_blank', 'noopener');
  });

  var emailBtn = form.querySelector('[data-send="email"]');
  if (emailBtn) emailBtn.addEventListener('click', function () {
    if (!valid()) return;
    var topic = topicEl.options[topicEl.selectedIndex];
    var subject = t('chrome.contact.emailSubject', 'Website enquiry') + (topic ? ': ' + topic.textContent.trim() : '');
    location.href = 'mailto:' + contact().email + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body());
  });

  [nameEl, msgEl].forEach(function (el) {
    el.addEventListener('input', function () { el.removeAttribute('aria-invalid'); errEl.hidden = true; });
  });
})();

/* ==========================================================================
   CITADEL POS — PAGE SCRIPT
   js/pos.js  (loaded after js/app.js)

   1. Quote form defaults + mobile sticky CTA (existing behaviour)
   2. Scroll-drawn process line + showcase parallax
   3. Isometric clay-render POS world (three.js r128, lazy, procedural)
        - orthographic true-iso camera, soft studio shadows
        - hub terminal on a pale platform with a red accent ring
        - 10 satellites joined by rounded white pipes
        - data packets, idle float, gear spin, card bob
        - raycast hover lift + i18n'd HTML tooltips, click pop / sale
        - pointer parallax, drag yaw (mouse only), scroll fade
        - theme-aware palette, paused offscreen, disposed on pagehide
        - static SVG fallback for no-WebGL / reduced motion / perf-lite
   ========================================================================== */
(function () {
  'use strict';

  var docEl = document.documentElement;
  var page = document.querySelector('.pos-page');
  var host = document.getElementById('posScene');
  var stageInner = document.getElementById('posStageInner');
  var hero = document.getElementById('posHero');
  var demoBtn = document.getElementById('posDemoOrderBtn');
  var reducedQuery = window.matchMedia ? window.matchMedia('(prefers-reduced-motion: reduce)') : null;
  var POS_WHATSAPP_NUMBER = '94762441238';
  var POS_WHATSAPP_TEXT = "Hello Citadel Triad, I'd like to know more about Citadel POS.";

  /* Still-poster mode: renders the scene once at its final pose so the build can
     save assets/images/pos-hero-*.webp. Never used by visitors. */
  var POSTER_MATCH = /[?&]poster=(light|dark)/.exec(window.location.search);
  var POSTER = POSTER_MATCH ? POSTER_MATCH[1] : null;
  var POSTER_W = POSTER ? (parseInt(new URLSearchParams(window.location.search).get('w'), 10) || 1100) : 0;
  var POSTER_H = POSTER ? (parseInt(new URLSearchParams(window.location.search).get('h'), 10) || 1040) : 0;
  var POSTER_SMALL = POSTER ? /[?&]small=1/.test(window.location.search) : false;
  if (POSTER) {
    docEl.dataset.theme = POSTER;
    docEl.classList.remove('perf-lite');
  }

  function initWhatsAppLinks() {
    var links = document.querySelectorAll('[data-pos-whatsapp]');
    if (!links || !links.length) return;
    var url = 'https://wa.me/' + POS_WHATSAPP_NUMBER + '?text=' + encodeURIComponent(POS_WHATSAPP_TEXT);
    links.forEach(function (link) {
      link.setAttribute('href', url);
    });
  }

  function ready(fn) {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', fn);
    else fn();
  }
  function clamp(v, a, b) { return Math.min(b, Math.max(a, v)); }
  function nextFrame() {
    return new Promise(function (resolve) { window.requestAnimationFrame(function () { resolve(); }); });
  }
  function prefersReduced() { return !!(reducedQuery && reducedQuery.matches); }
  function liteMode() { return prefersReduced() || docEl.classList.contains('perf-lite'); }

  /* ------------------------------------------------------- sticky CTA */
  function initSticky() {
    var cta = document.querySelector('.pos-sticky-cta');
    var plansCta = document.querySelector('.pos-plans-cta');
    var footer = document.getElementById('siteFooterMount');
    if (!cta || !hero || !('IntersectionObserver' in window)) return;

    var inHero = true;
    var inPlansCta = false;
    var inPlanButtonZone = false;
    var inFooter = false;
    var inputFocused = false;
    var keyboardOpen = false;
    var activePlanCtas = new Set();

    function menuOpen() {
      var panel = document.getElementById('mobileNavPanel');
      return !!(panel && !panel.hidden);
    }
    function sync() {
      var show = !inHero && !inPlansCta && !inPlanButtonZone && !inFooter && !inputFocused && !keyboardOpen && !menuOpen();
      cta.classList.toggle('is-visible', show);
      cta.setAttribute('aria-hidden', String(!show));
      if (show) cta.removeAttribute('tabindex');
      else cta.setAttribute('tabindex', '-1');
    }

    new IntersectionObserver(function (e) { inHero = e[0].isIntersecting; sync(); }).observe(hero);
    if (plansCta) new IntersectionObserver(function (e) { inPlansCta = e[0].isIntersecting; sync(); }).observe(plansCta);
    if (footer) new IntersectionObserver(function (e) { inFooter = e[0].isIntersecting; sync(); }).observe(footer);

    var planCtas = document.querySelectorAll('.pos-plan-cta');
    if (planCtas.length) {
      var planCtaIO = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) activePlanCtas.add(entry.target);
          else activePlanCtas.delete(entry.target);
        });
        inPlanButtonZone = activePlanCtas.size > 0;
        sync();
      }, { rootMargin: '-75% 0px 0px 0px' });
      planCtas.forEach(function (el) { planCtaIO.observe(el); });
    }

    document.addEventListener('focusin', function (e) {
      if (e.target && /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) { inputFocused = true; sync(); }
    });
    document.addEventListener('focusout', function () {
      setTimeout(function () {
        var ae = document.activeElement;
        inputFocused = !!(ae && /^(INPUT|TEXTAREA|SELECT)$/.test(ae.tagName));
        sync();
      }, 60);
    });
    if (window.visualViewport) {
      var baseHeight = window.innerHeight;
      window.visualViewport.addEventListener('resize', function () {
        keyboardOpen = window.visualViewport.height < baseHeight * 0.78;
        sync();
      });
    }
    document.addEventListener('click', function () { setTimeout(sync, 20); });
    sync();
  }

  /* --------------------------------------------------- payment plans */
  /* Monthly / Yearly switch. Each card keeps its two prices in
     data-price-monthly / data-price-yearly; this only formats and shows them. */
  function initPricing() {
    var section = document.getElementById('pos-pricing');
    if (!section) return;
    var buttons = section.querySelectorAll('[data-billing-choice]');
    var cards = section.querySelectorAll('[data-price-monthly]');
    if (!buttons.length || !cards.length) return;

    var billing = 'monthly';

    function groupByThousands(value) {
      return String(value).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
    }
    function pricingCopy() {
      var language = docEl.dataset.lang === 'si' ? 'si' : 'en';
      var bank = (window.EXACT_SITE_TRANSLATIONS || {})[language] || {};
      return (bank.posx && bank.posx.pricing) || {};
    }
    function render() {
      var copy = pricingCopy();
      var attribute = billing === 'yearly' ? 'data-price-yearly' : 'data-price-monthly';
      var period = billing === 'yearly'
        ? (copy.perYear || '/ year')
        : (copy.perMonth || '/ month');

      cards.forEach(function (card) {
        var raw = parseInt(card.getAttribute(attribute), 10);
        var amount = card.querySelector('[data-price-amount]');
        var periodEl = card.querySelector('[data-price-period]');
        if (amount) amount.textContent = isFinite(raw) ? 'LKR ' + groupByThousands(raw) : '';
        if (periodEl) periodEl.textContent = period;
      });

      buttons.forEach(function (button) {
        var isActive = button.getAttribute('data-billing-choice') === billing;
        button.classList.toggle('is-active', isActive);
        button.setAttribute('aria-pressed', String(isActive));
      });
    }

    buttons.forEach(function (button) {
      button.addEventListener('click', function () {
        var next = button.getAttribute('data-billing-choice') === 'yearly' ? 'yearly' : 'monthly';
        if (next === billing) return;
        billing = next;
        render();
      });
    });

    render();
    window.addEventListener('langchange', render);
  }

  /* ------------------------------------------------- scroll + reveals */
  function initSteps() {
    var steps = document.querySelector('.pos-steps');
    if (!steps) return;
    if (liteMode() || !('IntersectionObserver' in window)) {
      steps.classList.add('is-drawn');
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      if (entries.some(function (e) { return e.isIntersecting; })) {
        steps.classList.add('is-drawn');
        io.disconnect();
      }
    }, { threshold: 0.25 });
    io.observe(steps);
  }

  function initScroll() {
    var showcase = document.querySelector('[data-parallax]');
    var ticking = false;
    var staticMotion = liteMode();

    function apply() {
      ticking = false;
      var vh = window.innerHeight || 800;
      if (showcase && !staticMotion && window.innerWidth >= 768) {
        var r = showcase.getBoundingClientRect();
        var progress = clamp((vh - r.top) / (vh + r.height), 0, 1) - 0.5;
        showcase.style.setProperty('--pos-parallax-y', (progress * -52).toFixed(1) + 'px');
      }
    }
    function onScroll() {
      if (ticking) return;
      ticking = true;
      window.requestAnimationFrame(apply);
    }
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll, { passive: true });
    apply();
  }

  /* Hero lift/fade runs inside the same GSAP/ScrollTrigger frame loop as Lenis.
     The wrapper fades, never the canvas itself. */
  function initHeroScroll() {
    var stage = document.querySelector('.pos-stage');
    if (!stage || !hero || liteMode() || !window.gsap || !window.ScrollTrigger) return;
    window.gsap.registerPlugin(window.ScrollTrigger);
    window.gsap.to(stage, {
      y: -42,
      opacity: 0.5,
      ease: 'none',
      scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom top', scrub: true }
    });
  }

  function initMarquee() {
    var tracks = document.querySelectorAll('.pos-marquee-track');
    if (!tracks.length || !('IntersectionObserver' in window)) return;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        entry.target.classList.toggle('is-offscreen', !entry.isIntersecting);
      });
    }, { rootMargin: '80px 0px' });
    tracks.forEach(function (track) { io.observe(track); });
  }

  /* ------------------------------------------------------------ 3D scene */
  function threeUrl() {
    var link = document.querySelector('link[rel="preload"][as="script"][href*="three"]');
    return link ? link.getAttribute('href') : 'assets/vendor/three.min.js';
  }
  var sceneBooted = false;
  var sceneDispose = null;

  function canWebGL() {
    try {
      var c = document.createElement('canvas');
      return !!(window.WebGLRenderingContext && (c.getContext('webgl') || c.getContext('experimental-webgl')));
    } catch (e) { return false; }
  }

  function sceneEligible() {
    if (!host || !stageInner || !page) return false;
    if (liteMode()) return false;
    var conn = navigator.connection;
    if (conn && (conn.saveData || /(^|-)2g$/.test(conn.effectiveType || ''))) return false;
    if ((window.innerWidth || 1024) < 360) return false;
    return canWebGL();
  }

  function loadThree(done) {
    if (window.THREE) { done(window.THREE); return; }
    var s = document.createElement('script');
    s.src = threeUrl();
    s.async = true;
    s.onload = function () { if (window.THREE) done(window.THREE); };
    document.head.appendChild(s);
  }

  function bootScene() {
    if (sceneBooted || !sceneEligible()) return;
    sceneBooted = true;
    loadThree(function (THREE) {
      if (!sceneEligible()) { sceneBooted = false; return; }
      /* Build in chunks across frames so no single task blocks the page. */
      buildWorld(THREE).catch(function (err) {
        sceneBooted = false;
        if (window.console && console.warn) console.warn('POS 3D scene disabled:', err);
      });
    });
  }

  async function buildWorld(THREE) {
    var small = POSTER ? POSTER_SMALL : (window.innerWidth || 1024) < 768;
    var coarse = !!(window.matchMedia && window.matchMedia('(pointer: coarse)').matches);
    var W = POSTER ? POSTER_W : Math.max(280, host.clientWidth);
    var H = POSTER ? POSTER_H : Math.max(260, host.clientHeight);
    var disposed = false;

    var renderer = new THREE.WebGLRenderer({
      antialias: !small,
      alpha: true,
      powerPreference: 'high-performance',
      preserveDrawingBuffer: !!POSTER
    });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.5));
    renderer.setSize(W, H, false);
    renderer.outputEncoding = THREE.sRGBEncoding;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.02;
    renderer.shadowMap.enabled = !small;
    renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    /* Shadows only refresh while something moves (intro, drag, hover, sale). */
    renderer.shadowMap.autoUpdate = false;
    renderer.shadowMap.needsUpdate = true;
    renderer.domElement.setAttribute('aria-hidden', 'true');
    host.insertBefore(renderer.domElement, host.firstChild);

    /* Context loss: freeze the loop and fall back to the static SVG. */
    function onContextLost(e) {
      if (e && e.preventDefault) e.preventDefault();
      stop();
      host.classList.remove('is-live');
      stageEl.classList.remove('is-live');
    }
    renderer.domElement.addEventListener('webglcontextlost', onContextLost, false);

    var scene = new THREE.Scene();
    var camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0.1, 80);
    var baseFrustum = small ? 8.1 : 8.2;

    function placeCamera() {
      var aspect = W / H;
      var frustum = Math.max(baseFrustum, (small ? 10.6 : 13) / Math.max(aspect, 0.65));
      camera.left = -frustum * aspect / 2;
      camera.right = frustum * aspect / 2;
      camera.top = frustum / 2;
      camera.bottom = -frustum / 2;
      camera.position.set(12, 12, 12);
      camera.lookAt(-0.25, 1.1, 0.25);
      camera.updateProjectionMatrix();
    }
    placeCamera();
    await nextFrame();

    /* ---- palette ---- */
    function readPalette() {
      var cs = getComputedStyle(page);
      function v(name, fb) { var x = cs.getPropertyValue(name).trim(); return x || fb; }
      return {
        body: v('--pos-scene-body', '#FFFFFF'),
        body2: v('--pos-scene-body-2', '#E3EDF7'),
        edge: v('--pos-scene-edge', '#CFE0EF'),
        ink: v('--pos-scene-ink', '#12354A'),
        accent: v('--pos-scene-accent', '#2F5BEA'),
        red: v('--pos-scene-red', '#F23A2E'),
        yellow: v('--pos-scene-yellow', '#FFC93C')
      };
    }
    var pal = readPalette();
    var isDark = docEl.dataset.theme === 'dark';

    var themed = [];
    var basics = [];
    var contactMats = [];
    function std(key, extra) {
      var m = new THREE.MeshStandardMaterial(Object.assign({
        color: new THREE.Color(pal[key]),
        roughness: 0.68,
        metalness: 0.02
      }, extra || {}));
      themed.push([m, key]);
      return m;
    }
    function basic(key, extra) {
      var m = new THREE.MeshBasicMaterial(Object.assign({ color: new THREE.Color(pal[key]), toneMapped: false }, extra || {}));
      basics.push([m, key]);
      return m;
    }

    /* ---- lights ---- */
    var hemi = new THREE.HemisphereLight(0xffffff, 0xaec6e6, isDark ? 0.38 : 0.4);
    scene.add(hemi);

    var key = new THREE.DirectionalLight(isDark ? 0xdce8ff : 0xfff5e6, isDark ? 1.2 : 1.45);
    key.position.set(7, 13, 9);
    if (!small) {
      key.castShadow = true;
      key.shadow.mapSize.set(1024, 1024);
      key.shadow.camera.left = -8;
      key.shadow.camera.right = 8;
      key.shadow.camera.top = 8;
      key.shadow.camera.bottom = -8;
      key.shadow.camera.near = 0.5;
      key.shadow.camera.far = 40;
      key.shadow.radius = 3;
      key.shadow.bias = -0.0012;
      key.shadow.camera.updateProjectionMatrix();
    }
    scene.add(key);

    var fill = new THREE.DirectionalLight(0xbcd4f5, isDark ? 0.2 : 0.24);
    fill.position.set(-8, 6, -7);
    scene.add(fill);

    /* ---- ground shadow catcher ---- */
    var shadowMat = new THREE.ShadowMaterial({ opacity: isDark ? 0.4 : 0.26 });
    shadowMat.transparent = true;
    var ground = new THREE.Mesh(new THREE.PlaneGeometry(34, 34), shadowMat);
    ground.rotation.x = -Math.PI / 2;
    ground.position.y = -0.012;
    ground.receiveShadow = true;
    scene.add(ground);

    var world = new THREE.Group();
    scene.add(world);

    /* ---- helpers ---- */
    function addMesh(parent, geo, material, x, y, z) {
      var m = new THREE.Mesh(geo, material);
      m.position.set(x || 0, y || 0, z || 0);
      parent.add(m);
      return m;
    }
    function rbox(w, h, d, r) {
      var b = Math.min(r * 0.32, 0.045);
      var iw = w - 2 * b, ih = h - 2 * b, id = d - 2 * b, rr = Math.max(0.001, r - b);
      var x = -iw / 2, y = -ih / 2;
      var s = new THREE.Shape();
      s.moveTo(x + rr, y);
      s.lineTo(x + iw - rr, y);
      s.quadraticCurveTo(x + iw, y, x + iw, y + rr);
      s.lineTo(x + iw, y + ih - rr);
      s.quadraticCurveTo(x + iw, y + ih, x + iw - rr, y + ih);
      s.lineTo(x + rr, y + ih);
      s.quadraticCurveTo(x, y + ih, x, y + ih - rr);
      s.lineTo(x, y + rr);
      s.quadraticCurveTo(x, y, x + rr, y);
      var g = new THREE.ExtrudeGeometry(s, {
        depth: id,
        bevelEnabled: true,
        bevelThickness: b,
        bevelSize: b,
        bevelSegments: 2,
        curveSegments: 8
      });
      g.translate(0, 0, -id / 2);
      return g;
    }
    function easeOutCubic(x) { return 1 - Math.pow(1 - x, 3); }
    function easeOutBack(x) {
      var c1 = 1.70158, c3 = c1 + 1;
      return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
    }

    /* ---- canvas textures ---- */
    var CW = 520, CH = 300;
    await nextFrame();
    var screenCanvas = document.createElement('canvas');
    screenCanvas.width = CW;
    screenCanvas.height = CH;
    var sctx = screenCanvas.getContext('2d');
    var screenTex = new THREE.CanvasTexture(screenCanvas);
    screenTex.anisotropy = 4;
    screenTex.encoding = THREE.sRGBEncoding;

    function rr2(c, x, y, w, h, r) {
      c.beginPath();
      c.moveTo(x + r, y);
      c.arcTo(x + w, y, x + w, y + h, r);
      c.arcTo(x + w, y + h, x, y + h, r);
      c.arcTo(x, y + h, x, y, r);
      c.arcTo(x, y, x + w, y, r);
      c.closePath();
    }

    function drawScreen(paid) {
      var c = sctx, i;
      c.clearRect(0, 0, CW, CH);
      c.fillStyle = '#FFFFFF';
      c.fillRect(0, 0, CW, CH);
      c.textBaseline = 'middle';

      c.fillStyle = '#0B3042';
      c.font = '700 21px Inter, system-ui, sans-serif';
      c.textAlign = 'left';
      c.fillText('Citadel POS', 22, 30);
      c.fillStyle = '#12805A';
      c.beginPath(); c.arc(150, 30, 5, 0, 6.2832); c.fill();
      c.fillStyle = '#6B7C8C';
      c.font = '600 13px Inter, system-ui, sans-serif';
      c.textAlign = 'right';
      c.fillText('Counter 1', CW - 22, 30);

      var items = [
        ['Coffee', '450', '#2F5BEA'], ['Sandwich', '890', '#F23A2E'], ['Juice', '520', '#E0A200'],
        ['Cake', '760', '#7C5CFC'], ['Water', '150', '#0E9AA7'], ['Cookie', '300', '#12805A']
      ];
      for (i = 0; i < 6; i++) {
        var x = 22 + (i % 3) * 112;
        var y = 58 + Math.floor(i / 3) * 102;
        c.fillStyle = '#F2F6FB';
        rr2(c, x, y, 104, 90, 13);
        c.fill();
        c.fillStyle = items[i][2];
        c.beginPath(); c.arc(x + 22, y + 24, 10, 0, 6.2832); c.fill();
        c.fillStyle = '#0B3042';
        c.font = '600 12px Inter, system-ui, sans-serif';
        c.textAlign = 'left';
        c.fillText(items[i][0], x + 38, y + 24);
        c.fillStyle = '#5B7183';
        c.font = '600 11px Inter, system-ui, sans-serif';
        c.fillText('Rs ' + items[i][1], x + 14, y + 66);
      }

      c.fillStyle = '#F6F9FD';
      rr2(c, 364, 58, 134, 208, 15);
      c.fill();
      c.fillStyle = '#0B3042';
      c.font = '700 12px Inter, system-ui, sans-serif';
      c.textAlign = 'left';
      c.fillText('Order', 378, 76);
      var rows = [['Coffee', '450'], ['Sandwich', '890'], ['Cake', '760']];
      for (i = 0; i < rows.length; i++) {
        var ry = 104 + i * 22;
        c.fillStyle = '#5B7183';
        c.font = '500 10px Inter, system-ui, sans-serif';
        c.textAlign = 'left';
        c.fillText(rows[i][0], 378, ry);
        c.textAlign = 'right';
        c.fillText(rows[i][1], 486, ry);
      }
      c.strokeStyle = '#DCE6F0';
      c.beginPath(); c.moveTo(378, 186); c.lineTo(486, 186); c.stroke();
      c.fillStyle = '#5B7183';
      c.font = '600 10px Inter, system-ui, sans-serif';
      c.textAlign = 'left';
      c.fillText('Total', 378, 202);
      c.fillStyle = '#0B3042';
      c.font = '700 16px Inter, system-ui, sans-serif';
      c.fillText('2,100', 378, 220);

      c.fillStyle = paid ? '#12805A' : '#2F5BEA';
      rr2(c, 374, 234, 114, 24, 8);
      c.fill();
      c.fillStyle = '#FFFFFF';
      c.font = '700 12px Inter, system-ui, sans-serif';
      c.textAlign = 'center';
      c.fillText(paid ? 'Paid \u2713' : 'Pay', 431, 247);

      screenTex.needsUpdate = true;
    }
    drawScreen(false);
    await nextFrame();

    var paperCanvas = document.createElement('canvas');
    paperCanvas.width = 128;
    paperCanvas.height = 192;
    var pctx = paperCanvas.getContext('2d');
    pctx.fillStyle = '#FFFFFF';
    pctx.fillRect(0, 0, 128, 192);
    pctx.fillStyle = '#CBD5E1';
    for (var pl = 0; pl < 10; pl++) pctx.fillRect(14, 18 + pl * 15, pl % 3 ? 64 : 96, 5);
    pctx.fillStyle = '#2F5BEA';
    pctx.fillRect(14, 164, 100, 10);
    var paperTex = new THREE.CanvasTexture(paperCanvas);
    paperTex.encoding = THREE.sRGBEncoding;

    var chartCanvas = document.createElement('canvas');
    chartCanvas.width = 256;
    chartCanvas.height = 180;
    var cctx = chartCanvas.getContext('2d');
    cctx.fillStyle = '#FFFFFF';
    cctx.fillRect(0, 0, 256, 180);
    var arcs = [
      [0.55, '#2F5BEA'], [0.25, '#F23A2E'], [0.20, '#FFC93C']
    ];
    var arcStart = -Math.PI / 2;
    arcs.forEach(function (a) {
      cctx.beginPath();
      cctx.arc(72, 90, 42, arcStart, arcStart + a[0] * Math.PI * 2);
      cctx.strokeStyle = a[1];
      cctx.lineWidth = 18;
      cctx.stroke();
      arcStart += a[0] * Math.PI * 2;
    });
    cctx.fillStyle = '#0B3042';
    cctx.font = '700 12px Inter, system-ui, sans-serif';
    cctx.textAlign = 'center';
    cctx.fillText('Sales', 72, 94);
    var bars = [52, 78, 40, 96];
    for (var b = 0; b < bars.length; b++) {
      cctx.fillStyle = b === 3 ? '#2F5BEA' : '#DCE6F0';
      cctx.fillRect(150 + b * 24, 138 - bars[b], 14, bars[b]);
    }
    var chartTex = new THREE.CanvasTexture(chartCanvas);
    chartTex.encoding = THREE.sRGBEncoding;

    var auraCanvas = document.createElement('canvas');
    auraCanvas.width = 128;
    auraCanvas.height = 128;
    var actx = auraCanvas.getContext('2d');
    var grad = actx.createRadialGradient(64, 64, 4, 64, 64, 62);
    grad.addColorStop(0, 'rgba(255,255,255,0.95)');
    grad.addColorStop(0.55, 'rgba(255,255,255,0.35)');
    grad.addColorStop(1, 'rgba(255,255,255,0)');
    actx.fillStyle = grad;
    actx.fillRect(0, 0, 128, 128);
    var auraTex = new THREE.CanvasTexture(auraCanvas);

    var contactCanvas = document.createElement('canvas');
    contactCanvas.width = 128;
    contactCanvas.height = 128;
    var kctx = contactCanvas.getContext('2d');
    var kgrad = kctx.createRadialGradient(64, 64, 2, 64, 64, 62);
    kgrad.addColorStop(0, 'rgba(9,27,42,0.55)');
    kgrad.addColorStop(0.5, 'rgba(9,27,42,0.24)');
    kgrad.addColorStop(1, 'rgba(9,27,42,0)');
    kctx.fillStyle = kgrad;
    kctx.fillRect(0, 0, 128, 128);
    var contactTex = new THREE.CanvasTexture(contactCanvas);

    /* ---- shared geometry ---- */
    var GEO = {
      sphere: new THREE.SphereGeometry(1, 24, 18),
      coin: new THREE.CylinderGeometry(0.3, 0.3, 0.09, 32)
    };

    /* ---- satellites ---- */
    var pickables = [];
    var satellites = [];
    var tips = {};
    var paper = null;
    var printerCurve = null;
    var screenMesh = null;
    var screenMat = null;
    var hubHolder = null;
    var hubSat = null;

    host.querySelectorAll('.pos-tooltip').forEach(function (el) {
      tips[el.getAttribute('data-tip')] = el;
    });

    function makeScanner() {
      var g = new THREE.Group();
      var body = std('body'), body2 = std('body2');
      addMesh(g, rbox(0.95, 0.16, 0.62, 0.1), body2, 0, 0.08, 0);
      var neck = addMesh(g, rbox(0.52, 0.62, 0.4, 0.1), body2, 0, 0.42, 0);
      neck.rotation.x = -0.3;
      var head = addMesh(g, rbox(0.66, 0.18, 0.5, 0.07), body, 0, 0.7, 0.02);
      head.rotation.x = -0.3;
      var win = addMesh(g, new THREE.PlaneGeometry(0.4, 0.12), basic('red'), 0, 0.75, 0.19);
      win.rotation.x = -0.3;
      return { group: g, mats: [body, body2], tipY: 1.15 };
    }

    function makePrinter() {
      var g = new THREE.Group();
      var body = std('body'), body2 = std('body2'), edge = std('edge');
      addMesh(g, rbox(1.2, 0.62, 0.9, 0.12), body2, 0, 0.31, 0);
      addMesh(g, rbox(1.04, 0.1, 0.76, 0.05), body, 0, 0.66, 0);
      addMesh(g, rbox(0.72, 0.05, 0.1, 0.02), edge, 0, 0.7, 0.06);
      addMesh(g, new THREE.PlaneGeometry(0.34, 0.07), basic('accent'), 0, 0.34, 0.452);
      var paperGeo = new THREE.PlaneGeometry(0.6, 0.85);
      paperGeo.translate(0, 0.425, 0);
      paper = new THREE.Mesh(paperGeo, new THREE.MeshStandardMaterial({
        map: paperTex, roughness: 0.85, metalness: 0, side: THREE.DoubleSide, toneMapped: false
      }));
      paper.position.set(0, 0.7, 0.05);
      paper.scale.y = 0.02;
      g.add(paper);
      return { group: g, mats: [body, body2], tipY: 1.4 };
    }

    function makeReader() {
      var g = new THREE.Group();
      var body2 = std('body2');
      addMesh(g, rbox(0.95, 0.24, 0.66, 0.1), body2, 0, 0.12, 0);
      var scr = addMesh(g, new THREE.PlaneGeometry(0.5, 0.24), basic('accent'), 0, 0.245, -0.04);
      scr.rotation.x = -Math.PI / 2;
      var card = addMesh(g, rbox(0.66, 0.42, 0.035, 0.05), basic('accent'), 0, 0.55, 0.12);
      card.rotation.set(-0.55, 0, 0.14);
      g.userData.card = card;
      return { group: g, mats: [body2], tipY: 1.1, spin: null };
    }

    function makeStock() {
      var g = new THREE.Group();
      var body = std('body'), body2 = std('body2');
      for (var i = 0; i < 3; i++) {
        var size = 0.76 - i * 0.08;
        var box = addMesh(g, rbox(size, 0.5, size, 0.06), i % 2 ? body : body2, 0, 0.25 + i * 0.5, 0);
        box.rotation.y = i * 0.22;
      }
      return { group: g, mats: [body, body2], tipY: 1.85 };
    }

    function makeCloud() {
      var g = new THREE.Group();
      var body = std('body');
      var a = addMesh(g, GEO.sphere, body, -0.3, 0, 0); a.scale.setScalar(0.3);
      var b = addMesh(g, GEO.sphere, body, 0.06, 0.12, 0.02); b.scale.setScalar(0.38);
      var c = addMesh(g, GEO.sphere, body, 0.36, -0.02, 0.04); c.scale.setScalar(0.26);
      var ring = new THREE.Mesh(new THREE.TorusGeometry(0.62, 0.02, 8, 48), basic('accent', { transparent: true, opacity: 0.65 }));
      ring.rotation.x = Math.PI / 2;
      ring.position.y = -0.14;
      g.add(ring);
      g.position.y = 0.95;
      return { group: g, mats: [body], tipY: 1.9 };
    }

    function makeChart() {
      var g = new THREE.Group();
      var body2 = std('body2');
      addMesh(g, rbox(1.2, 0.86, 0.1, 0.08), body2, 0, 0.95, 0);
      addMesh(g, new THREE.PlaneGeometry(1.04, 0.72), new THREE.MeshBasicMaterial({ map: chartTex, toneMapped: false }), 0, 0.95, 0.06);
      addMesh(g, new THREE.CylinderGeometry(0.03, 0.03, 0.6, 12), body2, 0, 0.3, 0);
      return { group: g, mats: [body2], tipY: 1.8 };
    }

    function makeGear() {
      var g = new THREE.Group();
      var wheel = new THREE.Group();
      wheel.position.y = 0.72;
      var yellow = std('yellow'), edge = std('edge');
      var disc = addMesh(wheel, new THREE.CylinderGeometry(0.4, 0.4, 0.18, 32), yellow, 0, 0, 0);
      disc.rotation.x = Math.PI / 2;
      for (var i = 0; i < 8; i++) {
        var a = (i / 8) * Math.PI * 2;
        var tooth = addMesh(wheel, new THREE.BoxGeometry(0.16, 0.16, 0.18), yellow, Math.cos(a) * 0.46, Math.sin(a) * 0.46, 0);
        tooth.rotation.z = a;
      }
      var hub = addMesh(wheel, new THREE.CylinderGeometry(0.12, 0.12, 0.22, 20), edge, 0, 0, 0);
      hub.rotation.x = Math.PI / 2;
      g.add(wheel);
      return { group: g, mats: [yellow, edge], tipY: 1.35, spin: wheel };
    }

    function makeCoins() {
      var g = new THREE.Group();
      var yellow = std('yellow');
      for (var i = 0; i < 4; i++) {
        var c = addMesh(g, GEO.coin, yellow, i % 2 ? 0.04 : -0.03, 0.045 + i * 0.09, 0);
        c.rotation.y = i * 0.4;
      }
      return { group: g, mats: [yellow], tipY: 1.05 };
    }

    function makeBag() {
      var g = new THREE.Group();
      var body2 = std('body2');
      addMesh(g, rbox(0.7, 0.66, 0.34, 0.08), body2, 0, 0.35, 0);
      var handle = new THREE.Mesh(new THREE.TorusGeometry(0.22, 0.035, 8, 24, Math.PI), std('accent'));
      handle.position.y = 0.68;
      g.add(handle);
      addMesh(g, new THREE.PlaneGeometry(0.34, 0.1), basic('accent'), 0, 0.36, 0.176);
      return { group: g, mats: [body2], tipY: 1.3 };
    }

    function makeClock() {
      var g = new THREE.Group();
      var body2 = std('body2');
      addMesh(g, rbox(0.72, 0.72, 0.14, 0.1), body2, 0, 0.82, 0);
      addMesh(g, new THREE.CircleGeometry(0.25, 32), basic('body2'), 0, 0.82, 0.081);
      var hands = new THREE.Group();
      hands.position.set(0, 0.82, 0.09);
      addMesh(hands, new THREE.PlaneGeometry(0.035, 0.15), basic('ink'), 0, 0.075, 0);
      var h2 = addMesh(hands, new THREE.PlaneGeometry(0.03, 0.11), basic('accent'), 0.045, 0.04, 0.001);
      h2.rotation.z = -1.1;
      g.add(hands);
      addMesh(g, new THREE.CylinderGeometry(0.035, 0.05, 0.42, 12), body2, 0, 0.22, 0);
      return { group: g, mats: [body2], tipY: 1.4, spin: hands };
    }

    var SPECS = [
      { key: 'scanner', x: -4.5, z: 1.75, rot: 0.35, make: makeScanner },
      { key: 'printer', x: 4.55, z: 1.95, rot: -0.3, make: makePrinter },
      { key: 'reader', x: 3.6, z: -3.2, rot: -0.5, make: makeReader },
      { key: 'stock', x: -4.05, z: -3.0, rot: 0.4, make: makeStock },
      { key: 'cloud', x: -0.75, z: -5.05, rot: 0, make: makeCloud },
      { key: 'chart', x: 5.0, z: -2.4, rot: -0.5, make: makeChart },
      { key: 'gear', x: -5.4, z: -1.1, rot: 0.2, make: makeGear },
      { key: 'coins', x: 2.55, z: 4.45, rot: 0.6, make: makeCoins },
      { key: 'bag', x: -2.7, z: 4.35, rot: -0.5, make: makeBag },
      { key: 'clock', x: 0.9, z: 5.15, rot: 0, make: makeClock }
    ];
    var activeSpecs = small
      ? SPECS.filter(function (s) { return ['scanner', 'printer', 'reader', 'stock'].indexOf(s.key) !== -1; })
      : SPECS;

    /* ---- hub ---- */
    function makeHub() {
      var g = new THREE.Group();
      var body = std('body'), body2 = std('body2');
      var platform = addMesh(g, new THREE.CylinderGeometry(2.25, 2.45, 0.32, 64), body2, 0, 0.16, 0);
      platform.castShadow = !small;
      platform.receiveShadow = !small;
      var top = addMesh(g, new THREE.CylinderGeometry(2.05, 2.05, 0.07, 64), body, 0, 0.35, 0);
      top.receiveShadow = !small;

      var ringMat = basic('red', { transparent: true, opacity: 0.94, side: THREE.DoubleSide });
      var ring = new THREE.Mesh(new THREE.RingGeometry(1.28, 1.68, 64), ringMat);
      ring.rotation.x = -Math.PI / 2;
      ring.position.y = 0.4;
      g.add(ring);

      var glass = new THREE.Mesh(
        new THREE.TorusGeometry(1.92, 0.035, 8, 64),
        new THREE.MeshStandardMaterial({
          color: 0xffffff, transparent: true, opacity: 0.5,
          roughness: 0.08, metalness: 0, depthWrite: false
        })
      );
      glass.rotation.x = Math.PI / 2;
      glass.position.y = 0.44;
      g.add(glass);

      var base = addMesh(g, rbox(2.0, 0.2, 1.4, 0.18), body, 0, 0.62, 0);
      base.castShadow = !small;
      addMesh(g, new THREE.CylinderGeometry(0.14, 0.19, 1.0, 24), body2, 0, 1.18, 0);

      var head = new THREE.Group();
      head.position.y = 2.04;
      head.rotation.x = -0.14;
      var bezelMat = new THREE.MeshStandardMaterial({ color: 0x0b2233, roughness: 0.55, metalness: 0.02 });
      var shell = addMesh(head, rbox(2.34, 1.4, 0.2, 0.17), body, 0, 0, 0);
      shell.castShadow = !small;
      addMesh(head, rbox(2.16, 1.26, 0.04, 0.1), bezelMat, 0, 0, 0.09);
      screenMat = new THREE.MeshBasicMaterial({ map: screenTex, toneMapped: false });
      screenMesh = addMesh(head, new THREE.PlaneGeometry(1.98, 1.08), screenMat, 0, 0, 0.115);
      addMesh(head, new THREE.BoxGeometry(0.56, 0.04, 0.02), basic('accent'), 0, -0.6, 0.115);
      g.add(head);
      g.userData.head = head;
      return { group: g, mats: [body, body2] };
    }

await nextFrame();
    var hubBuilt = makeHub();
    hubHolder = new THREE.Group();
    hubHolder.add(hubBuilt.group);
    var hubContactMat = new THREE.MeshBasicMaterial({
      map: contactTex, transparent: true, opacity: isDark ? 0.5 : 0.26, depthWrite: false
    });
    contactMats.push(hubContactMat);
    var hubContact = new THREE.Mesh(new THREE.PlaneGeometry(3.6, 3.6), hubContactMat);
    hubContact.rotation.x = -Math.PI / 2;
    hubContact.position.y = 0.004;
    hubHolder.add(hubContact);
    world.add(hubHolder);
    hubHolder.scale.setScalar(0.001);

    hubSat = { key: 'terminal', holder: hubHolder, inner: hubBuilt.group, mats: hubBuilt.mats, tipY: 2.6, isHub: true, hover: 0, hoverTarget: 0 };
    hubBuilt.group.traverse(function (o) {
      if (o.isMesh) {
        o.castShadow = !small;
        o.receiveShadow = !small;
        o.userData.sat = hubSat;
        pickables.push(o);
      }
    });

    /* ---- satellites (half, then the rest, on separate frames) ---- */
await nextFrame();
    for (var si = 0; si < activeSpecs.length; si++) {
      var spec = activeSpecs[si];
      var index = si;
      var built = spec.make();
      var holder = new THREE.Group();
      holder.position.set(spec.x, 0, spec.z);
      holder.rotation.y = spec.rot;
      var inner = new THREE.Group();
      inner.add(built.group);
      holder.add(inner);

      var auraMat = basic('accent', { map: auraTex, transparent: true, opacity: 0, depthWrite: false });
      var aura = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 2.4), auraMat);
      aura.rotation.x = -Math.PI / 2;
      aura.position.y = 0.015;
      holder.add(aura);

      var contactMat = new THREE.MeshBasicMaterial({
        map: contactTex, transparent: true, opacity: isDark ? 0.5 : 0.24, depthWrite: false
      });
      contactMats.push(contactMat);
      var contact = new THREE.Mesh(new THREE.PlaneGeometry(2.5, 2.5), contactMat);
      contact.rotation.x = -Math.PI / 2;
      contact.position.y = 0.006;
      holder.add(contact);

      world.add(holder);

      var sat = {
        key: spec.key,
        holder: holder,
        inner: inner,
        mats: built.mats,
        tipY: built.tipY || 1.3,
        spin: built.spin || null,
        phase: index * 1.35,
        delay: 0.14 + index * 0.055,
        hover: 0,
        hoverTarget: 0,
        pop: 0,
        aura: auraMat
      };
      built.group.traverse(function (o) {
        if (o.isMesh) {
          o.castShadow = !small;
          o.receiveShadow = !small;
          o.userData.sat = sat;
          pickables.push(o);
        }
      });
      satellites.push(sat);
      if (si === 4) await nextFrame();
    }

    /* ---- pipes + packets ---- */
await nextFrame();
    var pipeMat = std('body', { roughness: 0.38, transparent: true, opacity: 0 });
    var jointMat = std('edge');
    var packetMat = basic('accent');
    var packets = [];

    function pipeCurve(from, to) {
      var y = 0.1;
      var a = new THREE.Vector3(from.x, y, from.z);
      var b = new THREE.Vector3(to.x, y, to.z);
      var pts = [];
      if (Math.abs(from.x - to.x) < 0.35 || Math.abs(from.z - to.z) < 0.35) {
        pts.push(a, b);
        return new THREE.CatmullRomCurve3(pts, false, 'catmullrom', 0);
      }
      var corner = new THREE.Vector3(to.x, y, from.z);
      var d1 = new THREE.Vector3(corner.x - a.x, 0, corner.z - a.z);
      var d2 = new THREE.Vector3(b.x - corner.x, 0, b.z - corner.z);
      var r = Math.min(0.9, d1.length() * 0.45, d2.length() * 0.45);
      d1.normalize();
      d2.normalize();
      var p1 = corner.clone().addScaledVector(d1, -r);
      var p2 = corner.clone().addScaledVector(d2, r);
      var i;
      for (i = 0; i <= 6; i++) pts.push(new THREE.Vector3().lerpVectors(a, p1, i / 6));
      for (i = 1; i <= 8; i++) {
        var t = i / 8, mt = 1 - t;
        pts.push(new THREE.Vector3(
          mt * mt * p1.x + 2 * mt * t * corner.x + t * t * p2.x,
          y,
          mt * mt * p1.z + 2 * mt * t * corner.z + t * t * p2.z
        ));
      }
      for (i = 1; i <= 6; i++) pts.push(new THREE.Vector3().lerpVectors(p2, b, i / 6));
      return new THREE.CatmullRomCurve3(pts, false, 'catmullrom', 0);
    }

    satellites.forEach(function (sat, index) {
      var from = new THREE.Vector3(sat.holder.position.x, 0.1, sat.holder.position.z);
      var dir = new THREE.Vector3(-from.x, 0, -from.z).normalize();
      var to = new THREE.Vector3(dir.x * 2.18, 0.1, dir.z * 2.18);
      var curve = pipeCurve(from, to);
      var tube = new THREE.Mesh(new THREE.TubeGeometry(curve, 56, 0.062, 10, false), pipeMat);
      tube.receiveShadow = !small;
      tube.castShadow = !small;
      world.add(tube);
      sat.pipe = curve;
      if (sat.key === 'printer') printerCurve = curve;

      var joint = new THREE.Mesh(new THREE.TorusGeometry(0.075, 0.024, 8, 18), jointMat);
      joint.position.copy(from).addScaledVector(dir, 0.3);
      joint.position.y = 0.1;
      joint.rotation.y = Math.atan2(dir.x, dir.z);
      world.add(joint);

      var packet = new THREE.Mesh(new THREE.SphereGeometry(0.055, 12, 10), packetMat);
      world.add(packet);
      packets.push({ mesh: packet, curve: curve, offset: (index * 0.17) % 1 });
    });

    var salePacket = new THREE.Mesh(new THREE.SphereGeometry(0.075, 12, 10), basic('red'));
    salePacket.visible = false;
    world.add(salePacket);

    /* ---- interaction ---- */
await nextFrame();
    var raycaster = new THREE.Raycaster();
    var ndc = new THREE.Vector2(-2, -2);
    var pointer = { x: 0, y: 0, active: false };
    var dragging = false;
    var dragStartX = 0;
    var dragLastX = 0;
    var dragDistance = 0;
    var yaw = 0;
    var yawTarget = 0;
    var hoveredSat = null;
    var pinnedSat = null;
    var tipTimer = 0;
    var hoverDirty = false;
    var lastPointerAt = window.performance.now();
    var sale = { t: -1, paid: false };
    var flashColor = new THREE.Color(pal.accent);
    var tmpV = new THREE.Vector3();

    function showTip(sat) {
      if (!sat) return;
      var tip = tips[sat.key];
      if (!tip) return;
      tip.classList.add('is-on');
    }
    function hideTip() {
      Object.keys(tips).forEach(function (k) { tips[k].classList.remove('is-on'); });
    }
    function setHover(sat) {
      if (hoveredSat === sat) return;
      if (hoveredSat) hoveredSat.hoverTarget = 0;
      hoveredSat = sat;
      if (sat) {
        sat.hoverTarget = 1;
        showTip(sat);
      } else if (!pinnedSat) {
        hideTip();
      }
    }
    function pickAt(clientX, clientY) {
      var r = host.getBoundingClientRect();
      ndc.set(((clientX - r.left) / r.width) * 2 - 1, -((clientY - r.top) / r.height) * 2 + 1);
      raycaster.setFromCamera(ndc, camera);
      var hits = raycaster.intersectObjects(pickables, false);
      return hits.length ? hits[0].object.userData.sat : null;
    }
    function startSale() {
      if (!screenMesh) return;
      sale.t = 0;
      sale.paid = false;
      screenMat.color.set(flashColor);
      drawScreen(false);
      if (!running) renderOnce();
    }
    function activate(sat) {
      if (!sat) return;
      lastPointerAt = window.performance.now();
      sat.pop = 1;
      pinnedSat = sat;
      showTip(sat);
      window.clearTimeout(tipTimer);
      tipTimer = window.setTimeout(function () {
        pinnedSat = null;
        if (!hoveredSat) hideTip();
      }, 2500);
      if (sat.isHub) startSale();
    }

    function onPointerDown(e) {
      lastPointerAt = window.performance.now();
      if (e.pointerType !== 'mouse' || e.button !== 0) {
        dragStartX = e.clientX;
        dragDistance = 0;
        return;
      }
      dragging = true;
      dragStartX = e.clientX;
      dragLastX = e.clientX;
      dragDistance = 0;
      host.classList.add('is-dragging');
      try { host.setPointerCapture(e.pointerId); } catch (err) { /* ignore */ }
    }
    function onPointerMove(e) {
      lastPointerAt = window.performance.now();
      var r = host.getBoundingClientRect();
      if (e.pointerType === 'mouse') {
        pointer.x = clamp(((e.clientX - r.left) / r.width) * 2 - 1, -1, 1);
        pointer.y = clamp(((e.clientY - r.top) / r.height) * 2 - 1, -1, 1);
        pointer.active = true;
        ndc.set(pointer.x, -pointer.y);
        hoverDirty = true;
      }
      if (dragging) {
        var dx = e.clientX - dragLastX;
        dragLastX = e.clientX;
        dragDistance += Math.abs(dx);
        yawTarget = clamp(yawTarget + dx * 0.006, -0.44, 0.44);
      }
    }
    function onPointerUp(e) {
      var wasDragging = dragging;
      dragging = false;
      host.classList.remove('is-dragging');
      if (wasDragging) yawTarget = 0;
      if (dragDistance < 7 || !wasDragging) {
        activate(pickAt(e.clientX, e.clientY));
      }
    }
    function onPointerLeave() {
      pointer.active = false;
      pointer.x = 0;
      pointer.y = 0;
      ndc.set(-2, -2);
      if (dragging) { dragging = false; yawTarget = 0; host.classList.remove('is-dragging'); }
      setHover(null);
    }

    host.addEventListener('pointerdown', onPointerDown);
    host.addEventListener('pointermove', onPointerMove);
    host.addEventListener('pointerup', onPointerUp);
    host.addEventListener('pointercancel', onPointerLeave);
    host.addEventListener('pointerleave', onPointerLeave);
    if (!coarse) host.classList.add('is-draggable');

    function onDemoClick() { startSale(); }
    if (demoBtn) {
      demoBtn.hidden = false;
      demoBtn.addEventListener('click', onDemoClick);
    }

    /* ---- theme ---- */
    function syncTheme() {
      isDark = docEl.dataset.theme === 'dark';
      pal = readPalette();
      themed.forEach(function (pair) { pair[0].color.set(pal[pair[1]]); });
      basics.forEach(function (pair) { pair[0].color.set(pal[pair[1]]); });
      satellites.forEach(function (sat) {
        sat.mats.forEach(function (m) {
          if (m.emissive) m.emissive.set(pal.accent);
        });
      });
      flashColor.set(pal.accent);
      shadowMat.opacity = isDark ? 0.34 : 0.15;
      hemi.intensity = isDark ? 0.38 : 0.4;
      key.intensity = isDark ? 1.2 : 1.45;
      key.color.set(isDark ? 0xdce8ff : 0xfff5e6);
      fill.intensity = isDark ? 0.2 : 0.24;
      shadowMat.opacity = isDark ? 0.4 : 0.26;
      contactMats.forEach(function (m) { m.opacity = isDark ? 0.42 : 0.24; });
      if (!running) renderOnce();
    }
    var themeObserver = new MutationObserver(function () { syncTheme(); });
    themeObserver.observe(docEl, { attributes: true, attributeFilter: ['data-theme'] });
    window.addEventListener('themechange', syncTheme);

    /* ---- loop ---- */
    var running = false;
    var raf = 0;
    var last = 0;
    var startedAt = 0;
    var visible = true;
    var frames = [];
    var governed = false;

    function renderOnce() {
      if (disposed) return;
      renderer.render(scene, camera);
    }

    function update(dt, now) {
      if (!isFinite(now)) now = window.performance.now();
      if (!startedAt) startedAt = now;
      var t = POSTER ? 10 : Math.max(0, (now - startedAt) / 1000);
      if (POSTER) pipeMat.opacity = 1;
      var i, sat;

      var hubP = easeOutBack(clamp(t / 0.6, 0, 1));
      hubHolder.scale.setScalar(Math.max(0.001, hubP));

      for (i = 0; i < satellites.length; i++) {
        sat = satellites[i];
        var p = clamp((t - sat.delay) / 0.55, 0, 1);
        sat.holder.scale.setScalar(Math.max(0.001, easeOutBack(p)));

        sat.hover += (sat.hoverTarget - sat.hover) * Math.min(1, dt * 10);
        sat.inner.position.y = Math.sin(t * 0.85 + sat.phase) * 0.035 + sat.hover * 0.15;
        if (sat.pop > 0) {
          sat.pop = Math.max(0, sat.pop - dt * 2.4);
          sat.inner.scale.setScalar(1 + Math.sin(sat.pop * Math.PI) * 0.075);
        } else if (sat.inner.scale.x !== 1) {
          sat.inner.scale.setScalar(1);
        }
        for (var m = 0; m < sat.mats.length; m++) {
          if (sat.mats[m].emissive) sat.mats[m].emissiveIntensity = sat.hover * 0.4;
        }
        sat.aura.opacity = sat.hover * 0.5;

        if (sat.spin) {
          if (sat.key === 'gear') sat.spin.rotation.z += dt * 0.7;
          else sat.spin.rotation.z += dt * 0.22;
        }
        if (sat.key === 'coins') sat.inner.rotation.y = Math.sin(t * 0.9 + sat.phase) * 0.12;
      }

      if (hubSat) {
        hubSat.hover += (hubSat.hoverTarget - hubSat.hover) * Math.min(1, dt * 10);
        hubBuilt.mats.forEach(function (mat) {
          if (mat.emissive) mat.emissiveIntensity = hubSat.hover * 0.3;
        });
      }

      if (pipeMat.opacity < 1) pipeMat.opacity = Math.min(1, pipeMat.opacity + dt * 1.4);

      var targetYaw = yaw + (pointer.active ? pointer.x * 0.21 : 0);
      world.rotation.y += (targetYaw - world.rotation.y) * Math.min(1, dt * 7);
      var targetTilt = pointer.active ? pointer.y * 0.035 : 0;
      world.rotation.x += (targetTilt - world.rotation.x) * Math.min(1, dt * 5);
      yaw += (yawTarget - yaw) * Math.min(1, dt * 8);

      for (i = 0; i < packets.length; i++) {
        var pk = packets[i];
        var pt = (t * 0.13 + pk.offset) % 1;
        if (pt < 0) pt += 1;
        pk.mesh.position.copy(pk.curve.getPointAt(pt));
        pk.mesh.scale.setScalar(0.8 + Math.sin(pt * Math.PI) * 0.35);
      }

      if (sale.t >= 0) {
        sale.t += dt;
        if (sale.t > 0.22) screenMat.color.setRGB(1, 1, 1);
        if (sale.t > 0.5 && !sale.paid) {
          sale.paid = true;
          drawScreen(true);
        }
        if (paper) {
          var pp = clamp((sale.t - 0.55) / 0.7, 0, 1);
          paper.scale.y = 0.02 + 0.98 * easeOutCubic(pp);
          if (sale.t > 1.6) paper.scale.y = Math.max(0.02, 1 - (sale.t - 1.6) / 0.55);
        }
        if (printerCurve) {
          var q = clamp((sale.t - 0.25) / 0.85, 0, 1);
          salePacket.visible = q > 0 && q < 1;
          if (salePacket.visible) salePacket.position.copy(printerCurve.getPointAt(q));
        }
        if (sale.t > 2.3) {
          sale.t = -1;
          screenMat.color.setRGB(1, 1, 1);
          drawScreen(false);
          salePacket.visible = false;
          if (paper) paper.scale.y = 0.02;
        }
      }

      if (hoveredSat || pinnedSat) {
        var tipSat = hoveredSat || pinnedSat;
        var tip = tips[tipSat.key];
        if (tip) {
          tipSat.holder.getWorldPosition(tmpV);
          tmpV.y += tipSat.tipY;
          tmpV.project(camera);
          tip.style.transform = 'translate3d(' +
            ((tmpV.x * 0.5 + 0.5) * W).toFixed(1) + 'px,' +
            ((-tmpV.y * 0.5 + 0.5) * H).toFixed(1) + 'px,0) translate(-50%,-130%)';
        }
      }

      if (hoverDirty && !dragging) {
        hoverDirty = false;
        raycaster.setFromCamera(ndc, camera);
        var hits = raycaster.intersectObjects(pickables, false);
        setHover(hits.length ? hits[0].object.userData.sat : null);
        host.style.cursor = hits.length ? 'pointer' : '';
      }
    }

    var lastDraw = 0;
    function frame(now) {
      if (!running || disposed) return;
      raf = window.requestAnimationFrame(frame);
      /* Gentle idle float at ~30 fps once the pointer has been still for 2 s. */
      var idle = (now - lastPointerAt) > 2000 && !dragging && sale.t < 0;
      if (idle && now - lastDraw < 33) { last = now; return; }
      lastDraw = now;
      var dt = Math.min(0.05, (now - last) / 1000);
      last = now;
      update(dt, now);
      if (dragging || sale.t >= 0 || hoverDirty || pointer.active || (now - startedAt) < 2200) {
        renderer.shadowMap.needsUpdate = true;
      }
      renderer.render(scene, camera);

      frames.push(dt * 1000);
      if (frames.length >= 30) {
        var avg = frames.reduce(function (a, c) { return a + c; }, 0) / frames.length;
        frames = [];
        if (!governed && avg > 24 && renderer.getPixelRatio() > 1) {
          governed = true;
          renderer.setPixelRatio(1);
          renderer.setSize(W, H, false);
        }
      }
    }

    function start() {
      if (disposed || running || !visible || document.hidden) return;
      running = true;
      last = window.performance.now();
      raf = window.requestAnimationFrame(frame);
    }
    function stop() {
      running = false;
      window.cancelAnimationFrame(raf);
    }

    function resize() {
      if (disposed || POSTER) return;
      var w = Math.max(280, host.clientWidth);
      var h = Math.max(260, host.clientHeight);
      if (!w || !h) return;
      W = w;
      H = h;
      if (!governed) {
        renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.5));
      }
      renderer.setSize(w, h, false);
      placeCamera();
      if (!running) renderOnce();
    }
    var ro = null;
    if (window.ResizeObserver) {
      ro = new ResizeObserver(resize);
      ro.observe(host);
    } else {
      window.addEventListener('resize', resize);
    }

    var io = null;
    if ('IntersectionObserver' in window) {
      io = new IntersectionObserver(function (entries) {
        visible = entries[0].isIntersecting;
        if (visible) start(); else stop();
      }, { threshold: 0.05 });
      io.observe(host);
    }

    function onVisibility() {
      if (document.hidden) stop();
      else start();
    }
    document.addEventListener('visibilitychange', onVisibility);

    function dispose() {
      if (disposed) return;
      disposed = true;
      stop();
      if (io) io.disconnect();
      if (ro) ro.disconnect();
      else window.removeEventListener('resize', resize);
      document.removeEventListener('visibilitychange', onVisibility);
      themeObserver.disconnect();
      window.removeEventListener('themechange', syncTheme);
      window.removeEventListener('pagehide', dispose);
      window.clearTimeout(tipTimer);
      host.removeEventListener('pointerdown', onPointerDown);
      host.removeEventListener('pointermove', onPointerMove);
      host.removeEventListener('pointerup', onPointerUp);
      host.removeEventListener('pointercancel', onPointerLeave);
      host.removeEventListener('pointerleave', onPointerLeave);
      renderer.domElement.removeEventListener('webglcontextlost', onContextLost);
      if (demoBtn) {
        demoBtn.removeEventListener('click', onDemoClick);
        demoBtn.hidden = true;
      }
      scene.traverse(function (obj) {
        if (obj.geometry) obj.geometry.dispose();
        if (obj.material) {
          var mats = Array.isArray(obj.material) ? obj.material : [obj.material];
          mats.forEach(function (mt) {
            if (mt.map) mt.map.dispose();
            mt.dispose();
          });
        }
      });
      [screenTex, paperTex, chartTex, auraTex, contactTex].forEach(function (tx) { tx.dispose(); });
      renderer.dispose();
      if (renderer.forceContextLoss) renderer.forceContextLoss();
      if (renderer.domElement.parentNode === host) host.removeChild(renderer.domElement);
      host.classList.remove('is-live', 'is-draggable', 'is-dragging');
      var stageEl = host.closest ? host.closest('.pos-stage') : null;
      if (stageEl) stageEl.classList.remove('is-live');
      host.style.cursor = '';
      sceneBooted = false;
      sceneDispose = null;
    }

    sceneDispose = dispose;
    window.addEventListener('pagehide', dispose);

    satellites.forEach(function (sat) {
      sat.mats.forEach(function (m) {
        if (m.emissive) { m.emissive.set(pal.accent); m.emissiveIntensity = 0; }
      });
    });
    hubBuilt.mats.forEach(function (m) {
      if (m.emissive) { m.emissive.set(pal.accent); m.emissiveIntensity = 0; }
    });

    drawScreen(false);
    update(0.016, window.performance.now());
    renderer.shadowMap.needsUpdate = true;
    renderer.render(scene, camera);

    if (POSTER) {
      document.documentElement.dataset.posterReady = '1';
      var img = renderer.domElement.toDataURL('image/png');
      var out = document.createElement('a');
      out.id = 'posPosterData';
      out.setAttribute('data-png', img);
      out.hidden = true;
      document.body.appendChild(out);
      return;
    }

    host.classList.add('is-live');
    var stageEl = host.closest ? host.closest('.pos-stage') : null;
    if (stageEl) stageEl.classList.add('is-live');
    start();
  }

  /* --------------------------------------------------------------- boot */
  if (POSTER) {
    ready(function () {
      if (!host) return;
      try { bootScene(); } catch (e) { console.warn('POS poster failed:', e); }
    });
    return;
  }

  ready(function () {
    initWhatsAppLinks();
    initSticky();
    initSteps();
    initPricing();
    initScroll();
    initHeroScroll();
    initMarquee();

    /* Boot on DOMContentLoaded (ready()) instead of window load + idle. */
    if (host && sceneEligible()) bootScene();

    window.addEventListener('pageshow', function (e) {
      if (e.persisted && !sceneBooted && sceneEligible()) bootScene();
    });
  });
})();

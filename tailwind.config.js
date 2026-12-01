/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './*.html',
    './it/*.html',
    './js/**/*.js'
  ],
  darkMode: ['class', '[data-theme="dark"]'],
  safelist: [
    'is-active',
    'is-revealed',
    'is-scrolled',
    'is-nav-hidden',
    'is-open',
    'is-offscreen',
    'is-ready',
    'perf-lite',
    'vanta-active',
    'motion-ready',
    'hero-anim-pending',
    'perf-hud',
    'novanta'
  ],
  theme: {
    extend: {
      fontFamily: {
        heading: ['Inter Tight', 'Inter', 'system-ui', 'sans-serif'],
        body: ['Inter', 'system-ui', 'sans-serif'],
        mono: ['ui-monospace', 'Cascadia Code', 'Fira Code', 'Consolas', 'monospace']
      }
    }
  },
  plugins: []
};

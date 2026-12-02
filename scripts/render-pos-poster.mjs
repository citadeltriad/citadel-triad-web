/*
  Renders the POS hero stills from the real 3D scene, so the poster can be rebuilt
  whenever pos.js or the scene colours change.

  1. Serve the site locally:  py -3 -m http.server 8123 --bind 127.0.0.1
  2. node scripts/render-pos-poster.mjs
  3. py -3 scripts/prepare-assets.py      (PNG -> WebP into assets/images)

  The page exposes ?poster=light|dark&w=&h=&small=1, renders one frame and hands
  back canvas.toDataURL() through #posPosterData[data-png], so the still has a
  transparent background and exactly matches the live camera framing.
*/
import { chromium } from 'playwright';
import fs from 'node:fs';

const base = process.env.POS_BASE || 'http://127.0.0.1:8123';
const outDir = '.poster-tmp';
fs.mkdirSync(outDir, { recursive: true });

const browser = await chromium.launch();
const jobs = [
  ['light', 1100, 982, false, `${outDir}/pos-hero-light-desktop.png`],
  ['dark', 1100, 982, false, `${outDir}/pos-hero-dark-desktop.png`],
  ['light', 600, 566, true, `${outDir}/pos-hero-light-phone.png`],
  ['dark', 600, 566, true, `${outDir}/pos-hero-dark-phone.png`]
];

for (const [theme, w, h, small, out] of jobs) {
  const page = await browser.newPage({ viewport: { width: small ? 390 : 1440, height: small ? 844 : 900 } });
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  await page.goto(`${base}/it/pos.html?poster=${theme}&w=${w}&h=${h}${small ? '&small=1' : ''}`, { waitUntil: 'load' });
  try {
    await page.waitForFunction(() => document.documentElement.dataset.posterReady === '1', { timeout: 20000 });
  } catch (e) {
    console.log('FAILED', theme, small, errors);
    await page.close();
    continue;
  }
  const data = await page.evaluate(() => document.getElementById('posPosterData')?.getAttribute('data-png'));
  if (!data) { console.log('NO DATA', theme, small); await page.close(); continue; }
  fs.writeFileSync(out, Buffer.from(data.split(',')[1], 'base64'));
  const size = await page.evaluate(() => {
    const c = document.querySelector('#posScene canvas');
    return c ? [c.width, c.height] : null;
  });
  console.log(out, 'canvas', size, 'bytes', fs.statSync(out).size, 'errors', errors);
  await page.close();
}
await browser.close();

// Thumbnails for Arduino Made Simple #3 (A/B x 5 languages), drawn as HTML in headless Chromium so every script
// (Devanagari included) is shaped correctly. Hero frames: uno/video/ep03/b3d/build/thumbs/hero_{a,b,c}.png (c = 18 Dec green-mat re-edit).
//   node uno/video/ep03/make_thumbs.mjs      (Playwright from video/node_modules)
// Output: uno/video/ep03/build/thumbs/thumb_{A,B}[_{tr,hi,pt,es}].jpg (1280x720)
import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
import {fileURLToPath} from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, '..', '..', '..');
const require = createRequire(path.join(ROOT, 'video', 'package.json'));
const {chromium} = require('playwright');
const SRC = path.join(HERE, 'b3d', 'build', 'thumbs');
const OUT = path.join(HERE, 'build', 'thumbs');
fs.mkdirSync(OUT, {recursive: true});

const TEXT = {
  A: {en: ['OPENS BY', 'ITSELF!'], tr: ['KENDİ KENDİNE', 'AÇILIYOR!'], hi: ['अपने आप', 'खुलता है!'], pt: ['ABRE', 'SOZINHA!'], es: ['¡SE ABRE', 'SOLA!']},
  B: {en: ['AUTOMATIC', 'BARRIER'], tr: ['OTOMATİK', 'BARİYER'], hi: ['ऑटोमैटिक', 'बैरियर'], pt: ['CANCELA', 'AUTOMÁTICA'], es: ['BARRERA', 'AUTOMÁTICA']},
};
// 18 Dec re-edit (EP3_V2): hero_c.png = green-mat hero, same words as A
if (fs.existsSync(path.join(SRC, 'hero_c.png'))) TEXT.C = TEXT.A;
const CHIP = {en: 'ARDUINO MADE SIMPLE · EP 3', tr: 'ARDUINO BASİT · BÖLÜM 3', hi: 'ARDUINO MADE SIMPLE · EP 3',
  pt: 'ARDUINO MADE SIMPLE · EP 3', es: 'ARDUINO MADE SIMPLE · EP 3'};

const page = (hero, l1, l2, chip, lang, maxW = [600, 660], v = 'A') => `<!doctype html><html><head><meta charset="utf-8"><style>
  html,body{margin:0;width:1280px;height:720px;overflow:hidden;background:#0b111c}
  .bg{position:absolute;inset:0;background:url("data:image/png;base64,${hero}") center/cover}
  .shade{position:absolute;inset:0;background:${v !== 'B' ? 'linear-gradient(160deg,rgba(11,17,28,.85) 0%,rgba(11,17,28,.5) 36%,rgba(11,17,28,0) 55%)' : 'linear-gradient(25deg,rgba(11,17,28,.94) 0%,rgba(11,17,28,.72) 36%,rgba(11,17,28,0) 58%)'}}
  .wrap{position:absolute;left:56px;${v !== 'B' ? 'top:40px' : 'bottom:120px'};font-family:${lang === 'hi' ? '"Nirmala UI",' : ''}"Segoe UI Black","Segoe UI",sans-serif}
  .chip{display:flex;align-items:center;gap:18px;font:700 26px "Segoe UI",sans-serif;color:#f4f6f8;letter-spacing:.04em}
  .bar{width:90px;height:8px;background:#e28a48;border-radius:2px}
  .l1,.l2{width:max-content;font-weight:900;line-height:1.0;text-shadow:0 6px 18px rgba(0,0,0,.55);white-space:nowrap}
  .l1{color:#f4f6f8;margin-top:${v !== 'B' ? 22 : 30}px}
  .l2{color:#e28a48}
  .ep{position:absolute;${v !== 'B' ? 'right:56px;top:46px' : 'left:56px;bottom:48px'};background:#e28a48;color:#0b111c;font:800 30px "Segoe UI",sans-serif;padding:2px 16px;border-radius:10px}
</style></head><body><div class="bg"></div><div class="shade"></div>
<div class="wrap"><div class="chip"><div class="bar"></div>${chip}</div><div class="l1" id="l1">${l1}</div><div class="l2" id="l2">${l2}</div></div>
<div class="ep">EP 3</div>
<script>
  for (const [id, max, start] of [["l1", ${maxW[0]}, ${v !== 'B' ? 120 : 150}], ["l2", ${maxW[1]}, ${v !== 'B' ? 130 : 170}]]) {
    const el = document.getElementById(id); let s = start; el.style.fontSize = s + "px";
    while (el.scrollWidth > max && s > 40) { s -= 4; el.style.fontSize = s + "px"; }
  }
</script></body></html>`;

const browser = await chromium.launch();
const pg = await browser.newPage({viewport: {width: 1280, height: 720}});
for (const v of Object.keys(TEXT)) {
  const hero = fs.readFileSync(path.join(SRC, `hero_${v.toLowerCase()}.png`)).toString('base64');
  for (const [lang, [l1, l2]] of Object.entries(TEXT[v])) {
    await pg.setContent(page(hero, l1, l2, CHIP[lang], lang, v === 'B' ? [480, 520] : [560, 600], v));
    await pg.waitForTimeout(150);
    const name = `thumb_${v}${lang === 'en' ? '' : '_' + lang}.jpg`;
    await pg.screenshot({path: path.join(OUT, name), type: 'jpeg', quality: 90});
    console.log(name);
  }
}
await browser.close();

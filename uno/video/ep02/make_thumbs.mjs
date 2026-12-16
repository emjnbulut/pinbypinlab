// Thumbnails for Arduino Made Simple #2 (A/B x 5 languages), drawn as HTML in headless Chromium so every script
// (Devanagari included) is shaped correctly. Hero frames: uno/video/ep02/b3d/build/thumbs/hero_{a,b}.png.
//   node uno/video/ep02/make_thumbs.mjs      (Playwright from video/node_modules)
// Output: uno/video/ep02/build/thumbs/thumb_{A,B}[_{tr,hi,pt,es}].jpg (1280x720)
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
  A: {en: ['TOO', 'CLOSE!'], tr: ['ÇOK', 'YAKIN!'], hi: ['बहुत', 'पास!'], pt: ['MUITO', 'PERTO!'], es: ['¡MUY', 'CERCA!']},
  B: {en: ['PARKING', 'SENSOR'], tr: ['PARK', 'SENSÖRÜ'], hi: ['पार्किंग', 'सेंसर'], pt: ['SENSOR', 'DE RÉ'], es: ['SENSOR DE', 'ESTACIONAMIENTO']},
};
TEXT.C = TEXT.A;   // 16 Dec re-edit: same words on the green-mat hero (hero_c.png)
const CHIP = {en: 'ARDUINO MADE SIMPLE · EP 2', tr: 'ARDUINO BASİT · BÖLÜM 2', hi: 'ARDUINO MADE SIMPLE · EP 2',
  pt: 'ARDUINO MADE SIMPLE · EP 2', es: 'ARDUINO MADE SIMPLE · EP 2'};

const page = (hero, l1, l2, chip, lang, maxW = [600, 660], v = 'A') => `<!doctype html><html><head><meta charset="utf-8"><style>
  html,body{margin:0;width:1280px;height:720px;overflow:hidden;background:#0b111c}
  .bg{position:absolute;inset:0;background:url("data:image/png;base64,${hero}") center/cover}
  .shade{position:absolute;inset:0;background:${v !== 'B' ? 'linear-gradient(180deg,rgba(11,17,28,.80) 0%,rgba(11,17,28,.45) 34%,rgba(11,17,28,0) 52%)' : 'linear-gradient(25deg,rgba(11,17,28,.94) 0%,rgba(11,17,28,.72) 36%,rgba(11,17,28,0) 58%)'}}
  .wrap{position:absolute;left:56px;${v !== 'B' ? 'top:40px' : 'bottom:120px'};font-family:${lang === 'hi' ? '"Nirmala UI",' : ''}"Segoe UI Black","Segoe UI",sans-serif}
  .chip{display:flex;align-items:center;gap:18px;font:700 26px "Segoe UI",sans-serif;color:#f4f6f8;letter-spacing:.04em}
  .bar{width:90px;height:8px;background:#e28a48;border-radius:2px}
  .l1,.l2{font-weight:900;line-height:1.0;text-shadow:0 6px 18px rgba(0,0,0,.55);white-space:nowrap}
  .l1{color:#f4f6f8;margin-top:${v !== 'B' ? 22 : 30}px}
  .l2{color:#e28a48}
  .ep{position:absolute;${v !== 'B' ? 'right:56px;top:46px' : 'left:56px;bottom:48px'};background:#e28a48;color:#0b111c;font:800 30px "Segoe UI",sans-serif;padding:2px 16px;border-radius:10px}
</style></head><body><div class="bg"></div><div class="shade"></div>
<div class="wrap"><div class="chip"><div class="bar"></div>${chip}</div><div class="l1" id="l1">${l1}</div><div class="l2" id="l2">${l2}</div></div>
<div class="ep">EP 2</div>
<script>
  for (const [id, max, start] of [["l1", ${maxW[0]}, ${v !== 'B' ? 118 : 150}], ["l2", ${maxW[1]}, 170]]) {
    const el = document.getElementById(id); let s = start; el.style.fontSize = s + "px";
    while (el.scrollWidth > max && s > 40) { s -= 4; el.style.fontSize = s + "px"; }
  }
</script></body></html>`;

const browser = await chromium.launch();
const pg = await browser.newPage({viewport: {width: 1280, height: 720}});
for (const v of Object.keys(TEXT)) {
  const hero = fs.readFileSync(path.join(SRC, `hero_${v.toLowerCase()}.png`)).toString('base64');
  for (const [lang, [l1, l2]] of Object.entries(TEXT[v])) {
    await pg.setContent(page(hero, v !== 'B' ? `${l1} <span style="color:#e28a48">${l2}</span>` : l1, v !== 'B' ? '' : l2, CHIP[lang], lang, v === 'B' ? [540, 600] : [1080, 1080], v));
    await pg.waitForTimeout(150);
    const name = `thumb_${v}${lang === 'en' ? '' : '_' + lang}.jpg`;
    await pg.screenshot({path: path.join(OUT, name), type: 'jpeg', quality: 90});
    console.log(name);
  }
}
await browser.close();

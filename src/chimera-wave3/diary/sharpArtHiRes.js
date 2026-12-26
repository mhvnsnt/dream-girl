// Dream Girl Wave 3 hi-res/sharp art path. Muse Fringe, Dec 26.
// Persona/anime quality target in his universe: art is never squeezed and
// never upscaled past natural resolution (blurry). If no source covers the
// device pixels, letterbox at natural size and flag it — never stretch.
import { fitContain, pickSharpSource, SHARP_IMG_STYLE } from '../../chimera-wave2/diary/sharpArt.js';
export function planSharpRender({ naturalW, naturalH, boxW, boxH, dpr = 1, variants = [], artPath = '' } = {}) {
  const fit = fitContain(naturalW, naturalH, boxW, boxH);
  const needW = Math.ceil(fit.width * dpr), needH = Math.ceil(fit.height * dpr);
  const coversDevicePixels = naturalW >= needW && naturalH >= needH;
  let chosen = null;
  if (variants.length) chosen = pickSharpSource(variants, fit.width, fit.height, dpr);
  return { ...fit, dpr, needW, needH, coversDevicePixels,
    letterbox: !coversDevicePixels, chosenVariant: chosen,
    src: chosen?.path || artPath,
    srcset: variants.filter(v => v.path && v.width > 0)
      .map(v => `${v.path} ${v.width}w`).join(', ') || null,
    style: { ...SHARP_IMG_STYLE, width: `${fit.width}px`, height: `${fit.height}px` },
    decoding: 'async', qualityRule: 'contain, aspect exact, no upscale, no squeeze' };
}
export function auditArtItems(items = []) {
  const problems = [];
  for (const it of items) {
    if (!it.artPath) problems.push({ id: it.id, reason: 'missing-artPath' });
    if (/\.(tmp|bak)$/i.test(it.artPath || '')) problems.push({ id: it.id, reason: 'non-final-art' });
  }
  return { ok: problems.length === 0, checked: items.length, problems };
}
export function applyHiResArt(img, plan) {
  Object.assign(img.style, plan.style);
  img.setAttribute?.('decoding', plan.decoding);
  if (plan.srcset) img.setAttribute?.('srcset', plan.srcset);
  if (plan.src) img.setAttribute?.('src', plan.src);
  img.dataset = img.dataset || {};
  img.dataset.letterbox = String(plan.letterbox);
  img.dataset.coversDevicePixels = String(plan.coversDevicePixels);
  return plan;
}

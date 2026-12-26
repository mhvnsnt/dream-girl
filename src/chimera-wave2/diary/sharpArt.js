// Sharp-art rule in code. Muse Fringe, Wave 2 Dec 26.
// Never squeezed (scaleX always === scaleY, aspect preserved exactly),
// never blurry from upscaling (render size never exceeds natural size).
export function fitContain(naturalW, naturalH, boxW, boxH) {
  for (const [k, v] of Object.entries({ naturalW, naturalH, boxW, boxH })) {
    if (!Number.isFinite(v) || v <= 0) throw new Error(`fitContain: ${k} must be > 0`);
  }
  const scale = Math.min(boxW / naturalW, boxH / naturalH, 1); // cap at 1: no upscale
  const width = naturalW * scale, height = naturalH * scale;
  return {
    width, height, scale, scaleX: scale, scaleY: scale,
    offsetX: (boxW - width) / 2, offsetY: (boxH - height) / 2,
    aspect: naturalW / naturalH, upscaled: false, squeezed: false,
  };
}

// Pick the smallest source that covers the needed device pixels; if none does,
// return the largest and flag it — caller must letterbox, never stretch it.
export function pickSharpSource(sources, cssW, cssH, dpr = 1) {
  if (!Array.isArray(sources) || !sources.length) throw new Error('pickSharpSource: no sources');
  const needW = cssW * dpr, needH = cssH * dpr;
  const sorted = [...sources].sort((a, b) => (a.width * a.height) - (b.width * b.height));
  const covering = sorted.find(s => s.width >= needW && s.height >= needH);
  const chosen = covering || sorted[sorted.length - 1];
  return { ...chosen, coversNeed: Boolean(covering), needW, needH };
}

export const SHARP_IMG_STYLE = Object.freeze({
  objectFit: 'contain',       // letterbox, never crop-to-fill or squeeze
  width: 'auto', height: 'auto',
  maxWidth: '100%', maxHeight: '100%',
  imageRendering: 'auto',
});
export function applySharpArt(img, boxW, boxH) {
  Object.assign(img.style, SHARP_IMG_STYLE);
  if (img.naturalWidth > 0 && img.naturalHeight > 0 && boxW > 0 && boxH > 0) {
    const fit = fitContain(img.naturalWidth, img.naturalHeight, boxW, boxH);
    img.style.width = `${fit.width}px`; img.style.height = `${fit.height}px`;
    return fit;
  }
  return null; // not loaded yet: CSS contain still prevents squeeze
}

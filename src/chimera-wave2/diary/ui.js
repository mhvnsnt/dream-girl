// Dream Girl Wave 2 DOM UI. Muse Fringe, Dec 26.
// Original UI in his universe: pink diary packaging, ribbons, manga-to-color
// cutscene banner. All text via textContent (no HTML injection). Art uses
// sharpArt contain-fit: never squeezed, never upscaled past natural size.
import { applySharpArt } from './sharpArt.js';

export function mountDiaryUI(root, app, { document: doc = globalThis.document, artBase = '../../../' } = {}) {
  if (!root || !doc?.createElement) throw new Error('mountDiaryUI: root + document required');
  const el = (tag, className, text) => {
    const n = doc.createElement(tag);
    if (className) n.className = className;
    if (text != null) n.textContent = text;
    return n;
  };
  root.replaceChildren();
  const title = el('h1', 'dg-title', 'DREAM GIRL — diary');
  const status = el('p', 'dg-status');
  const events = el('ul', 'dg-events');
  const cutscene = el('section', 'dg-cutscene');
  const diaryList = el('ul', 'dg-diary');
  const input = el('textarea', 'dg-diary-input');
  input.setAttribute?.('aria-label', 'Diary entry');
  const wardrobe = el('div', 'dg-wardrobe');
  const equippedArt = el('div', 'dg-equipped-art');
  const buttons = {};
  const bar = el('div', 'dg-bar');
  for (const [key, label, fn] of [
    ['write', 'Write diary', () => { if (input.value?.trim()) { app.writeDiary(input.value.trim()); input.value = ''; refresh(); } }],
    ['advance', 'Advance phase', () => { app.advancePhase(); refresh(); }],
    ['save', 'Save slot 1', () => { app.saveToSlot(); refresh(); }],
    ['load', 'Load slot 1', () => { app.loadFromSlot(); refresh(); }],
    ['skipCutscene', 'Skip cutscene', () => { app.hooks.next(); refresh(); }],
  ]) {
    const b = el('button', 'dg-button', label);
    b.addEventListener('click', fn); buttons[key] = b; bar.append(b);
  }
  root.append(title, status, events, cutscene, equippedArt, wardrobe, diaryList, input, bar);

  function refresh() {
    const s = app.state();
    status.textContent = `Day ${s.day} — ${s.phase}`;
    events.replaceChildren(...s.eventsToday.map(e => el('li', 'dg-event', e.title)));
    const c = s.queuedCutscenes[0];
    cutscene.replaceChildren(...(c
      ? [el('h2', 'dg-cutscene-title', c.title), el('p', 'dg-cutscene-note', c.presentation)]
      : []));
    diaryList.replaceChildren(...s.diary.map(d => el('li', 'dg-diary-entry', `Day ${d.day} ${d.phase}: ${d.text}`)));
    equippedArt.replaceChildren(...Object.values(s.equippedItems).filter(Boolean).map(item => {
      const img = el('img', 'dg-art');
      img.setAttribute?.('src', artBase + item.artPath);
      img.setAttribute?.('alt', item.label);
      img.style = img.style || {};
      applySharpArt(img, 320, 320);
      img.addEventListener?.('load', () => applySharpArt(img, 320, 320));
      return img;
    }));
    wardrobe.replaceChildren(...s.wardrobe.map(item => {
      const b = el('button', 'dg-wardrobe-item', `${item.character}: ${item.label} (${item.slot})`);
      b.addEventListener('click', () => { app.equip(item.id); refresh(); });
      return b;
    }));
    return s;
  }
  refresh();
  return { refresh, buttons, elements: { title, status, events, cutscene, diaryList, input, wardrobe, equippedArt } };
}

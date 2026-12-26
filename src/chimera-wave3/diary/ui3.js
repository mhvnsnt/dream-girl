// Dream Girl Wave 3 UI. Muse Fringe, Dec 26. Original pink-diary UI in his
// universe; textContent only; art contain-fit hi-res, never squeezed/blurry.
import { planSharpRender, applyHiResArt } from './sharpArtHiRes.js';
import { GamepadPoller } from './gamepad.js';
export function mountTuningUI(root, app, { document: doc = globalThis.document,
  artBase = '../../../', dpr = globalThis.devicePixelRatio || 1,
  getGamepads = () => globalThis.navigator?.getGamepads?.() } = {}) {
  if (!root || !doc?.createElement) throw new Error('mountTuningUI: root + document required');
  const el = (tag, className, text) => { const n = doc.createElement(tag);
    if (className) n.className = className; if (text != null) n.textContent = text; return n; };
  root.replaceChildren();
  const title = el('h1', 'dg-title', 'DREAM GIRL — diary');
  const status = el('p', 'dg-status'); const reminders = el('ul', 'dg-reminders');
  const events = el('ul', 'dg-events'); const cutscene = el('section', 'dg-cutscene');
  const equippedArt = el('div', 'dg-equipped-art'); const previewBar = el('p', 'dg-preview');
  const search = el('input', 'dg-search'); search.setAttribute?.('aria-label', 'Search wardrobe');
  search.setAttribute?.('placeholder', 'Search wardrobe / character / slot');
  const wardrobe = el('div', 'dg-wardrobe'); const diaryList = el('ul', 'dg-diary');
  const input = el('textarea', 'dg-diary-input'); input.setAttribute?.('aria-label', 'Diary entry');
  const slotsBar = el('div', 'dg-slots'); const bar = el('div', 'dg-bar'); const buttons = {};
  const addBtn = (parent, key, label, fn) => { const b = el('button', 'dg-button', label);
    b.addEventListener('click', fn); buttons[key] = b; parent.append(b); return b; };
  addBtn(bar, 'write', 'Write diary', () => { if (input.value?.trim()) { app.writeDiary(input.value.trim()); input.value = ''; refresh(); } });
  addBtn(bar, 'advance', 'Advance phase', () => { app.advancePhase(); refresh(); });
  addBtn(bar, 'cutsceneNext', 'Cutscene next', () => { app.director.advance(); refresh(); });
  addBtn(bar, 'skipCutscene', 'Skip cutscene', () => { app.director.skip(); refresh(); });
  addBtn(bar, 'commitPreview', 'Wear preview', () => { app.commitPreview(); refresh(); });
  addBtn(bar, 'cancelPreview', 'Cancel preview', () => { app.cancelPreview(); refresh(); });
  for (let n = 1; n <= 3; n++) {
    addBtn(slotsBar, `save${n}`, `Save slot ${n}`, () => { app.saveToSlot(n); refresh(); });
    addBtn(slotsBar, `load${n}`, `Load slot ${n}`, () => { app.loadFromSlot(n); refresh(); });
  }
  search.addEventListener?.('input', () => { app.setFilter({ query: search.value || '' }); refresh(); });
  root.append(title, status, reminders, events, cutscene, equippedArt, previewBar,
    search, wardrobe, diaryList, input, slotsBar, bar);
  function refresh() {
    const s = app.state();
    status.textContent = `Day ${s.day} — ${s.phase} — slot ${s.activeSlot}` +
      (s.focusedItem ? ` — focused: ${s.focusedItem}` : '');
    reminders.replaceChildren(...s.reminders.map(r =>
      el('li', 'dg-reminder', `Reminder (${r.when}): ${r.title}`)));
    events.replaceChildren(...s.eventsToday.map(e => el('li', 'dg-event', e.title)));
    const c = app.director.current; const line = app.director.currentLine();
    cutscene.replaceChildren(...(c ? [el('h2', 'dg-cutscene-title', c.title),
      el('p', 'dg-cutscene-note', c.presentation),
      ...(line ? [el('p', 'dg-cutscene-line', `${line.speaker}: ${line.text}`)] : [])] : []));
    previewBar.textContent = s.preview.diff.length
      ? `Preview: ${s.preview.diff.map(d => `${d.slot} -> ${d.to}`).join(', ')}` : '';
    equippedArt.replaceChildren(...Object.values(s.equippedItems).filter(Boolean).map(item => {
      const img = el('img', 'dg-art'); img.style = img.style || {};
      img.setAttribute?.('alt', item.label);
      const apply = () => { if (img.naturalWidth > 0)
        applyHiResArt(img, planSharpRender({ naturalW: img.naturalWidth, naturalH: img.naturalHeight,
          boxW: 320, boxH: 320, dpr, artPath: artBase + item.artPath }));
        else img.setAttribute?.('src', artBase + item.artPath); };
      apply(); img.addEventListener?.('load', apply); return img;
    }));
    wardrobe.replaceChildren(...s.wardrobeFiltered.map(item => {
      const b = el('button', 'dg-wardrobe-item' + (item.id === s.focusedItem ? ' dg-focused' : ''),
        `${item.character}: ${item.label} (${item.slot})`);
      b.addEventListener('click', () => { app.previewEquip(item.id); refresh(); });
      b.addEventListener?.('dblclick', () => { app.equip(item.id); refresh(); });
      return b;
    }));
    diaryList.replaceChildren(...s.diary.map(d =>
      el('li', 'dg-diary-entry', `Day ${d.day} ${d.phase}: ${d.text}`)));
    return s;
  }
  const poller = new GamepadPoller({ getGamepads, onAction: a => {
    const r = app.handleAction(a); if (r.focusSearch) search.focus?.(); refresh(); } });
  refresh();
  return { refresh, buttons, poller,
    elements: { title, status, reminders, events, cutscene, search, wardrobe, diaryList, input, equippedArt, previewBar } };
}

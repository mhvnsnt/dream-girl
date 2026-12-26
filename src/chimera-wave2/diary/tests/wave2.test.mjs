import assert from 'node:assert';
import { realDefs, realEvents, realWardrobe, CAST, PRESENTATION } from '../realDefs.js';
import { fitContain, pickSharpSource, SHARP_IMG_STYLE } from '../sharpArt.js';
import { NarrativeHooks, validateCutscene, defaultCutscenes } from '../narrativeHooks.js';
import { DiaryApp, SAVE_KEY } from '../diaryApp.js';
import { mountDiaryUI } from '../ui.js';

// 1) Remap: no demo placeholders, every item/event file-given with a source.
assert.ok(!JSON.stringify(realDefs).includes('demo-'));
const castNames = new Set(CAST.map(c => c.name));
for (const e of realEvents) { assert.ok(castNames.has(e.character), e.id); assert.ok(e.sourcePath); }
for (const w of realWardrobe) { assert.ok(w.artPath && w.label && w.slot, w.id); }
assert.deepEqual([...new Set(realWardrobe.map(w => w.slot))].sort(),
  ['accessory', 'bottom', 'hair', 'shoes', 'top']);
assert.ok(realWardrobe.some(w => w.id === 'montray-skateboard-pink'));
assert.ok(realEvents.some(e => e.character === 'Janae Vanenburg II' && e.day === 5));

// 2) Sharp art: aspect exact, no squeeze, no upscale, sharp source pick.
for (const [nw, nh, bw, bh] of [[1920, 1080, 320, 320], [400, 900, 960, 540], [100, 100, 800, 800]]) {
  const f = fitContain(nw, nh, bw, bh);
  assert.equal(f.scaleX, f.scaleY); assert.equal(f.squeezed, false); assert.equal(f.upscaled, false);
  assert.ok(f.width <= nw && f.height <= nh && f.width <= bw && f.height <= bh);
  assert.ok(Math.abs(f.width / f.height - nw / nh) < 1e-9);
}
assert.equal(SHARP_IMG_STYLE.objectFit, 'contain');
assert.equal(pickSharpSource([{ width: 200, height: 200 }, { width: 800, height: 800 }], 300, 300, 2).width, 800);
assert.equal(pickSharpSource([{ width: 200, height: 200 }], 300, 300, 2).coversNeed, false);

// 3) Narrative hooks: valid, skippable, once-only, mechanics untouched.
for (const c of defaultCutscenes) assert.equal(validateCutscene(c).ok, true, c.id);
assert.equal(validateCutscene({ id: 'x', trigger: { type: 'event' }, character: 'Nobody', skippable: true, dialogue: [] }).ok, false);
assert.match(PRESENTATION.qualityTarget, /Persona\/anime/);

// 4) App + real save slot + UI wiring (fake storage/DOM, same interfaces).
const store = new Map();
const storage = { getItem: k => store.get(k) ?? null, setItem: (k, v) => store.set(k, v), removeItem: k => store.delete(k) };
const app = new DiaryApp({ storage, now: () => '2026-12-26T15:23:00-06:00' });
assert.equal(app.state().eventsToday[0].character, 'Quezada Christopher');
const d = app.writeDiary('I drew us together again.', 'happy');
assert.equal(d.cutscenes[0].character, 'Tammy Fudo');
assert.equal(app.writeDiary('Second page.').cutscenes.length, 0); // once-only
assert.equal(app.equip('tammy-pinkhair-bunnyhat').ok, true);
assert.equal(app.equip('montray-skateboard-pink').cutscenes.length, 1);
assert.equal(app.equip('demo-top').ok, false); // demo ids gone
app.saveOutfit('tammy-pinkhair-bunnyhat-look');
let r; for (let i = 0; i < 4; i++) r = app.advancePhase();
assert.deepEqual([r.day, r.phase], [2, 'morning']);
assert.equal(app.saveToSlot().ok, true); assert.ok(store.has(SAVE_KEY));
const app2 = new DiaryApp({ storage });
assert.equal(app2.loadFromSlot().ok, true);
assert.equal(app2.state().day, 2); assert.equal(app2.state().diary.length, 2);
assert.equal(app2.state().equipped.hair, 'tammy-pinkhair-bunnyhat');
assert.equal(app2.loadOutfit('tammy-pinkhair-bunnyhat-look').ok, true);
store.set(SAVE_KEY, 'not-json');
assert.equal(new DiaryApp({ storage }).loadFromSlot().reason, 'corrupt-slot');

// Minimal fake DOM for mountDiaryUI.
class FakeEl {
  constructor(tag) { this.tag = tag; this.children = []; this.style = {}; this.listeners = {}; this.attrs = {}; }
  append(...n) { this.children.push(...n); }
  replaceChildren(...n) { this.children = [...n]; }
  addEventListener(t, f) { this.listeners[t] = f; }
  setAttribute(k, v) { this.attrs[k] = v; }
  click() { this.listeners.click?.(); }
}
const fakeDoc = { createElement: t => new FakeEl(t) };
const root = new FakeEl('main');
const uiApp = new DiaryApp({ storage: { getItem: () => null, setItem: () => {}, removeItem: () => {} } });
const ui = mountDiaryUI(root, uiApp, { document: fakeDoc });
assert.match(ui.elements.status.textContent, /Day 1 — morning/);
assert.ok(ui.elements.wardrobe.children.length === realWardrobe.length);
ui.elements.input.value = 'A page only she could write.';
ui.buttons.write.click();
assert.equal(uiApp.state().diary.length, 1);
ui.buttons.advance.click();
assert.match(ui.elements.status.textContent, /Day 1 — afternoon/);
ui.buttons.save.click(); ui.buttons.load.click(); // no crash on empty/fake slot

console.log('DREAM GIRL WAVE2 GATE PASS real-remap/sharp-art/cutscene-hooks/ui-save-slot');

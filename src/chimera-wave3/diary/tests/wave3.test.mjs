import assert from 'node:assert';
import { TuningApp, FILE_GIVEN_LINES } from '../tuningApp.js';
import { validateDialogueLine } from '../cutsceneDirector.js';
import { planSharpRender, auditArtItems } from '../sharpArtHiRes.js';
import { padActions, GamepadPoller, FocusNavigator } from '../gamepad.js';
import { SaveSlots, slotKey, checksum } from '../saveSlots.js';
import { filterWardrobe, searchDiary, eventReminders, OutfitPreview } from '../polish.js';
import { realWardrobe, realEvents } from '../../../chimera-wave2/diary/realDefs.js';
import { mountTuningUI } from '../ui3.js';

const mem = () => { const m = new Map(); return { m,
  getItem: k => m.get(k) ?? null, setItem: (k, v) => m.set(k, v), removeItem: k => m.delete(k) }; };

// 1) Cutscene completion: trigger -> file-given lines -> return-to-diary; skip.
assert.equal(validateDialogueLine({ speaker: 'Tammy Fudo', text: 'x' }).ok, false); // no source
assert.equal(validateDialogueLine({ speaker: 'Nobody', text: 'x', sourcePath: 'a' }).ok, false);
for (const lines of Object.values(FILE_GIVEN_LINES)) for (const l of lines)
  assert.equal(validateDialogueLine(l).ok, true);
const st = mem(); const app = new TuningApp({ storage: st, now: () => '2026-12-26T16:19:00-06:00' });
app.writeDiary('I drew us together again.', 'happy');
assert.equal(app.director.current.id, 'cutscene:tammy-diary-glimpse');
assert.equal(app.director.currentLine().text, 'I drew us together again.');
assert.equal(app.director.advance().line.text, 'I gave you the good smile this time.');
const done = app.director.advance();
assert.deepEqual([done.how, done.returnTo, app.director.state], ['completed', 'diary', 'idle']);
app.equip('montray-skateboard-pink');
assert.equal(app.director.current.id, 'cutscene:montray-skateboard-pink');
assert.equal(app.director.skip().returnTo, 'diary');
assert.equal(app.director.history.length, 2);

// 2) Hi-res sharp: no squeeze/upscale, DPR need, letterbox flag, srcset, audit.
const p = planSharpRender({ naturalW: 1920, naturalH: 1080, boxW: 320, boxH: 320, dpr: 2,
  variants: [{ path: 'a-640.jpg', width: 640, height: 360 }, { path: 'a-1920.jpg', width: 1920, height: 1080 }] });
assert.equal(p.scaleX, p.scaleY); assert.equal(p.squeezed, false); assert.equal(p.upscaled, false);
assert.equal(p.coversDevicePixels, true); assert.match(p.srcset, /1920w/);
const small = planSharpRender({ naturalW: 100, naturalH: 100, boxW: 320, boxH: 320, dpr: 2 });
assert.deepEqual([small.width, small.letterbox, small.upscaled], [100, true, false]);
assert.equal(auditArtItems(realWardrobe).ok, true);

// 3) Controller: mapping, deadzone, edge+repeat, focus grid.
const pad = { connected: true, buttons: Array.from({ length: 16 }, (_, i) => ({ pressed: [0, 13].includes(i) })),
  axes: [0.9, 0] };
assert.deepEqual(padActions(pad).sort(), ['confirm', 'nav-down', 'nav-right']);
let t = 0; const fired = [];
const poller = new GamepadPoller({ getGamepads: () => [pad], onAction: a => fired.push(a), now: () => t });
poller.pollOnce(); poller.pollOnce(); assert.equal(fired.length, 3); // edge, no double-fire
t = 300; poller.pollOnce(); assert.equal(fired.length, 6); // held repeat
const nav = new FocusNavigator(['a', 'b', 'c', 'd'], { columns: 3 });
assert.equal(nav.move('nav-down'), 'd'); assert.equal(nav.move('nav-right'), 'd'); // clamped
assert.equal(app.handleAction('nav-right').focusedItem, realWardrobe[1].id);
assert.equal(app.handleAction('slot-next').activeSlot, 2);
assert.equal(app.handleAction('slot-prev').activeSlot, 1);

// 4) Save slots: 3 slots, v2 migration, checksum, corruption recovery.
app.saveToSlot(1); app.advancePhase(); app.saveToSlot(1); // creates backup of first
app.saveToSlot(2);
assert.deepEqual(app.slots.list().map(s => s.empty), [false, false, true]);
const raw = JSON.parse(st.m.get(slotKey(1))); assert.equal(raw.version, 3);
assert.equal(raw.checksum, checksum(raw.payload));
st.m.set(slotKey(1), 'corrupt!!');
const rec = new TuningApp({ storage: st }).loadFromSlot(1);
assert.deepEqual([rec.ok, rec.recovered], [true, true]); // backup restored
const st2 = mem(); // Wave 2 v2 envelope migrates
const payload = JSON.stringify({ day: 4, phase: 'night', diary: [], equipped: {}, savedOutfits: {} });
st2.m.set(slotKey(1), JSON.stringify({ version: 2, savedAt: 'x', payload, hooksFired: [] }));
const mig = new SaveSlots(st2).read(1);
assert.deepEqual([mig.ok, mig.envelope.version, mig.envelope.migratedFrom], [true, 3, 2]);
st2.m.set(slotKey(3), JSON.stringify({ version: 3, payload, checksum: 'deadbeef' }));
assert.equal(new SaveSlots(st2).read(3).reason, 'corrupt-slot-no-backup');

// 5) Polish: search/filter, diary search, reminders, preview commit/cancel.
assert.ok(filterWardrobe(realWardrobe, { query: 'bunnyhat' }).length === 1);
assert.ok(filterWardrobe(realWardrobe, { slot: 'accessory' }).every(w => w.slot === 'accessory'));
assert.ok(filterWardrobe(realWardrobe, { character: 'Montray Brooks' }).length === 2);
assert.equal(searchDiary([{ text: 'pink page', mood: 'happy', day: 1, phase: 'morning' }], 'pink').length, 1);
assert.equal(eventReminders(realEvents, { day: 1, phase: 'morning' })[0].when, 'now');
assert.equal(eventReminders(realEvents, { day: 1, phase: 'afternoon' })[0].when, 'next-phase');
const prev = new OutfitPreview({ hair: null }); prev.begin();
prev.tryEquip(realWardrobe[0]); assert.equal(prev.diff().length, 1);
assert.equal(prev.cancel().equipped.hair, null);
prev.begin(); prev.tryEquip(realWardrobe[0]);
assert.equal(prev.commit().equipped.hair, 'tammy-pinkhair-bunnyhat');
app.previewEquip('tammy-blackhair'); assert.equal(app.state().preview.diff.length, 1);
app.commitPreview(); assert.equal(app.state().equipped.hair, 'tammy-blackhair');

// 6) UI wiring (fake DOM): search filters, slots, cutscene line shown.
class FakeEl { constructor(tag) { this.tag = tag; this.children = []; this.style = {};
    this.listeners = {}; this.attrs = {}; }
  append(...n) { this.children.push(...n); } replaceChildren(...n) { this.children = [...n]; }
  addEventListener(t2, f) { this.listeners[t2] = f; } setAttribute(k, v) { this.attrs[k] = v; }
  click() { this.listeners.click?.(); } }
const uiApp = new TuningApp({ storage: mem() });
const ui = mountTuningUI(new FakeEl('main'), uiApp,
  { document: { createElement: t2 => new FakeEl(t2) }, getGamepads: () => [] });
assert.match(ui.elements.status.textContent, /Day 1 — morning — slot 1/);
assert.equal(ui.elements.wardrobe.children.length, realWardrobe.length);
ui.elements.search.value = 'skateboard'; ui.elements.search.listeners.input();
assert.equal(ui.elements.wardrobe.children.length, 1);
ui.elements.search.value = ''; ui.elements.search.listeners.input();
ui.elements.input.value = 'I drew us together again.'; ui.buttons.write.click();
assert.match(ui.elements.cutscene.children.map(c => c.textContent).join(' '),
  /Tammy Fudo: I drew us together again\./);
ui.buttons.skipCutscene.click(); assert.equal(ui.elements.cutscene.children.length, 0);
ui.buttons.save2.click(); ui.buttons.load2.click();
assert.match(ui.elements.status.textContent, /slot 2/);

console.log('DREAM GIRL WAVE3 GATE PASS cutscene-director/hi-res-sharp/gamepad/save-slots/polish/ui');

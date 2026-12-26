// Dream Girl Wave 3 tuning app. Muse Fringe, Dec 26.
// Wires Wave 2 DiaryApp to: cutscene director (return-to-diary), 3 robust
// save slots, search/filter, outfit preview, reminders, gamepad actions.
import { DiaryApp } from '../../chimera-wave2/diary/diaryApp.js';
import { realEvents, realWardrobe } from '../../chimera-wave2/diary/realDefs.js';
import { DiaryCalendarDressup } from '../../chimera-wave1/diary/diaryCalendarDressup.js';
import { CutsceneDirector } from './cutsceneDirector.js';
import { SaveSlots, SLOT_COUNT } from './saveSlots.js';
import { FocusNavigator } from './gamepad.js';
import { filterWardrobe, searchDiary, upcomingEvents, eventReminders, OutfitPreview } from './polish.js';

// File-given lines only (AGENTS.md / docs/production/mars-wave2-v7-approved-20261220.md,
// owner-approved wave2 v7). No other dialogue is invented anywhere in Wave 3.
export const FILE_GIVEN_LINES = Object.freeze({
  'cutscene:tammy-diary-glimpse': Object.freeze([
    { speaker: 'Tammy Fudo', text: 'I drew us together again.',
      sourcePath: 'docs/production/mars-wave2-v7-approved-20261220.md' },
    { speaker: 'Tammy Fudo', text: 'I gave you the good smile this time.',
      sourcePath: 'docs/production/mars-wave2-v7-approved-20261220.md' },
  ]),
});
export class TuningApp {
  constructor({ storage, now } = {}) {
    this.app = new DiaryApp({ storage, now });
    for (const c of this.app.hooks.cutscenes)
      if (FILE_GIVEN_LINES[c.id] && !c.dialogue?.length) c.dialogue = [...FILE_GIVEN_LINES[c.id]];
    this.director = new CutsceneDirector(this.app.hooks);
    this.slots = storage ? new SaveSlots(storage, { now }) : null;
    this.activeSlot = 1; this.preview = new OutfitPreview(this.app.system.equipped);
    this.focus = new FocusNavigator(realWardrobe.map(w => w.id), { columns: 3 });
    this.filter = { query: '', slot: '', character: '' };
  }
  state() {
    const s = this.app.state();
    return { ...s, cutscene: this.director.snapshot(), activeSlot: this.activeSlot,
      slots: this.slots ? this.slots.list() : [],
      reminders: eventReminders(realEvents, s), upcoming: upcomingEvents(realEvents, s),
      wardrobeFiltered: filterWardrobe(realWardrobe, this.filter),
      preview: this.preview.state(), focusedItem: this.focus.current() };
  }
  writeDiary(text, mood) { const r = this.app.writeDiary(text, mood); this.director.maybeStart(); return r; }
  advancePhase() { const r = this.app.advancePhase(); this.director.maybeStart();
    return { ...r, reminders: eventReminders(realEvents, this.app.state()) }; }
  equip(id) { const r = this.app.equip(id); this.director.maybeStart(); return r; }
  previewEquip(id) { const item = realWardrobe.find(w => w.id === id);
    if (!this.preview.preview) this.preview.begin(this.app.system.equipped);
    return this.preview.tryEquip(item); }
  commitPreview() { const r = this.preview.commit(); if (!r.ok) return r;
    for (const c of r.changes) if (c.to) this.equip(c.to); else this.app.unequip(c.slot);
    return r; }
  cancelPreview() { return this.preview.cancel(); }
  setFilter(f = {}) { this.filter = { ...this.filter, ...f };
    const items = filterWardrobe(realWardrobe, this.filter);
    this.focus.setItems(items.map(w => w.id)); if (items.length && this.focus.index < 0) this.focus.index = 0;
    return items; }
  searchDiary(q) { return searchDiary(this.app.system.diary, q); }
  saveToSlot(n = this.activeSlot) {
    if (!this.slots) return { ok: false, reason: 'no-storage' };
    this.activeSlot = n;
    return this.slots.write(n, { payload: this.app.system.save(),
      hooksFired: this.app.hooks.saveState(), director: this.director.saveState() });
  }
  loadFromSlot(n = this.activeSlot) {
    if (!this.slots) return { ok: false, reason: 'no-storage' };
    const r = this.slots.read(n); if (!r.ok) return r;
    try { this.app.system = DiaryCalendarDressup.load(r.envelope.payload, this.app.defs); }
    catch { return { ok: false, reason: 'corrupt-payload' }; }
    this.director.loadState(r.envelope.director || { firedOnce: r.envelope.hooksFired || [] });
    this.activeSlot = n; this.preview = new OutfitPreview(this.app.system.equipped);
    return { ok: true, slot: n, recovered: r.recovered, savedAt: r.envelope.savedAt, state: this.state() };
  }
  // Gamepad / keyboard-equivalent action dispatch (diary/calendar/dress-up).
  handleAction(action) {
    switch (action) {
      case 'nav-up': case 'nav-down': case 'nav-left': case 'nav-right':
        return { action, focusedItem: this.focus.move(action) };
      case 'confirm':
        if (this.director.current) return { action, ...this.director.advance() };
        return { action, ...this.equip(this.focus.current()) };
      case 'back-skip':
        if (this.director.current) return { action, ...this.director.skip() };
        if (this.preview.preview) return { action, ...this.cancelPreview() };
        return { action, ok: true, returnTo: 'diary' };
      case 'advance-phase': return { action, ...this.advancePhase() };
      case 'slot-prev': this.activeSlot = ((this.activeSlot + SLOT_COUNT - 2) % SLOT_COUNT) + 1;
        return { action, activeSlot: this.activeSlot };
      case 'slot-next': this.activeSlot = (this.activeSlot % SLOT_COUNT) + 1;
        return { action, activeSlot: this.activeSlot };
      case 'save': return { action, ...this.saveToSlot() };
      case 'load': return { action, ...this.loadFromSlot() };
      case 'search': return { action, focusSearch: true };
      default: return { action, ok: false, reason: 'unknown-action' };
    }
  }
}

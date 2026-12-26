// Dream Girl Wave 2 app + save slot. Muse Fringe, Dec 26.
// Wires Wave 1 DiaryCalendarDressup logic to realDefs, narrative hooks and a
// real save slot (injected storage: browser localStorage in index.html, a fake
// in tests). Repo-side only; no Spawn/Savi code touched.
import { DiaryCalendarDressup } from '../../chimera-wave1/diary/diaryCalendarDressup.js';
import { realDefs, realWardrobe } from './realDefs.js';
import { NarrativeHooks } from './narrativeHooks.js';

export const SAVE_KEY = 'dream-girl:diary-calendar-dressup:slot1';
export const SAVE_VERSION = 2;

export class SaveSlot {
  constructor(storage, key = SAVE_KEY) {
    if (!storage?.getItem || !storage?.setItem) throw new Error('SaveSlot: storage with getItem/setItem required');
    this.storage = storage; this.key = key;
  }
  write(envelope) { this.storage.setItem(this.key, JSON.stringify(envelope)); return { ok: true, key: this.key }; }
  read() {
    const raw = this.storage.getItem(this.key);
    if (raw == null) return { ok: false, reason: 'empty-slot' };
    try {
      const env = JSON.parse(raw);
      if (env.version !== SAVE_VERSION || typeof env.payload !== 'string')
        return { ok: false, reason: 'bad-envelope' };
      return { ok: true, envelope: env };
    } catch { return { ok: false, reason: 'corrupt-slot' }; }
  }
  clear() { this.storage.removeItem?.(this.key); return { ok: true }; }
}

export class DiaryApp {
  constructor({ storage, defs = realDefs, hooks = new NarrativeHooks(), now = () => new Date().toISOString() } = {}) {
    this.defs = defs; this.hooks = hooks; this.now = now;
    this.system = new DiaryCalendarDressup(defs);
    this.slot = storage ? new SaveSlot(storage) : null;
    this.wardrobeById = new Map(realWardrobe.map(w => [w.id, w]));
  }
  state() {
    const s = this.system;
    return {
      day: s.day, phase: s.phase,
      eventsToday: s.eventsToday(),
      diary: [...s.diary],
      equipped: { ...s.equipped },
      equippedItems: Object.fromEntries(Object.entries(s.equipped)
        .map(([slot, id]) => [slot, id ? (this.wardrobeById.get(id) || { id }) : null])),
      savedOutfits: structuredClone(s.savedOutfits),
      wardrobe: realWardrobe,
      queuedCutscenes: [...this.hooks.queue],
    };
  }
  writeDiary(text, mood) {
    const entry = this.system.writeDiary(text, mood);
    const cutscenes = this.hooks.evaluate({ type: 'diary-written', day: entry.day, phase: entry.phase });
    return { entry, cutscenes };
  }
  advancePhase() {
    const r = this.system.advancePhase();
    let cutscenes = [];
    for (const e of this.system.eventsToday()) {
      if (!e.phase || e.phase === r.phase)
        cutscenes = cutscenes.concat(this.hooks.evaluate({ type: 'event', eventId: e.id, day: r.day, phase: r.phase }));
    }
    return { ...r, eventsToday: this.system.eventsToday(), cutscenes };
  }
  equip(itemId) {
    const r = this.system.equip(itemId);
    const cutscenes = r.ok ? this.hooks.evaluate({ type: 'equip', itemId }) : [];
    return { ...r, cutscenes };
  }
  unequip(slot) { return this.system.unequip(slot); }
  saveOutfit(name) { return this.system.saveOutfit(name); }
  loadOutfit(name) { return this.system.loadOutfit(name); }
  saveToSlot() {
    if (!this.slot) return { ok: false, reason: 'no-storage' };
    return this.slot.write({
      version: SAVE_VERSION, savedAt: this.now(),
      payload: this.system.save(), hooksFired: this.hooks.saveState(),
    });
  }
  loadFromSlot() {
    if (!this.slot) return { ok: false, reason: 'no-storage' };
    const r = this.slot.read();
    if (!r.ok) return r;
    try {
      this.system = DiaryCalendarDressup.load(r.envelope.payload, this.defs);
    } catch { return { ok: false, reason: 'corrupt-payload' }; }
    this.hooks.loadState(r.envelope.hooksFired || []);
    return { ok: true, savedAt: r.envelope.savedAt, state: this.state() };
  }
}

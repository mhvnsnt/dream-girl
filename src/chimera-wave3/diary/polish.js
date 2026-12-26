// Dream Girl Wave 3 calendar/diary/dress-up polish. Muse Fringe, Dec 26.
const PHASES = ['morning', 'afternoon', 'evening', 'night'];
export const phaseIndex = (day, phase) => (day - 1) * 4 + Math.max(0, PHASES.indexOf(phase));
const norm = s => String(s || '').toLowerCase();
export function filterWardrobe(items = [], { query = '', slot = '', character = '' } = {}) {
  const q = norm(query).trim();
  return items.filter(it =>
    (!slot || it.slot === slot) && (!character || it.character === character) &&
    (!q || norm(`${it.id} ${it.label} ${it.character} ${it.slot}`).includes(q)));
}
export function searchDiary(entries = [], query = '') {
  const q = norm(query).trim(); if (!q) return [...entries];
  return entries.filter(e => norm(`${e.text} ${e.mood} day ${e.day} ${e.phase}`).includes(q));
}
export function upcomingEvents(events = [], { day, phase }, withinPhases = 8) {
  const now = phaseIndex(day, phase);
  return events.map(e => ({ ...e, inPhases: phaseIndex(e.day, e.phase || 'morning') - now }))
    .filter(e => e.inPhases >= 0 && e.inPhases <= withinPhases)
    .sort((a, b) => a.inPhases - b.inPhases);
}
export function eventReminders(events = [], clock) {
  // Reminder fires the phase before an event, and again when it is now.
  return upcomingEvents(events, clock, 1).map(e => ({
    eventId: e.id, title: e.title, character: e.character,
    when: e.inPhases === 0 ? 'now' : 'next-phase', inPhases: e.inPhases }));
}
export class OutfitPreview {
  constructor(equipped = {}) { this.committed = { ...equipped }; this.preview = null; }
  begin(equipped = this.committed) { this.committed = { ...equipped }; this.preview = { ...equipped };
    return this.state(); }
  tryEquip(item) {
    if (!this.preview) this.begin();
    if (!item?.id || !item?.slot) return { ok: false, reason: 'bad-item' };
    const replaced = this.preview[item.slot]; this.preview[item.slot] = item.id;
    return { ok: true, slot: item.slot, item: item.id, replaced, state: this.state() };
  }
  diff() {
    if (!this.preview) return [];
    return Object.keys(this.preview).filter(s => this.preview[s] !== this.committed[s])
      .map(s => ({ slot: s, from: this.committed[s], to: this.preview[s] }));
  }
  commit() { if (!this.preview) return { ok: false, reason: 'no-preview' };
    const changes = this.diff(); this.committed = { ...this.preview }; this.preview = null;
    return { ok: true, equipped: { ...this.committed }, changes }; }
  cancel() { const changes = this.diff(); this.preview = null;
    return { ok: true, equipped: { ...this.committed }, discarded: changes }; }
  state() { return { committed: { ...this.committed },
    preview: this.preview ? { ...this.preview } : null, diff: this.diff() }; }
}

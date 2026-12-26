// Cutscene/narrative hooks. Muse Fringe, Wave 2 Dec 26.
// Hooks are additive: they queue presentation beats after diary/calendar/
// dress-up mechanics run; they never remove, block or replace a mechanic.
// No dialogue is invented here — lines are the owner's to write (writing rule,
// LAWS.md); beats reference file-given cast/cut names only.
import { CAST, realEvents } from './realDefs.js';

export const defaultCutscenes = realEvents.map(e => ({
  id: `cutscene:${e.id}`, trigger: { type: 'event', eventId: e.id },
  character: e.character, title: e.title, sourcePath: e.sourcePath,
  presentation: 'diary-page cutscene: manga black-and-white into full color',
  dialogue: [], skippable: true, once: true,
})).concat([
  { id: 'cutscene:tammy-diary-glimpse', trigger: { type: 'diary-written' },
    character: 'Tammy Fudo', title: 'Tammy Fudo — diary page glimpse',
    sourcePath: 'docs/VISION.md',
    presentation: 'diary-page cutscene: mystery lead glimpse, side characters carry the scene',
    dialogue: [], skippable: true, once: true },
  { id: 'cutscene:montray-skateboard-pink',
    trigger: { type: 'equip', itemId: 'montray-skateboard-pink' },
    character: 'Montray Brooks', title: 'Montray Brooks — DG_MONTRAY_PROP_SKATEBOARD_PINK',
    sourcePath: 'episodes/ep01/montray-puppet/pieces/DG_MONTRAY_PROP_SKATEBOARD_PINK.png',
    presentation: 'dress-up reveal cutscene beat',
    dialogue: [], skippable: true, once: false },
]);

export function validateCutscene(c) {
  const names = new Set(CAST.map(x => x.name));
  if (!c?.id || !c?.trigger?.type) return { ok: false, reason: 'missing-id-or-trigger' };
  if (!names.has(c.character)) return { ok: false, reason: 'character-not-file-given' };
  if (c.skippable !== true) return { ok: false, reason: 'must-be-skippable' };
  if (!Array.isArray(c.dialogue)) return { ok: false, reason: 'dialogue-must-be-array' };
  return { ok: true };
}

export class NarrativeHooks {
  constructor(cutscenes = defaultCutscenes) {
    this.cutscenes = [];
    for (const c of cutscenes) this.register(c);
    this.firedOnce = new Set(); this.queue = [];
  }
  register(c) {
    const v = validateCutscene(c);
    if (!v.ok) throw new Error(`invalid cutscene ${c?.id}: ${v.reason}`);
    this.cutscenes.push(c); return c;
  }
  // context: {type, eventId?, itemId?, day?, phase?}
  evaluate(context) {
    const fired = [];
    for (const c of this.cutscenes) {
      const t = c.trigger;
      if (t.type !== context.type) continue;
      if (t.eventId && t.eventId !== context.eventId) continue;
      if (t.itemId && t.itemId !== context.itemId) continue;
      if (c.once && this.firedOnce.has(c.id)) continue;
      if (c.once) this.firedOnce.add(c.id);
      this.queue.push(c); fired.push(c);
    }
    return fired;
  }
  next() { return this.queue.shift() || null; }   // player may skip: just call next()
  skipAll() { const n = this.queue.length; this.queue = []; return n; }
  saveState() { return [...this.firedOnce]; }
  loadState(ids = []) { this.firedOnce = new Set(ids); this.queue = []; }
}

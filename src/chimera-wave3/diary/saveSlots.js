// Dream Girl Wave 3 save-slot robustness. Muse Fringe, Dec 26.
// 3 slots, v3 envelope + checksum, per-slot backup, corruption recovery from
// backup, and migration of Wave 2 v2 envelopes (slot1 key unchanged).
export const SLOT_COUNT = 3;
export const SAVE_VERSION_3 = 3;
export const slotKey = n => `dream-girl:diary-calendar-dressup:slot${n}`;
export const backupKey = n => `${slotKey(n)}:backup`;
export function checksum(str) { // FNV-1a, integrity only (not security)
  let h = 0x811c9dc5;
  for (let i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; }
  return h.toString(16).padStart(8, '0');
}
function validPayload(p) {
  try { const d = JSON.parse(p);
    return Number.isFinite(d.day) && typeof d.phase === 'string' && Array.isArray(d.diary)
      && d.equipped && typeof d.equipped === 'object';
  } catch { return false; }
}
export function migrateEnvelope(env) {
  if (!env || typeof env.payload !== 'string') return null;
  if (env.version === SAVE_VERSION_3) {
    return env.checksum === checksum(env.payload) && validPayload(env.payload) ? env : null;
  }
  if (env.version === 2 && validPayload(env.payload)) { // Wave 2 envelope
    return { ...env, version: SAVE_VERSION_3, checksum: checksum(env.payload), migratedFrom: 2 };
  }
  return null;
}
export class SaveSlots {
  constructor(storage, { now = () => new Date().toISOString() } = {}) {
    if (!storage?.getItem || !storage?.setItem) throw new Error('SaveSlots: storage required');
    this.storage = storage; this.now = now;
  }
  checkSlot(n) { if (!Number.isInteger(n) || n < 1 || n > SLOT_COUNT) throw new Error(`slot must be 1..${SLOT_COUNT}`); }
  write(n, { payload, hooksFired = [], director = null } = {}) {
    this.checkSlot(n);
    if (!validPayload(payload)) return { ok: false, reason: 'bad-payload' };
    const prev = this.storage.getItem(slotKey(n));
    if (prev && migrateEnvelope(safeParse(prev))) this.storage.setItem(backupKey(n), prev);
    const env = { version: SAVE_VERSION_3, slot: n, savedAt: this.now(), payload,
      hooksFired, director, checksum: checksum(payload) };
    this.storage.setItem(slotKey(n), JSON.stringify(env));
    return { ok: true, slot: n, savedAt: env.savedAt, checksum: env.checksum };
  }
  read(n) {
    this.checkSlot(n);
    const raw = this.storage.getItem(slotKey(n));
    if (raw == null) return { ok: false, reason: 'empty-slot', slot: n };
    const env = migrateEnvelope(safeParse(raw));
    if (env) return { ok: true, slot: n, envelope: env, recovered: false };
    const bak = migrateEnvelope(safeParse(this.storage.getItem(backupKey(n))));
    if (bak) { this.storage.setItem(slotKey(n), JSON.stringify(bak));
      return { ok: true, slot: n, envelope: bak, recovered: true, reason: 'recovered-from-backup' }; }
    return { ok: false, reason: 'corrupt-slot-no-backup', slot: n };
  }
  list() {
    return Array.from({ length: SLOT_COUNT }, (_, i) => i + 1).map(n => {
      const r = this.read(n);
      if (!r.ok) return { slot: n, empty: r.reason === 'empty-slot', reason: r.reason };
      const d = JSON.parse(r.envelope.payload);
      return { slot: n, empty: false, savedAt: r.envelope.savedAt, day: d.day, phase: d.phase,
        diaryEntries: d.diary.length, recovered: r.recovered, version: r.envelope.version };
    });
  }
  clear(n) { this.checkSlot(n); this.storage.removeItem?.(slotKey(n));
    this.storage.removeItem?.(backupKey(n)); return { ok: true, slot: n }; }
}
function safeParse(raw) { try { return raw == null ? null : JSON.parse(raw); } catch { return null; } }

// Dream Girl Wave 3 cutscene completion. Muse Fringe, Dec 26.
// Completes Wave 2 hooks: trigger -> play -> advance/skip -> return-to-diary.
// No dialogue invented: a line is accepted only if file-given in repo
// ({speaker: file-given cast name, text, sourcePath}); default beats keep
// dialogue: [] until owner lines land in repo.
import { CAST } from '../../chimera-wave2/diary/realDefs.js';
const CAST_NAMES = new Set(CAST.map(c => c.name));
export function validateDialogueLine(line) {
  if (!line || !CAST_NAMES.has(line.speaker)) return { ok: false, reason: 'speaker-not-file-given' };
  if (!String(line.text || '').trim()) return { ok: false, reason: 'empty-line' };
  if (!line.sourcePath) return { ok: false, reason: 'line-needs-repo-sourcePath' };
  return { ok: true };
}
export class CutsceneDirector {
  constructor(hooks) {
    if (!hooks?.queue || !hooks?.evaluate) throw new Error('CutsceneDirector: NarrativeHooks required');
    this.hooks = hooks; this.current = null; this.lineIndex = 0;
    this.state = 'idle'; this.history = []; this.returnTo = 'diary';
  }
  trigger(context) { const fired = this.hooks.evaluate(context); this.maybeStart(); return fired; }
  maybeStart() {
    if (this.current || !this.hooks.queue.length) return this.current;
    const c = this.hooks.next();
    for (const line of c.dialogue || []) {
      const v = validateDialogueLine(line);
      if (!v.ok) throw new Error(`cutscene ${c.id} dialogue rejected: ${v.reason}`);
    }
    this.current = c; this.lineIndex = 0; this.state = 'playing';
    return c;
  }
  currentLine() { return this.current?.dialogue?.[this.lineIndex] || null; }
  advance() {
    if (!this.current) return { ok: false, reason: 'no-cutscene', returnTo: this.returnTo };
    if (this.lineIndex < (this.current.dialogue?.length || 0) - 1) {
      this.lineIndex++; return { ok: true, state: 'playing', line: this.currentLine() };
    }
    return this.finish('completed');
  }
  skip() {
    if (!this.current) { const n = this.hooks.skipAll(); return { ok: true, skippedQueued: n, returnTo: this.returnTo, state: 'idle' }; }
    return this.finish('skipped');
  }
  skipAll() { const queued = this.hooks.skipAll(); const r = this.current ? this.finish('skipped') : null;
    return { ok: true, skippedQueued: queued, ...(r || {}), returnTo: this.returnTo, state: this.state }; }
  finish(how) {
    const done = { id: this.current.id, title: this.current.title, how, linesShown: this.lineIndex + ((this.current.dialogue?.length) ? 1 : 0) };
    this.history.push(done); this.current = null; this.lineIndex = 0;
    const next = this.maybeStart();
    this.state = next ? 'playing' : 'idle';
    return { ok: true, ...done, state: this.state, next: next?.id || null, returnTo: next ? 'cutscene' : this.returnTo };
  }
  snapshot() { return { state: this.state, current: this.current?.id || null, lineIndex: this.lineIndex,
    queued: this.hooks.queue.map(c => c.id), history: [...this.history], returnTo: this.returnTo }; }
  saveState() { return { history: this.history, firedOnce: this.hooks.saveState() }; }
  loadState(s = {}) { this.history = Array.isArray(s.history) ? s.history : [];
    this.hooks.loadState(s.firedOnce || []); this.current = null; this.state = 'idle'; }
}

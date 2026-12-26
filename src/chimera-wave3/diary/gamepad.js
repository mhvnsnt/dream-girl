// Dream Girl Wave 3 controller input. Muse Fringe, Dec 26.
// Standard-mapping gamepad -> diary/calendar/dress-up actions. Pure mapping +
// edge detection are headless-testable; polling uses injected getGamepads.
export const GAMEPAD_ACTIONS = Object.freeze({
  0: 'confirm', 1: 'back-skip', 2: 'search', 3: 'advance-phase',
  4: 'slot-prev', 5: 'slot-next', 9: 'save', 8: 'load',
  12: 'nav-up', 13: 'nav-down', 14: 'nav-left', 15: 'nav-right',
});
export function padActions(pad, { deadzone = 0.35 } = {}) {
  if (!pad) return [];
  const out = [];
  (pad.buttons || []).forEach((b, i) => { if (b?.pressed && GAMEPAD_ACTIONS[i]) out.push(GAMEPAD_ACTIONS[i]); });
  const [ax = 0, ay = 0] = pad.axes || [];
  if (ax <= -deadzone) out.push('nav-left'); if (ax >= deadzone) out.push('nav-right');
  if (ay <= -deadzone) out.push('nav-up'); if (ay >= deadzone) out.push('nav-down');
  return [...new Set(out)];
}
export class GamepadPoller {
  constructor({ getGamepads, onAction, repeatMs = 220, now = () => Date.now() } = {}) {
    if (typeof getGamepads !== 'function' || typeof onAction !== 'function')
      throw new Error('GamepadPoller: getGamepads + onAction required');
    Object.assign(this, { getGamepads, onAction, repeatMs, now, held: new Map(), running: false });
  }
  pollOnce() {
    const pads = this.getGamepads() || [];
    const pad = [...pads].find(p => p?.connected !== false && p);
    const actions = padActions(pad); const t = this.now(); const fired = [];
    for (const a of actions) {
      const since = this.held.get(a);
      if (since == null || t - since >= this.repeatMs) { this.held.set(a, t); fired.push(a); this.onAction(a); }
    }
    for (const a of [...this.held.keys()]) if (!actions.includes(a)) this.held.delete(a);
    return fired;
  }
  start(raf = globalThis.requestAnimationFrame) {
    if (!raf || this.running) return false; this.running = true;
    const loop = () => { if (!this.running) return; this.pollOnce(); raf(loop); };
    raf(loop); return true;
  }
  stop() { this.running = false; this.held.clear(); }
}
export class FocusNavigator {
  constructor(ids = [], { columns = 3 } = {}) { this.setItems(ids); this.columns = Math.max(1, columns); this.index = ids.length ? 0 : -1; }
  setItems(ids) { this.ids = [...ids]; if (this.index >= this.ids.length) this.index = this.ids.length - 1; }
  current() { return this.index >= 0 ? this.ids[this.index] : null; }
  move(action) {
    if (!this.ids.length) return null;
    const d = { 'nav-right': 1, 'nav-left': -1, 'nav-down': this.columns, 'nav-up': -this.columns }[action] || 0;
    this.index = Math.min(this.ids.length - 1, Math.max(0, this.index + d));
    return this.current();
  }
}

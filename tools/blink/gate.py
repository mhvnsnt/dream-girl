"""Blink gate for the whole repo: finds every blink.json under episodes/ and checks it.
  - the cut's current frames ("current_dirs") must PASS the blink check;
  - every version listed under "must_fail" (a known-bad blink, like CUT 001R v3) must still
    FAIL, so nobody can quietly loosen the check until a bad blink slips through.
Writes each check's numbers to the cut's evidence/blink-check-<name>.txt.
Usage: gate.py [REPO_ROOT]     exit 1 if anything is wrong"""
import glob, io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spec import load_spec
from check import run

def main():
    root = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
    specs = sorted(glob.glob(os.path.join(root, 'episodes', '**', 'blink.json'), recursive=True))
    bad = 0
    for p in specs:
        s = load_spec(p)
        if 'eyes' not in s:
            print(f'BLINK GATE: {p}: no eye lines yet; run tools/blink/measure.py on it'); bad += 1; continue
        ev = os.path.join(s['_dir'], 'evidence'); os.makedirs(ev, exist_ok=True)
        jobs = [('current', s['current_dirs'], True)] + [(k, d, False) for k, d in s.get('must_fail', {}).items()]
        for name, dirs, want_pass in jobs:
            buf = io.StringIO()
            ok = run(s, dirs, *s['check_range'], out=lambda t: buf.write(t + '\n'))
            with open(os.path.join(ev, f'blink-check-{name}.txt'), 'w') as f:
                f.write(f"{s.get('cut', '')} {s.get('character', '')} — frames: {', '.join(dirs)}\n" + buf.getvalue())
            good = ok == want_pass
            bad += not good
            verdict = 'PASS' if ok else 'FAIL'
            print(f"BLINK GATE: {s.get('cut', p)} {name}: {verdict} ({'as it should' if good else 'WRONG: expected ' + ('PASS' if want_pass else 'FAIL')})")
    if not specs:
        print('BLINK GATE: no blink.json found')
    print(f'BLINK GATE DONE problems={bad}')
    sys.exit(1 if bad else 0)

if __name__ == '__main__':
    main()

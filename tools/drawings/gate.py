"""Drawing-rate gate for the whole repo: every episodes/**/drawings.json is measured.
A cut marked "deliverable" below its target FAILS (exit 1). A cut "in production" below target is
reported with how many drawings it's missing, and can't be called finished or delivered.
Writes each cut's numbers to its evidence/drawing-rate.txt."""
import glob, io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drawing_rate import load_spec, measure

root = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
bad = 0
for p in sorted(glob.glob(os.path.join(root, 'episodes', '**', 'drawings.json'), recursive=True)):
    s = load_spec(p); buf = io.StringIO()
    dps, missing, _ = measure(s, out=lambda t: buf.write(t + '\n'))
    ev = os.path.join(s['_dir'], 'evidence'); os.makedirs(ev, exist_ok=True)
    open(os.path.join(ev, 'drawing-rate.txt'), 'w').write(f"{s.get('cut', p)} — target {s['target_dps']} ({s.get('target_reason', '')})\n" + buf.getvalue())
    ok = dps >= s['target_dps'] - 1e-6; status = s.get('status', 'in production')
    if status == 'deliverable' and not ok:
        bad += 1
    print(f"DRAWING GATE: {s.get('cut', p)}: {dps:.2f} real drawings/sec vs target {s['target_dps']} -> "
          f"{'MEETS' if ok else 'BELOW, ' + str(missing) + ' drawings missing'} [{status}]")
print(f'DRAWING GATE DONE problems={bad}')
sys.exit(1 if bad else 0)

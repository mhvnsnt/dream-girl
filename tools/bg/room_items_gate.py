"""ROOM ITEMS GATE (owner 2026-12-18): no repeated plushies; shelves carry her real items.

Checks production/backgrounds/textures/ROOM-ITEMS.json and tools/bg/sets.py:
 - every item names at least one picture that exists in the repo (where it was seen);
 - every item has its own builder in tools/bg/tammy_items.py, and no two builders share a body;
 - no item is placed twice in a room (across shelf, bed and near shelf);
 - sets.py takes room items only through room_items.Room and no longer loops one procedural plush shape.
Self-test: a registry with a repeated item must FAIL. Writes production/backgrounds/evidence/room-items-gate.txt.
Plain Python (no bpy)."""
import ast, json, os, re, sys, copy
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def check(reg, items_src, sets_src):
    errs = []
    tree = ast.parse(items_src)
    fns = {n.name: ast.dump(ast.Module(body=n.body, type_ignores=[])) for n in tree.body if isinstance(n, ast.FunctionDef) and not n.name.startswith('_')}
    seen_bodies = {}
    for name, body in fns.items():
        if body in seen_bodies: errs.append(f"builders {seen_bodies[body]} and {name} are the same model")
        seen_bodies.setdefault(body, name)
    for it, rec in reg['items'].items():
        if it not in fns: errs.append(f"{it}: no builder in tools/bg/tammy_items.py")
        if not rec.get('seen_in'): errs.append(f"{it}: names no picture it was seen in")
        for p in rec.get('seen_in', []):
            if not os.path.exists(os.path.join(ROOT, p)): errs.append(f"{it}: picture missing: {p}")
    for room, spots in reg['rooms'].items():
        allit = [i for lst in spots.values() for i in lst]
        for i in set(allit):
            if allit.count(i) > 1: errs.append(f"{room}: '{i}' placed {allit.count(i)} times")
            if i not in reg['items']: errs.append(f"{room}: '{i}' is not in the item list")
        if f'room_items.Room("{room}")' not in sets_src: errs.append(f"{room}: sets.py does not take its items through room_items.Room")
    if re.search(r'PLUSH_\{i\}_(body|head)', sets_src): errs.append("sets.py still loops the old procedural plush shape (PLUSH_{i})")
    return errs

def main():
    reg = json.load(open(os.path.join(ROOT, 'production/backgrounds/textures/ROOM-ITEMS.json')))
    isrc = open(os.path.join(ROOT, 'tools/bg/tammy_items.py')).read(); ssrc = open(os.path.join(ROOT, 'tools/bg/sets.py')).read()
    errs = check(reg, isrc, ssrc)
    bad = copy.deepcopy(reg); r = next(iter(bad['rooms'].values())); r['shelf'] = r['shelf'] + [r['shelf'][0]]
    st = check(bad, isrc, ssrc + '\nPLUSH_{i}_body')
    if len(st) < 2: errs.append('self-test: a repeated item / looped plush was not caught')
    n = sum(len(l) for s in reg['rooms'].values() for l in s.values())
    out = [f"ROOM ITEMS GATE: {'PASS' if not errs else 'FAIL'}", f"items in the list: {len(reg['items'])}; placed: {n}; self-test caught {len(st)} planted problems"] + ['  ' + e for e in errs]
    os.makedirs(os.path.join(ROOT, 'production/backgrounds/evidence'), exist_ok=True)
    open(os.path.join(ROOT, 'production/backgrounds/evidence/room-items-gate.txt'), 'w').write('\n'.join(out) + '\n')
    print('\n'.join(out)); sys.exit(1 if errs else 0)

if __name__ == '__main__':
    main()

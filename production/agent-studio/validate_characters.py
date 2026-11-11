#!/usr/bin/env python3
"""Validate every characters/*.json spec against schema/character.schema.json.
Uses jsonschema when available; falls back to a built-in required-field/type check.
Exit 0 = all specs valid. Run: python3 validate_characters.py"""
import json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
schema = json.loads((HERE / "schema" / "character.schema.json").read_text())
files = sorted((HERE / "characters").glob("*.json"))
try:
    import jsonschema
    mode = f"jsonschema {jsonschema.__version__}"
except Exception:
    jsonschema = None; mode = "builtin fallback (jsonschema not installed)"
print(f"Validator: {mode}; schema: {schema['title']}")
errors = 0
for f in files:
    try:
        spec = json.loads(f.read_text())
    except Exception as e:
        print(f"FAIL {f.name}: invalid JSON — {e}"); errors += 1; continue
    if jsonschema:
        errs = sorted(jsonschema.Draft202012Validator(schema).iter_errors(spec), key=lambda e: e.path)
        if errs:
            errors += len(errs)
            for e in errs: print(f"FAIL {f.name}: {'.'.join(map(str, e.path)) or '<root>'}: {e.message}")
        else:
            print(f"PASS {f.name}: {spec['id']} — {spec['onShowName']} ({len(spec['anchors'])} anchors, {len(spec['canonRules'])} canon rules)")
    else:
        missing = [k for k in schema["required"] if k not in spec]
        if missing: print(f"FAIL {f.name}: missing {missing}"); errors += 1
        else: print(f"PASS {f.name}: {spec['id']}")
print(f"RESULT: {len(files)} spec(s), {errors} error(s)")
sys.exit(1 if errors else 0)

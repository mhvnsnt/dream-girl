"""Room items: every shelf/bed/near-shelf slot takes one of the character's real items from
production/backgrounds/textures/ROOM-ITEMS.json, built by tools/bg/tammy_items.py.

ROOM ITEMS LAW (owner 2026-12-18): no repeated plushies; the shelf holds the items that actually appear
in the pictures of her and her room. A room hands out each item once; asking for more than the record
lists, or finishing with a different count, is a hard error, so a set can never fall back to looping one
procedural shape. Plain Python (no bpy): the gate imports it too."""
import json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
REG = os.path.join(ROOT, "production/backgrounds/textures/ROOM-ITEMS.json")

def load():
    return json.load(open(REG))

class Room:
    def __init__(self, name):
        self.name = name; self.spots = load()["rooms"][name]; self.used = {k: 0 for k in self.spots}; self.taken = []
    def take(self, spot):
        lst = self.spots[spot]
        if self.used[spot] >= len(lst):
            raise SystemExit(f"ROOM ITEMS LAW: '{self.name}' {spot} has more slots than items ({len(lst)}). "
                             "Add another real item to ROOM-ITEMS.json, never repeat one.")
        it = lst[self.used[spot]]; self.used[spot] += 1
        if it in self.taken:
            raise SystemExit(f"ROOM ITEMS LAW: '{it}' placed twice in {self.name}")
        self.taken.append(it); return it
    def done(self):
        for k, lst in self.spots.items():
            if self.used[k] != len(lst):
                raise SystemExit(f"ROOM ITEMS LAW: '{self.name}' {k} used {self.used[k]} of {len(lst)} recorded items")

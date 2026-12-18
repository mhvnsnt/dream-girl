"""Poster walls: every wall slot takes its poster from production/backgrounds/textures/POSTER-WALLS.json.

POSTER WALL LAW (owner 2026-12-18): "those posters in the background ... there's too many repeated
ones ... Make more various posters so there's no repeat posters on the wall."
A wall hands out each of its posters once. Asking for more posters than the wall lists is a hard error,
and finishing a wall with fewer slots than it records is a hard error, so a set can never quietly
fall back to repeating posters. Plain Python (no bpy): the gate imports it too.
"""
import json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
REG = os.path.join(ROOT, "production/backgrounds/textures/POSTER-WALLS.json")


def load():
    return json.load(open(REG))


class Wall:
    def __init__(self, name):
        self.name = name
        w = load()["walls"][name]
        self.posters, self.slots, self.i = list(w["posters"]), w["slots"], 0

    def take(self):
        if self.i >= len(self.posters):
            raise SystemExit(f"POSTER WALL LAW: wall '{self.name}' has more slots than posters "
                             f"({len(self.posters)} listed). Add new posters to POSTER-WALLS.json, never repeat one.")
        f = self.posters[self.i]; self.i += 1
        return f

    def done(self):
        if self.i != self.slots:
            raise SystemExit(f"POSTER WALL LAW: wall '{self.name}' used {self.i} slots but POSTER-WALLS.json "
                             f"records {self.slots}. Update the record (and the gate) with the set.")

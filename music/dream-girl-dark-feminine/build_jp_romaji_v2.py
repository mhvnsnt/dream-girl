#!/usr/bin/env python3
"""Build the romaji JP line for the dark feminine song (line 2 of
dream-girl-dark-feminine-vocals-v2.json).

Adapted from the gecs lane's build_jp_romaji.py (same method, this song's
lyrics): per-note words (Approach B -- REQUIRED): the JSON notes carry no
'syllabic' marks, so phonemize() defaults every group to "syllabic=single",
i.e. every syllable-note is its own word and lookup() is called on that
note's `word` field. So each note's `word` MUST be its own romaji chunk.

Kana -> romaji via pykakasi (Hepburn). Kanji readings: pykakasi where
correct, fixed against the draft romaji (ground truth in LYRICS-draft.md)
where it picks the wrong (onyomi / standalone) reading. Trailing sokuon
(っ) is replaced by the geminate consonant of the next chunk (t for
ch/sh/ts -- っち=tchi, っし=tshi, っつ=ttsu). Particle は is "wa", へ is "e".
Middle dot ・ is a separator, not a sound.

Draft format here (differs from gecs): numbered lines
`N. <JP> (<romaji>)` under "## JAPANESE"; repeats are "same as" and add
no new lines (the repeated JP text is already in the map from its first
occurrence). The final-chorus tag line 8 is a numbered line whose romaji
parens carry a ", hard stop" annotation (stripped).

Verification is PER WORD-GROUP: each JSON word-group's syllables
concatenated must match a draft JP line, and the chunk romaji concatenated
must equal that line's romaji. One group is TWO identical lines back to
back (bridge line 4 + final-chorus line 1, same `word` text, adjacent) --
it is split at the note boundary where the first half equals a draft line.
Mismatches are reported; nothing is silently fixed. Only when ALL groups
verify does the script write dream-girl-dark-feminine-vocals-jp-romaji-v2.json
(line 2 restructured; melisma notes untouched; line 1 copied unchanged).
The original JSON is NOT modified.
"""
import json, re, copy
import pykakasi

WORKDIR = "/home/hatch/workspace/_dreamgirl-dark-feminine-20261114"
k = pykakasi.kakasi()

def pk(t):
    # Hepburn romaji; strip punctuation that pykakasi passes through
    # (、 -> ",", ？ -> "？", — -> "—", spaces) so chunk romaji is pure letters.
    return re.sub(r"[^A-Za-z]", "", "".join(r["hepburn"] for r in k.convert(t)))

# single-kanji readings (pykakasi picks onyomi/standalone) -- THIS song's lyrics
KANJI_OVERRIDES = {
    "書": "ka",    # 書く kaku
    "黒": "kuro",  # 黒い kuroi
    "輝": "kagaya",# 輝く kagayaku (stem)
    "開": "a",     # 開ける akeru / 開く aku (chunk holds only the first mora; け/い is the next chunk)
    "足": "ta",    # 足りる tariru
    "言": "i",     # 言う iu
    "知": "shi",   # 知る shiru
    "思": "omo",   # 思う omou
    "残": "noko",  # 残る nokoru (stem)
    "欲": "ho",    # 欲しい hoshii (stem)
    "決": "kes",   # 決して kesshite
    "取": "to",    # 取る toru
    "乾": "kawa",  # 乾く kawaku (stem; pykakasi gives "inui")
    "終": "o",     # 終わる owaru (stem before わ)
    "読": "yo",    # 読む yomu
    "近": "chika", # 近い chikai
    "眠": "nemu",  # 眠る nemuru
    "起": "o",     # 起きる okiru (chunk holds only the first mora; き is the next chunk)
    "着": "ki",    # 着る kiru
    "引": "hi",    # 引く hiku (stem)
    "瞬": "mabata",# 瞬き mabataki
    "紅": "beni",  # 口紅 kuchibeni
    "静": "shizu", # 静か shizuka
    "消": "ki",    # 消える kieru
    "深": "fuka",  # 深い fukai
}

# whole-chunk overrides
CHUNK_OVERRIDES = {
    "へ": "e",     # particle へ = e
    "一つ": "hitotsu",  # 一つ hitotsu (pykakasi gives "ichitsu")
}

def first_consonant(romaji):
    if romaji.startswith(("ch", "sh", "ts")):
        return "t"
    if romaji and romaji[0] not in "aeiou":
        return romaji[0]
    return ""

def kanji_romaji(run, prev_chunk, next_chunk):
    if len(run) == 1:
        c = run
        if c == "光":
            return "hika" if next_chunk == "る" else "hikari"
        if c == "女":
            return "jo" if prev_chunk in ("彼", "少") else "onna"
        if c in KANJI_OVERRIDES:
            return KANJI_OVERRIDES[c]
        return pk(c)
    if run in KANJI_OVERRIDES:
        return KANJI_OVERRIDES[run]
    return pk(run)

def chunk_romaji(chunk, prev_chunk, next_chunk):
    chunk = chunk.replace("・", "").replace("·", "")
    if not chunk:
        return ""
    if chunk in CHUNK_OVERRIDES:
        return CHUNK_OVERRIDES[chunk]
    if chunk.endswith(("っ", "ッ")):
        base = chunk_romaji(chunk[:-1], prev_chunk, None) if len(chunk) > 1 else ""
        nxt = chunk_romaji(next_chunk, chunk, None) if next_chunk else ""
        return base + first_consonant(nxt)
    parts = re.findall(r"[\u4e00-\u9fff]+|[^\u4e00-\u9fff]+", chunk)
    out = []
    for p in parts:
        if re.match(r"^[\u4e00-\u9fff]+$", p):
            out.append(kanji_romaji(p, prev_chunk, next_chunk))
        else:
            r = pk(p)
            if "は" in p:
                r = r.replace("ha", "wa", 1)
            if "を" in p:
                # particle を is pronounced "o", not "wo" (draft romaji ground truth)
                r = r.replace("wo", "o")
            out.append(r)
    return "".join(out)

def norm_key(jp):
    return re.sub(r"[\s()（）…]", "", jp)

def norm_romaji(r):
    return re.sub(r"[^A-Za-z]", "", r).lower()

# --- parse the draft into (jp line -> romaji line)
draft = open(f"{WORKDIR}/LYRICS-draft.md").read()
jp_sec = draft.split("## JAPANESE")[1].split("## SYLLABLE SLOTS")[0]
line_map = {}
n_lines = 0
for line in jp_sec.splitlines():
    s = line.strip()
    m = re.match(r"^(?:\d+[–-]?\d*\.\s*)?(.+?)\s*\(([^)]+)\)\s*$", s)
    if not m:
        continue
    jp_text, romaji = m.group(1).strip(), m.group(2).strip()
    if not re.search(r"[\u3040-\u30ff\u4e00-\u9fff]", jp_text):
        continue
    romaji = romaji.replace(", hard stop", "").strip()
    key = norm_key(jp_text)
    rl = norm_romaji(romaji)
    if key in line_map and line_map[key] != rl:
        print(f"CONFLICT for {key!r}: {line_map[key]!r} vs {rl!r}")
    line_map[key] = rl
    n_lines += 1
print(f"draft jp lines in map: {len(line_map)} (parsed {n_lines})")

# --- load JSON line 2, group notes into words (by word field, in order)
d = json.load(open(f"{WORKDIR}/dream-girl-dark-feminine-vocals-v2.json"))
notes = d["lines"][1]["notes"]
syll_notes = [n for n in notes if n.get("syllable")]
idx_of = {id(n): i for i, n in enumerate(syll_notes)}
words = []
cur = None
for n in notes:
    if not n.get("syllable"):
        continue
    w = n.get("word")
    if cur is None or cur["word"] != w:
        cur = {"word": w, "notes": []}
        words.append(cur)
    cur["notes"].append(n)
print(f"json word-groups: {len(words)}")

def neighbours(n):
    i = idx_of[id(n)]
    prev = syll_notes[i - 1]["syllable"] if i > 0 else None
    nxt = syll_notes[i + 1]["syllable"] if i + 1 < len(syll_notes) else None
    return prev, nxt

def romaji_for_note(n):
    prev, nxt = neighbours(n)
    return chunk_romaji(n["syllable"], prev, nxt)

# --- per-group verification (with doubled-line split)
mismatch = 0
nomatch = 0
romaji_of_note = {}
for wd in words:
    syll_text = "".join(n["syllable"] for n in wd["notes"])
    key = norm_key(syll_text)
    exp = line_map.get(key)
    if exp is not None:
        got_parts = []
        for n in wd["notes"]:
            r = romaji_for_note(n)
            romaji_of_note[id(n)] = r
            got_parts.append(r)
        got = "".join(got_parts)
        if got != exp:
            mismatch += 1
            print(f"MISMATCH word {wd['word']!r}")
            print(f"  chunks: {[n['syllable'] for n in wd['notes']]}")
            print(f"  got:      {got!r}")
            print(f"  expected: {exp!r}")
        continue
    # not a single line: try splitting into two draft lines at a note boundary
    split_ok = False
    chunks = [n["syllable"] for n in wd["notes"]]
    for cut in range(1, len(chunks)):
        left = norm_key("".join(chunks[:cut]))
        right = norm_key("".join(chunks[cut:]))
        e1, e2 = line_map.get(left), line_map.get(right)
        if e1 is not None and e2 is not None:
            got1 = "".join(romaji_for_note(n) for n in wd["notes"][:cut])
            got2 = "".join(romaji_for_note(n) for n in wd["notes"][cut:])
            for n in wd["notes"]:
                romaji_of_note[id(n)] = romaji_for_note(n)
            if got1 != e1 or got2 != e2:
                mismatch += 1
                print(f"MISMATCH (split) word {wd['word']!r} cut@{cut}")
                print(f"  chunks: {chunks}")
                print(f"  got:      {(got1 + ' | ' + got2)!r}")
                print(f"  expected: {(e1 + ' | ' + e2)!r}")
            split_ok = True
            break
    if not split_ok:
        print(f"NO DRAFT LINE: word {wd['word']!r} syllables {syll_text!r}")
        nomatch += 1
print(f"\nword-groups checked: {len(words)}, mismatches: {mismatch}, no-draft-line: {nomatch}")

if mismatch == 0 and nomatch == 0:
    print("ALL WORD-GROUPS VERIFIED -- writing the romaji JSON")
    out = copy.deepcopy(d)
    for on, nn in zip(notes, out["lines"][1]["notes"]):
        if on.get("syllable"):
            r = romaji_of_note[id(on)]
            nn["syllable"] = r
            nn["word"] = r
            nn["syllabic"] = "single"
    with open(f"{WORKDIR}/dream-girl-dark-feminine-vocals-jp-romaji-v2.json", "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("wrote dream-girl-dark-feminine-vocals-jp-romaji-v2.json")
    d2 = json.load(open(f"{WORKDIR}/dream-girl-dark-feminine-vocals-jp-romaji-v2.json"))
    n2 = d2["lines"][1]["notes"]
    print(f"line2 notes: {len(n2)} (was {len(notes)}), "
          f"romaji notes: {sum(1 for x in n2 if x.get('syllable'))}, "
          f"melisma untouched: {sum(1 for x in n2 if x.get('melisma'))}")
    print(f"line1 unchanged: {d2['lines'][0] == d['lines'][0]}")
else:
    print("FIX OVERRIDES AND RE-RUN -- no JSON written")

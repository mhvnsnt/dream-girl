#!/usr/bin/env python3
"""Build the romaji JP line for the gecs song (line 2 of dream-girl-gecs-vocals-v2.json).

Per-note words (Approach B -- REQUIRED, not a preference): the JSON notes
carry no 'syllabic' marks, so phonemize() defaults every group to
"syllabic=single", i.e. every syllable-note is its own word and lookup()
is called on that note's `word` field. So each note's `word` MUST be its
own romaji chunk -- a full-word romaji would be sung in full on EVERY
note of the word. (This is also why the EN line repeats whole words on
multi-syllable notes -- pre-existing, flagged separately, not touched here.)

Kana -> romaji via pykakasi (Hepburn). Kanji readings: pykakasi where
correct, fixed against the draft romaji (ground truth in LYRICS-draft.md)
where it picks the wrong (onyomi / standalone) reading. Trailing sokuon
(っ) is replaced by the geminate consonant of the next chunk (t for
ch/sh/ts -- っち=tchi, っし=tshi, っつ=ttsu). Particle は is "wa", へ is "e".
Middle dot ・ is a separator, not a sound.

Verification is PER WORD: each JSON word's syllables concatenated must
match a draft JP line (spaces/parens/… removed), and the chunk romaji
concatenated must equal that line's romaji. Mismatches are reported;
nothing is silently fixed. Only when ALL 63 words verify does the script
write dream-girl-gecs-vocals-v2-jp-romaji.json (line 2 restructured;
melisma notes untouched; line 1 copied unchanged). The original JSON is
NOT modified.
"""
import json, re, copy
import pykakasi

WORKDIR = "/home/hatch/workspace/_dreamgirl-gecs-song-20261114"
k = pykakasi.kakasi()

def pk(t):
    return "".join(r["hepburn"] for r in k.convert(t))

# single-kanji verb-stem / special readings (pykakasi picks onyomi/standalone)
KANJI_OVERRIDES = {
    "描": "ega",    # 描く egaku
    "開": "hira",   # 開く hiraku
    "閉": "to",     # 閉じる tojiru
    "踊": "odo",    # 踊る odoru
    "止": "ya",     # 止める yameru
    "言": "i",      # 言える ieru
    "知": "shi",    # 知る shiru
    "会": "a",      # 会う au
    "床": "yuka",   # 床 yuka (floor)
    "時": "ji",     # 時間 jikan
    "潰": "tsubu",  # 潰す tsubusu -> stem tsubu
    "楽": "tano",   # 楽しい tanoshii
    "行": "i",      # 行く iku
    "住": "su",     # 住む sumu
    "見": "mi",     # 見る miru
    "聞": "ki",     # 聞く kiku
    "思": "omo",    # 思う omou
    "眠": "nemu",   # 眠る nemuru
    "入": "hai",    # 入れる haireru
    "足": "ta",     # 足りる tariru
    "深": "fuka",   # 深い fukai
    "逃": "noga",   # 逃す nogasu
    "日": "nik",    # 日記 nikki
    "君": "kimi",   # 君 kimi
    "早": "haya",   # 早く hayaku (pykakasi "sou" alone)
}

# whole-chunk overrides (yōon split across chunks / particles)
CHUNK_OVERRIDES = {
    "のチ": "nocha",   # チャンス: チ+ャ = cha (ャ is in the next chunk)
    "ャン": "n",       # チャンス: the small ャ belongs to the previous チ
    "へ": "e",         # particle へ = e
}

def first_consonant(romaji):
    # geminate: っ doubles the following consonant; for ch/sh/ts the
    # underlying consonant is /t/ (っち=tchi, っし=tshi, っつ=ttsu).
    if romaji.startswith(("ch", "sh", "ts")):
        return "t"
    if romaji and romaji[0] not in "aeiou":
        return romaji[0]
    return ""

def kanji_romaji(run, prev_chunk, next_chunk):
    if len(run) == 1:
        c = run
        if c == "書":
            return "ga" if (prev_chunk and "落" in prev_chunk) else "ka"
        if c == "落":
            # 落書き rakugaki (next chunk is 書) vs 落ちる ochiru (else)
            return "raku" if (next_chunk and "書" in next_chunk) else "o"
        if c == "光":
            return "hika" if next_chunk == "る" else "hikari"
        if c == "彼":
            return "kano" if next_chunk == "女" else "kare"
        if c == "女":
            return "jo" if prev_chunk in ("彼", "少") else "onna"
        if c == "一":
            return "i" if next_chunk == "緒" else pk(c)
        if c == "緒":
            return "ssho" if prev_chunk == "一" else pk(c)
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
            out.append(r)
    return "".join(out)

# --- parse the draft into (jp line -> romaji line)
draft = open(f"{WORKDIR}/LYRICS-draft.md").read()
jp_sec = draft.split("## JAPANESE")[1].split("## TIMING MAP")[0]
parts = re.split(r"### \[([^\]]+)\]", jp_sec)
line_map = {}
for i in range(1, len(parts), 2):
    name = parts[i].strip()
    body = parts[i + 1]
    jp_lines = []
    for line in body.splitlines():
        s = line.strip()
        if not s or s.startswith("*") or s.startswith("#"):
            continue
        if re.search(r"[\u3040-\u30ff\u4e00-\u9fff]", s):
            jp_lines.append(s)
    m = re.search(r"\*\((.*?)\)\*", body, re.S)
    romaji_block = m.group(1) if m else ""
    romaji_lines = [re.sub(r"[^A-Za-z]", "", p).lower() for p in romaji_block.split("/")]
    if len(jp_lines) != len(romaji_lines):
        print(f"WARNING section {name!r}: {len(jp_lines)} jp lines vs {len(romaji_lines)} romaji lines")
    for jl, rl in zip(jp_lines, romaji_lines):
        key = re.sub(r"[\s()（）…]", "", jl)
        # sound-equivalence normalisation: the draft writes the っちゃ
        # geminate informally as "cch" (nacchatta); Hepburn is "tch"
        # (natchatta) -- same sound, and "tch" is what the EN G2P reads
        # as the geminate /t/ + /ch/. Normalise the draft to Hepburn here
        # so the verification compares sounds, not spellings.
        rl = rl.replace("cch", "tch")
        if key in line_map and line_map[key] != rl:
            print(f"CONFLICT for {key!r}: {line_map[key]!r} vs {rl!r}")
        line_map[key] = rl
print(f"draft lines in map: {len(line_map)}")

# --- load JSON line 2, group notes into words (by word field, in order)
d = json.load(open(f"{WORKDIR}/dream-girl-gecs-vocals-v2.json"))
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
print(f"json words: {len(words)}")

def neighbours(n):
    i = idx_of[id(n)]
    prev = syll_notes[i - 1]["syllable"] if i > 0 else None
    nxt = syll_notes[i + 1]["syllable"] if i + 1 < len(syll_notes) else None
    return prev, nxt

# --- per-word verification
mismatch = 0
nomatch = 0
romaji_of_note = {}
for wd in words:
    syll_text = "".join(n["syllable"] for n in wd["notes"])
    exp = line_map.get(syll_text)
    got_parts = []
    for n in wd["notes"]:
        prev, nxt = neighbours(n)
        r = chunk_romaji(n["syllable"], prev, nxt)
        romaji_of_note[id(n)] = r
        got_parts.append(r)
    got = "".join(got_parts)
    if exp is None:
        print(f"NO DRAFT LINE: word {wd['word']!r} syllables {syll_text!r} got {got!r}")
        nomatch += 1
    elif got != exp:
        mismatch += 1
        print(f"MISMATCH word {wd['word']!r}")
        print(f"  chunks: {[n['syllable'] for n in wd['notes']]}")
        print(f"  got:      {got!r}")
        print(f"  expected: {exp!r}")
print(f"\nwords checked: {len(words)}, mismatches: {mismatch}, no-draft-line: {nomatch}")

if mismatch == 0 and nomatch == 0:
    print("ALL WORDS VERIFIED -- writing the romaji JSON")
    out = copy.deepcopy(d)
    for on, nn in zip(notes, out["lines"][1]["notes"]):
        if on.get("syllable"):
            r = romaji_of_note[id(on)]
            nn["syllable"] = r
            nn["word"] = r
            nn["syllabic"] = "single"
    import time as _time
    _probe = f"{WORKDIR}/.wall-probe"
    for _i in range(240):
        try:
            open(_probe, "w").write("ok")
            import os as _os
            _os.unlink(_probe)
            break
        except OSError:
            if _i % 10 == 0:
                print(f"  [wall] closed, waiting... (attempt {_i+1})", flush=True)
            _time.sleep(30)
    with open(f"{WORKDIR}/dream-girl-gecs-vocals-v2-jp-romaji.json", "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("wrote dream-girl-gecs-vocals-v2-jp-romaji.json")
    d2 = json.load(open(f"{WORKDIR}/dream-girl-gecs-vocals-v2-jp-romaji.json"))
    n2 = d2["lines"][1]["notes"]
    print(f"line2 notes: {len(n2)} (was {len(notes)}), "
          f"romaji notes: {sum(1 for x in n2 if x.get('syllable'))}, "
          f"melisma untouched: {sum(1 for x in n2 if x.get('melisma'))}")
    print(f"line1 unchanged: {d2['lines'][0] == d['lines'][0]}")
else:
    print("FIX OVERRIDES AND RE-RUN -- no JSON written")

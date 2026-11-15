#!/usr/bin/env python3
"""Build the sing.py vocals.json for the Dream Girl dark feminine song
"dream girl (dark feminine)" — 150 BPM, Ab major, 112 bars.

The topline (topline.mid track 1) is the pitch skeleton: 443 notes, C4-Eb5.
Unlike the sibling gecs song, THIS topline already matches the lyric density:
each 2-bar line has 9 notes (verse/chorus) or 6 (pre-chorus) or 8 (bridge),
and each lyric line has 8-9 / 6 / 8 syllables. So every phrase uses mode
'tag': topline notes directly, syllables assigned in order, extra notes are
melisma holds. No re-rhythming.
Line 1 = English draft lyrics. Line 2 = Japanese draft lyrics (kana, same
melody, morae chunked per line to the same note count — same rule as the
theme's JP line).

Notes: {when, dur, pitch, syllable, tied, melisma, hyphen, extender, word}
  - when/dur in WHOLE notes (1 bar = 1 whole note at 150 BPM).
  - pitch is the topline MIDI (verses C4-Ab4, choruses Ab4-Eb5 — no shift).
  - melisma notes (syllable None, melisma True) hold the last syllable.
  - Hyphenated syllables reassemble into whole words for the phonemizer.
Usage: ~/workspace/_dreamgirl-theme-vocal-avanna-20261113/venv/bin/python3 build_vocals_json.py
Output: dream-girl-dark-feminine-vocals.json in this folder.
"""
import json
from pathlib import Path

import mido

HERE = Path(__file__).resolve().parent
TOPLINE = HERE / "topline.mid"
OUT = HERE / "dream-girl-dark-feminine-vocals.json"
TEMPO = 150
TICKS = 480  # ticks per beat in topline.mid

# Phrases: (name, bar_start_0idx, bar_end_0idx_exclusive, mode)
# All 'tag' — the topline already matches lyric density.
PHRASES = [
    ("intro-tag", 6, 8, "tag"),
    ("verse1-line1", 8, 10, "tag"),
    ("verse1-line2", 10, 12, "tag"),
    ("verse1-line3", 12, 14, "tag"),
    ("verse1-line4", 14, 16, "tag"),
    ("verse1-line5", 16, 18, "tag"),
    ("verse1-line6", 18, 20, "tag"),
    ("verse1-line7", 20, 22, "tag"),
    ("verse1-line8", 22, 24, "tag"),
    ("pre1-line1", 24, 26, "tag"),
    ("pre1-line2", 26, 28, "tag"),
    ("pre1-line3", 28, 30, "tag"),
    ("pre1-line4", 30, 32, "tag"),
    ("chorus1-line1", 32, 34, "tag"),
    ("chorus1-line2", 34, 36, "tag"),
    ("chorus1-line3", 36, 38, "tag"),
    ("chorus1-line4", 38, 40, "tag"),
    ("chorus1-line5", 40, 42, "tag"),
    ("chorus1-line6", 42, 44, "tag"),
    ("chorus1-line7", 44, 46, "tag"),
    ("chorus1-line8", 46, 48, "tag"),
    ("verse2-line1", 48, 50, "tag"),
    ("verse2-line2", 50, 52, "tag"),
    ("verse2-line3", 52, 54, "tag"),
    ("verse2-line4", 54, 56, "tag"),
    ("verse2-line5", 56, 58, "tag"),
    ("verse2-line6", 58, 60, "tag"),
    ("verse2-line7", 60, 62, "tag"),
    ("verse2-line8", 62, 64, "tag"),
    ("pre2-line1", 64, 66, "tag"),
    ("pre2-line2", 66, 68, "tag"),
    ("pre2-line3", 68, 70, "tag"),
    ("pre2-line4", 70, 72, "tag"),
    ("chorus2-line1", 72, 74, "tag"),
    ("chorus2-line2", 74, 76, "tag"),
    ("chorus2-line3", 76, 78, "tag"),
    ("chorus2-line4", 78, 80, "tag"),
    ("chorus2-line5", 80, 82, "tag"),
    ("chorus2-line6", 82, 84, "tag"),
    ("chorus2-line7", 84, 86, "tag"),
    ("chorus2-line8", 86, 88, "tag"),
    ("bridge-line1", 88, 90, "tag"),
    ("bridge-line2", 90, 92, "tag"),
    ("bridge-line3", 92, 94, "tag"),
    ("bridge-line4", 94, 96, "tag"),
    ("final-line1", 96, 98, "tag"),
    ("final-line2", 98, 100, "tag"),
    ("final-line3", 100, 102, "tag"),
    ("final-line4", 102, 104, "tag"),
    ("final-line5", 104, 106, "tag"),
    ("final-line6", 106, 108, "tag"),
    ("final-line7", 108, 110, "tag"),
    ("final-line8", 110, 112, "tag"),
]

# EN lines per phrase. "-" marks a syllable break inside a word.
EN = {
    "intro-tag": ["dream girl, dream girl"],
    "verse1-line1": ["I write it in pink on a black page"],
    "verse1-line2": ["the ink don't dry, it just wants more"],
    "verse1-line3": ["mir-ror says ba-by, look at you glow"],
    "verse1-line4": ["the night is mine and I'm not done"],
    "verse1-line5": ["di-a-ry o-pen, the se-cret's out"],
    "verse1-line6": ["you read one line and you want the book"],
    "verse1-line7": ["I keep the key where the pink light falls"],
    "verse1-line8": ["come clos-er, ba-by, it's not e-nough"],
    "pre1-line1": ["turn the page, turn the light"],
    "pre1-line2": ["black and white to col-or"],
    "pre1-line3": ["feel the pull, feel the heat"],
    "pre1-line4": ["say my name, say it twice"],
    "chorus1-line1": ["dream girl, dream girl, it's not e-nough"],
    "chorus1-line2": ["give me the night, give me the pink"],
    "chorus1-line3": ["dream girl, dream girl, want it all"],
    "chorus1-line4": ["take the pen, take the page, take me"],
    "chorus1-line5": ["it's not e-nough, it's nev-er e-nough"],
    "chorus1-line6": ["one more kiss and I want the rest"],
    "chorus1-line7": ["dream girl, dream girl, it's not e-nough"],
    "chorus1-line8": ["give me more, give me more, give me all"],
    "verse2-line1": ["the cit-y sleeps but the pink stays up"],
    "verse2-line2": ["I wear the dark like a sec-ond skin"],
    "verse2-line3": ["your eyes on me and I feel the pull"],
    "verse2-line4": ["don't look a-way, don't blink, don't stop"],
    "verse2-line5": ["the book is o-pen, the end-ing's mine"],
    "verse2-line6": ["I write the rules in a lip-stick line"],
    "verse2-line7": ["you want the girl in the pho-to-graph"],
    "verse2-line8": ["she's right here, ba-by, it's not e-nough"],
    "pre2-line1": ["turn the page, turn the light"],
    "pre2-line2": ["black and white to col-or"],
    "pre2-line3": ["feel the pull, feel the heat"],
    "pre2-line4": ["say my name, say it twice"],
    "chorus2-line1": ["dream girl, dream girl, it's not e-nough"],
    "chorus2-line2": ["give me the night, give me the pink"],
    "chorus2-line3": ["dream girl, dream girl, want it all"],
    "chorus2-line4": ["take the pen, take the page, take me"],
    "chorus2-line5": ["it's not e-nough, it's nev-er e-nough"],
    "chorus2-line6": ["one more kiss and I want the rest"],
    "chorus2-line7": ["dream girl, dream girl, it's not e-nough"],
    "chorus2-line8": ["give me more, give me more, give me all"],
    "bridge-line1": ["qui-et now, just the ink and me"],
    "bridge-line2": ["the pink fades out, the black stays deep"],
    "bridge-line3": ["you thought you knew me, you don't know"],
    "bridge-line4": ["dream girl, dream girl, not e-nough"],
    "final-line1": ["dream girl, dream girl, it's not e-nough"],
    "final-line2": ["give me the night, give me the pink"],
    "final-line3": ["dream girl, dream girl, want it all"],
    "final-line4": ["take the pen, take the page, take me"],
    "final-line5": ["it's not e-nough, it's nev-er e-nough"],
    "final-line6": ["one more kiss and I want the rest"],
    "final-line7": ["dream girl, dream girl, it's not e-nough"],
    "final-line8": ["give me more — dream girl"],
}

# JP lines per phrase (kana). Morae are split by the splitter below and chunked
# PER LINE to the phrase's note count (word boundaries kept — same rule as the
# theme's JP line).
JP = {
    "intro-tag": ["ドリームガール", "ドリームガール"],
    "verse1-line1": ["ピンクで書く黒いページ"],
    "verse1-line2": ["インクは乾かない、もっと欲しい"],
    "verse1-line3": ["鏡よベイビー、輝いてる"],
    "verse1-line4": ["夜は私のもの、まだ終わらない"],
    "verse1-line5": ["日記を開けて、秘密がバレる"],
    "verse1-line6": ["一行読めば、本が欲しくなる"],
    "verse1-line7": ["鍵はピンクの光の中"],
    "verse1-line8": ["もっと近くに、まだ足りない"],
    "pre1-line1": ["ページをめくれ、光をつけて"],
    "pre1-line2": ["白黒からカラーへ"],
    "pre1-line3": ["引力を感じて、熱を感じて"],
    "pre1-line4": ["私の名前を、二度言って"],
    "chorus1-line1": ["ドリームガール、まだ足りない"],
    "chorus1-line2": ["夜をちょうだい、ピンクをちょうだい"],
    "chorus1-line3": ["ドリームガール、全部欲しい"],
    "chorus1-line4": ["ペンを取って、ページを取って、私を取って"],
    "chorus1-line5": ["足りない、決して足りない"],
    "chorus1-line6": ["もう一つのキス、残り全部"],
    "chorus1-line7": ["ドリームガール、まだ足りない"],
    "chorus1-line8": ["もっと、もっと、全部ちょうだい"],
    "verse2-line1": ["街は眠る、ピンクは起きてる"],
    "verse2-line2": ["闇を着るの、第二の肌"],
    "verse2-line3": ["あなたの目が、私を引く"],
    "verse2-line4": ["目をそらさないで、瞬きしないで"],
    "verse2-line5": ["本は開いてる、結末は私のもの"],
    "verse2-line6": ["ルールを書くの、口紅の線で"],
    "verse2-line7": ["写真の女の子が欲しいんでしょ"],
    "verse2-line8": ["ここにいるよベイビー、まだ足りない"],
    "pre2-line1": ["ページをめくれ、光をつけて"],
    "pre2-line2": ["白黒からカラーへ"],
    "pre2-line3": ["引力を感じて、熱を感じて"],
    "pre2-line4": ["私の名前を、二度言って"],
    "chorus2-line1": ["ドリームガール、まだ足りない"],
    "chorus2-line2": ["夜をちょうだい、ピンクをちょうだい"],
    "chorus2-line3": ["ドリームガール、全部欲しい"],
    "chorus2-line4": ["ペンを取って、ページを取って、私を取って"],
    "chorus2-line5": ["足りない、決して足りない"],
    "chorus2-line6": ["もう一つのキス、残り全部"],
    "chorus2-line7": ["ドリームガール、まだ足りない"],
    "chorus2-line8": ["もっと、もっと、全部ちょうだい"],
    "bridge-line1": ["静かに、インクと私だけ"],
    "bridge-line2": ["ピンクは消える、黒は深い"],
    "bridge-line3": ["知ってると思った？まだ知らない"],
    "bridge-line4": ["ドリームガール、まだ足りない"],
    "final-line1": ["ドリームガール、まだ足りない"],
    "final-line2": ["夜をちょうだい、ピンクをちょうだい"],
    "final-line3": ["ドリームガール、全部欲しい"],
    "final-line4": ["ペンを取って、ページを取って、私を取って"],
    "final-line5": ["足りない、決して足りない"],
    "final-line6": ["もう一つのキス、残り全部"],
    "final-line7": ["ドリームガール、まだ足りない"],
    "final-line8": ["もっと — ドリームガール"],
}

SMALL_KANA = set("ぁぃぅぇぉゃゅょっー")


def split_morae(s):
    """Split a kana string into morae: small kana and ー attach to the previous mora."""
    out = []
    for ch in s:
        if ch in SMALL_KANA and out:
            out[-1] += ch
        else:
            out.append(ch)
    return out


def en_syllables(lines):
    """Return a list of (syllable, word, hyphen_flag) in order."""
    res = []
    for line in lines:
        for word in line.split():
            clean = word.strip(",.!?…—")
            parts = word.split("-")
            for i, p in enumerate(parts):
                p_clean = p.strip(",.!?…—")
                if not p_clean:
                    continue
                res.append((p_clean, clean, i < len(parts) - 1))
    return res


def chunk_morae(morae, n):
    """Group a morae list into n chunks as evenly as possible (1-2 morae each)."""
    if n <= 0 or not morae:
        return []
    if len(morae) <= n:
        return morae
    base = len(morae) // n
    rem = len(morae) % n
    chunks = []
    i = 0
    for k in range(n):
        size = base + (1 if k < rem else 0)
        chunks.append("".join(morae[i:i + size]))
        i += size
    return [c for c in chunks if c]


def jp_chunks_for_phrase(name, n_notes):
    """Chunk the phrase's JP lines into n_notes kana chunks, per line (word
    boundaries kept). Returns a list of (chunk, line_word) in order."""
    lines = JP[name]
    morae_per_line = [split_morae(l) for l in lines]
    total = sum(len(m) for m in morae_per_line)
    if total == 0 or n_notes <= 0:
        return []
    # allocate notes per line, proportional to morae, at least 1 per line
    alloc = [max(1, round(n_notes * len(m) / total)) for m in morae_per_line]
    # adjust the sum to exactly n_notes
    while sum(alloc) > n_notes:
        j = max(range(len(alloc)), key=lambda k: alloc[k])
        if alloc[j] <= 1:
            break
        alloc[j] -= 1
    while sum(alloc) < n_notes:
        j = max(range(len(alloc)), key=lambda k: len(morae_per_line[k]) / alloc[k])
        alloc[j] += 1
    out = []
    for line, morae, n in zip(lines, morae_per_line, alloc):
        for c in chunk_morae(morae, n):
            out.append((c, line))
    return out


def topline_notes():
    """Parse topline.mid track 1 -> list of (start_beat, dur_beats, pitch)."""
    mid = mido.MidiFile(str(TOPLINE))
    track = mid.tracks[1]
    notes = []
    tick = 0
    open_notes = {}
    for msg in track:
        tick += msg.time
        if msg.type == "note_on" and msg.velocity > 0:
            open_notes[msg.note] = tick
        elif msg.type in ("note_off",) or (msg.type == "note_on" and msg.velocity == 0):
            if msg.note in open_notes:
                start = open_notes.pop(msg.note)
                notes.append((start / TICKS, (tick - start) / TICKS, msg.note))
    notes.sort()
    return notes


def note(when_beat, dur_beats, pitch, syllable, word, hyphen=False, melisma=False):
    return {"when": when_beat / 4, "dur": dur_beats / 4, "pitch": pitch,
            "syllable": syllable, "tied": False, "melisma": melisma,
            "hyphen": hyphen, "extender": False, "word": word}


def build_en(notes):
    out = []
    for name, b0, b1, mode in PHRASES:
        tnotes = [n for n in notes if b0 * 4 <= n[0] < b1 * 4]
        syls = en_syllables(EN[name])
        if len(syls) > len(tnotes):
            raise SystemExit(f"{name}: {len(syls)} EN syllables > {len(tnotes)} topline notes")
        for i, (s, d, p) in enumerate(tnotes):
            if i < len(syls):
                syll, word, hyph = syls[i]
                out.append(note(s, d, p, syll, word, hyph))
            else:
                out.append(note(s, d, p, None, None, melisma=True))
    out.sort(key=lambda n: n["when"])
    return out


def build_jp(notes, en_notes):
    """JP uses the EN note grid (same when/dur/pitch); morae chunked per line."""
    out = []
    for name, b0, b1, mode in PHRASES:
        tnotes = [n for n in notes if b0 * 4 <= n[0] < b1 * 4]
        en_here = [n for n in en_notes if b0 <= n["when"] < b1]
        n_en = sum(1 for n in en_here if n["syllable"])
        chunks = jp_chunks_for_phrase(name, n_en)
        for i, (s, d, p) in enumerate(tnotes):
            if i < len(chunks):
                chunk, word = chunks[i]
                out.append(note(s, d, p, chunk, word))
            else:
                out.append(note(s, d, p, None, None, melisma=True))
    out.sort(key=lambda n: n["when"])
    return out


def main():
    notes = topline_notes()
    print(f"topline: {len(notes)} notes, range {min(n[2] for n in notes)}-{max(n[2] for n in notes)}")
    en = build_en(notes)
    jp = build_jp(notes, en)
    doc = {
        "score": "dream-girl-dark-feminine",
        "tempo": TEMPO,
        "lines": [
            {"line": 1, "voice": "vocal", "staff": 0, "metres": [], "musicxml": None, "notes": en},
            {"line": 2, "voice": "vocal", "staff": 0, "metres": [], "musicxml": None, "notes": jp},
        ],
    }
    OUT.write_text(json.dumps(doc, ensure_ascii=False, indent=1))
    for label, line in (("EN", en), ("JP", jp)):
        sung = [n for n in line if n["syllable"]]
        print(f"{label} notes: {len(line)} (sung {len(sung)}, melisma {len(line) - len(sung)}), "
              f"range {min(n['pitch'] for n in line)}-{max(n['pitch'] for n in line)}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()

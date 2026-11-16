#!/usr/bin/env python3
"""Build the sing.py vocals.json v2 for the Dream Girl hyperpop song
"dream girl (pink ink)" — 170 BPM, C# minor, 88 bars.

v2 REDO (deep-study rebuild): the topline (topline-v2.mid track 1) is the pitch
skeleton transposed DOWN 6 semitones: F4-A#4 (63-68), median F4 (65) — the
reference vocal center is E4-F#4 (64-66); v1 sang a perfect fifth too high.
EN notes carry `syllabic` marks (begin/middle/end/single) derived from the
hyphen flags, so multi-syllable words are split across their notes instead of
the whole word being sung on every note (v1: 72 spots / 163 notes illegible).
JP keeps the romaji per-note-word fix (no syllabic marks: each romaji chunk
is its own word, looked up on its own).

The topline (topline-v2.mid track 1) is the pitch skeleton: 165 notes, F4-A#4.
The lyrics (LYRICS-draft.md) are DENSER than the topline — the reference sings
~0.5 beats/note, the topline has ~1 note per 2 beats. So each phrase is
re-rhythmed onto an eighth-note grid (0.5 beats/note): the topline pitch at
that grid slot is the note pitch, and lyric syllables fill the slots in order.
The topline's pitch contour is preserved; the rhythm follows the words.
Line 1 = English draft lyrics. Line 2 = Japanese draft lyrics (kana, same
melody, morae chunked per line to the same note count — same rule as the
theme's JP line).

Notes: {when, dur, pitch, syllable, tied, melisma, hyphen, extender, word}
  - when/dur in WHOLE notes (1 bar = 1 whole note at 170 BPM).
  - pitch is the topline MIDI (v2 tenor: F4-A#4, no octave shift).
  - melisma notes (syllable None, melisma True) hold the last syllable.
  - Hyphenated syllables reassemble into whole words for the phonemizer.
Usage: python3 build_vocals_v2.py
Output: dream-girl-gecs-vocals-v2.json in this folder.
"""
import json
from pathlib import Path

import mido

HERE = Path(__file__).resolve().parent
TOPLINE = HERE / "topline-v2.mid"
OUT = HERE / "dream-girl-gecs-vocals-v2.json"
TEMPO = 170
TICKS = 480  # ticks per beat in topline.mid

# Phrases: (name, bar_start_0idx, bar_end_0idx_exclusive, mode)
# mode 'dense' = eighth-note grid, syllables in order; 'tag' = topline notes directly.
PHRASES = [
    ("intro-tag", 0, 2, "tag"),
    ("verse1-phrase1", 4, 8, "dense"),
    ("verse1-phrase2", 8, 12, "dense"),
    ("verse1-phrase3", 12, 16, "dense"),
    ("verse1-phrase4", 16, 20, "dense"),
    ("chorus-phrase1", 20, 24, "dense"),
    ("chorus-phrase2", 24, 28, "dense"),
    ("chorus-phrase3", 28, 32, "dense"),
    ("chorus-phrase4", 32, 36, "dense"),
    ("verse2-phrase1", 36, 40, "dense"),
    ("verse2-phrase2", 40, 44, "dense"),
    ("verse2-phrase3", 44, 48, "dense"),
    ("verse2-phrase4", 48, 52, "dense"),
    ("bridge-phrase1", 52, 56, "dense"),
    ("drop-call1", 56, 58, "dense"),
    ("bridge-phrase2", 58, 60, "dense"),  # ADDED: no topline notes here; pitches fixed below
    ("finalchorus-phrase1", 60, 64, "dense"),
    ("finalchorus-phrase2", 64, 68, "dense"),
    ("finalchorus-phrase3", 68, 72, "dense"),
    ("finalchorus-phrase4", 72, 76, "dense"),
    ("outro-tag", 76, 78, "dense"),
    ("outro-phrase", 84, 88, "tag"),
]
# Fixed pitches for bridge-phrase2 (bars 58-59, no topline): B4 hold, then A4, then B4.
BRIDGE2_PITCHES = [65] * 8 + [63] * 6 + [65] * 2  # 16 slots (v2: -6 semitones)

# EN lines per phrase. "-" marks a syllable break inside a word.
EN = {
    "intro-tag": ["dream girl, dream girl"],
    "verse1-phrase1": [
        "I was flip-ping through the pa-ges just to kill time",
        "pink high-light-er, black ink, I missed the line",
        "I ne-ver e-ven got to learn her name",
    ],
    "verse1-phrase2": [
        "now the di-a-ry's closed and I can't",
        "e-ver say her name",
        "This pink is go-ing to my head",
        "I'm draw-ing things I should-n't draw",
    ],
    "verse1-phrase3": [
        "she's danc-ing round in-side my room",
        "I could-n't draw a-noth-er day",
        "This pink is go-ing to my head",
    ],
    "verse1-phrase4": [
        "I'm draw-ing things I should-n't draw",
        "she's danc-ing round in-side my room",
        "I could-n't go, go, go, go",
    ],
    "chorus-phrase1": [
        "Oh my god, what the hell",
        "dream girl, dream girl, write it in pink",
        "ink on my hands, ink on the floor",
    ],
    "chorus-phrase2": [
        "I don't e-ven care, give me more",
        "What the hell, make it stop",
        "the di-a-ry's o-pen, here right now",
    ],
    "chorus-phrase3": [
        "black and white, then col-or",
        "pink light in the dark",
        "Tam-my's in the pa-ges, Tam-my's in my head",
    ],
    "chorus-phrase4": [
        "B&W man-ga, pink and red",
        "I did-n't wan-na fall this fast",
        "but she just went and made it fun, fun, fun, fun",
    ],
    "verse2-phrase1": [
        "We were in the class-room",
        "I was just dood-ling",
        "you were do-ing home-work",
        "I was do-ing pink things",
        "you were talk-ing teach-ers",
    ],
    "verse2-phrase2": [
        "I was talk-ing stars",
        "Ja-nae's got the buck-les",
        "gloss-y like a car",
        "I'll ne-ver leave",
        "I'll live in-side the pa-ges",
    ],
    "verse2-phrase3": [
        "you won't find the words",
        "when you turn the page",
        "you'll just hear the di-a-ry sing",
        "you'll think that's o-kay",
        "you'll just hum a-long",
    ],
    "verse2-phrase4": [
        "Dream girl, dream girl, ev-ery-bo-dy knows",
        "she's the one I wan-na be",
        "Dream girl, dream girl, ev-ery-bo-dy knows",
        "she's the one I wan-na be",
    ],
    "bridge-phrase1": [
        "You keep on knock-ing on the di-a-ry door",
        "she's sleep-ing in my head",
        "you can't come in, you can't come in",
    ],
    "drop-call1": [
        "not e-nough, not e-nough",
        "you blew your last try, last try",
    ],
    "bridge-phrase2": [
        "Blue guard-i-an, red guard-i-an",
        "Nep-tune blue, dream so deep",
        "dream girl",
    ],
    "finalchorus-phrase1": [
        "Oh my god, what the hell",
        "dream girl, dream girl, write it in pink",
        "ink on my hands, ink on the floor",
    ],
    "finalchorus-phrase2": [
        "I don't e-ven care, give me more",
        "What the hell, make it stop",
        "the di-a-ry's o-pen, here right now",
    ],
    "finalchorus-phrase3": [
        "black and white, then col-or",
        "pink light in the dark",
        "Tam-my's in the pa-ges, Tam-my's in my head",
    ],
    "finalchorus-phrase4": [
        "B&W man-ga, pink and red",
        "ev-ery-bo-dy's in the di-a-ry, ev-ery-bo-dy's show-ing love",
        "dream girl, the girl in the di-a-ry",
    ],
    "outro-tag": [
        "dream girl",
        "write it in pink",
    ],
    "outro-phrase": ["dream girl"],
}

# JP lines per phrase (kana). Morae are split by the splitter below and chunked
# PER LINE to the phrase's note count (word boundaries kept — same rule as the
# theme's JP line).
JP = {
    "intro-tag": ["ドリームガール", "ドリームガール"],
    "verse1-phrase1": ["ページをめくって時間を潰して", "ピンクのマーカー黒いインク", "名前も知らない会ったこともない"],
    "verse1-phrase2": ["日記は閉じてもう言えない", "このピンク頭の中", "描いちゃいけないものを描く", "部屋の中で踊ってる"],
    "verse1-phrase3": ["もう描けない描けない描けない描けない", "このピンク頭の中", "描いちゃいけないものを描く"],
    "verse1-phrase4": ["部屋の中で踊ってる", "描いちゃいけないものを描く", "もう描けない描けない描けない描けない"],
    "chorus-phrase1": ["おおマイガッドなにこれ", "ドリームガールピンクに書いて", "インクが手に床にこぼれて"],
    "chorus-phrase2": ["気にしないもっとちょうだい", "なにこれ止めてよ", "日記は開いて今ここに"],
    "chorus-phrase3": ["白黒からカラーへ", "暗闇にピンクの光", "タミーはページにタミーは頭に"],
    "chorus-phrase4": ["白黒マンガピンクと赤", "こんなに早く落ちるなんて", "でも楽しくなっちゃった楽しく楽しく楽しく"],
    "verse2-phrase1": ["教室で落書きしてた", "君は宿題私はピンク", "先生の話星の話", "ジャナエのバックルピカピカ光る"],
    "verse2-phrase2": ["絶対に行かないよ", "ページの中に住んでるよ", "言葉が見つからないページをめくれば"],
    "verse2-phrase3": ["日記の歌が聞こえてくる", "それでいいって思うでしょ", "一緒にハミングして"],
    "verse2-phrase4": ["ドリームガールみんな知ってる", "なりたいのは彼女だけ", "ドリームガールみんな知ってる", "なりたいのは彼女だけ"],
    "bridge-phrase1": ["日記のドアをノックしてる", "彼女は頭の中で眠ってる", "入れないよ入れないよ"],
    "drop-call1": ["足りないよ足りないよ", "最後のチャンス逃した逃した"],
    "bridge-phrase2": ["青い守護霊赤い守護霊", "ネプチューン・ブルー夢は深い", "ドリームガール"],
    "finalchorus-phrase1": ["おおマイガッドなにこれ", "ドリームガールピンクに書いて", "インクが手に床にこぼれて"],
    "finalchorus-phrase2": ["気にしないもっとちょうだい", "なにこれ止めてよ", "日記は開いて今ここに"],
    "finalchorus-phrase3": ["白黒からカラーへ", "暗闇にピンクの光", "タミーはページにタミーは頭に"],
    "finalchorus-phrase4": ["白黒マンガピンクと赤", "みんな日記の中みんな愛してる", "ドリームガール日記の少女"],
    "outro-tag": ["ドリームガール", "ピンクに書いて"],
    "outro-phrase": ["ドリームガール"],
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
            clean = word.strip(",.!?…")
            parts = word.split("-")
            for i, p in enumerate(parts):
                p_clean = p.strip(",.!?…")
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


def pitch_at(notes, beat):
    """Topline pitch active at a beat (step function); None if no note covers it."""
    prev = None
    for s, d, p in notes:
        if s <= beat < s + d:
            return p
        if s <= beat:
            prev = p
        else:
            break
    return prev


def note(when_beat, dur_beats, pitch, syllable, word, hyphen=False, melisma=False):
    return {"when": when_beat / 4, "dur": dur_beats / 4, "pitch": pitch,
            "syllable": syllable, "tied": False, "melisma": melisma,
            "hyphen": hyphen, "extender": False, "word": word}


def build_en(notes):
    out = []
    for name, b0, b1, mode in PHRASES:
        span_beats = (b1 - b0) * 4
        start_beat = b0 * 4
        syls = en_syllables(EN[name])
        if mode == "tag":
            tnotes = [n for n in notes if b0 * 4 <= n[0] < b1 * 4]
            if name == "outro-phrase":
                tnotes = tnotes[:2]
            for i, (s, d, p) in enumerate(tnotes):
                if i < len(syls):
                    syll, word, hyph = syls[i]
                    out.append(note(s, d, p, syll, word, hyph))
                else:
                    out.append(note(s, d, p, None, None, melisma=True))
        else:
            n_slots = int(span_beats / 0.5)
            if name == "bridge-phrase2":
                pitches = BRIDGE2_PITCHES
            else:
                pitches = [pitch_at(notes, start_beat + i * 0.5) for i in range(n_slots)]
            if len(syls) > n_slots:
                raise SystemExit(f"{name}: {len(syls)} EN syllables > {n_slots} slots")
            for i, (syll, word, hyph) in enumerate(syls):
                beat = start_beat + i * 0.5
                p = pitches[i] if pitches[i] is not None else 65
                out.append(note(beat, 0.5, p, syll, word, hyph))
            if syls and len(syls) < n_slots:
                last_pitch = pitches[len(syls) - 1] if pitches[len(syls) - 1] is not None else 65
                beat = start_beat + len(syls) * 0.5
                out.append(note(beat, (n_slots - len(syls)) * 0.5, last_pitch, None, None, melisma=True))
    out.sort(key=lambda n: n["when"])
    return out


def build_jp(notes, en_notes):
    """JP uses the EN note grid (same when/dur/pitch); morae chunked per line."""
    # group EN notes by phrase (by when range) to get each phrase's note count
    out = []
    for name, b0, b1, mode in PHRASES:
        start_beat = b0 * 4
        span_beats = (b1 - b0) * 4
        # EN notes in this phrase
        en_here = [n for n in en_notes if b0 <= n["when"] < b1]
        n_en = sum(1 for n in en_here if n["syllable"])
        chunks = jp_chunks_for_phrase(name, n_en)
        if mode == "tag":
            tnotes = [n for n in notes if b0 * 4 <= n[0] < b1 * 4]
            if name == "outro-phrase":
                tnotes = tnotes[:2]
            for i, (s, d, p) in enumerate(tnotes):
                if i < len(chunks):
                    chunk, word = chunks[i]
                    out.append(note(s, d, p, chunk, word))
                else:
                    out.append(note(s, d, p, None, None, melisma=True))
        else:
            n_slots = int(span_beats / 0.5)
            if name == "bridge-phrase2":
                pitches = BRIDGE2_PITCHES
            else:
                pitches = [pitch_at(notes, start_beat + i * 0.5) for i in range(n_slots)]
            for i, (chunk, word) in enumerate(chunks):
                beat = start_beat + i * 0.5
                p = pitches[i] if pitches[i] is not None else 65
                out.append(note(beat, 0.5, p, chunk, word))
            if chunks and len(chunks) < n_slots:
                last_pitch = pitches[len(chunks) - 1] if pitches[len(chunks) - 1] is not None else 65
                beat = start_beat + len(chunks) * 0.5
                out.append(note(beat, (n_slots - len(chunks)) * 0.5, last_pitch, None, None, melisma=True))
    out.sort(key=lambda n: n["when"])
    return out


def mark_syllabic(notes):
    """Set `syllabic` on EN sung notes from the hyphen flags (phonemes.py
    groups notes into words by these marks: begin/middle continue a word,
    end/single close it; the whole word is looked up once and syllabify()
    splits its phonemes across the notes).

    Derivation: a note's `hyphen` flag is True when another syllable of the
    SAME word follows (from en_syllables: i < len(parts)-1). So a run of
    notes ending at a hyphen=False note is one word: length 1 -> "single",
    else first "begin", interior "middle", last "end". This is exact — it
    does NOT group by the `word` string, which would wrongly merge repeated
    one-syllable words ("go, go, go, go"). Melisma notes (syllable None) get
    no mark: phonemize() attaches them to the preceding syllable's group.
    JP is NOT marked (romaji chunks are each their own word by design)."""
    run = []  # indices of sung notes in the current word run
    for i, n in enumerate(notes):
        if n.get("syllable") is None:
            continue  # melisma: no mark, attaches to previous group
        run.append(i)
        if not n.get("hyphen", False):
            if len(run) == 1:
                notes[run[0]]["syllabic"] = "single"
            else:
                notes[run[0]]["syllabic"] = "begin"
                for j in run[1:-1]:
                    notes[j]["syllabic"] = "middle"
                notes[run[-1]]["syllabic"] = "end"
            run = []
    if run:  # unterminated run (should not happen): close it
        if len(run) == 1:
            notes[run[0]]["syllabic"] = "single"
        else:
            notes[run[0]]["syllabic"] = "begin"
            for j in run[1:-1]:
                notes[j]["syllabic"] = "middle"
            notes[run[-1]]["syllabic"] = "end"
    return notes


def main():
    notes = topline_notes()
    print(f"topline: {len(notes)} notes, range {min(n[2] for n in notes)}-{max(n[2] for n in notes)}")
    en = mark_syllabic(build_en(notes))
    jp = build_jp(notes, en)
    doc = {
        "score": "dream-girl-gecs",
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
    from collections import Counter
    print("EN syllabic:", dict(Counter(n.get("syllabic", "-") for n in en if n["syllable"])))
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()

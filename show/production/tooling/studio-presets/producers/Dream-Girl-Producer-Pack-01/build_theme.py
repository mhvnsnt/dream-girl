#!/usr/bin/env python3
"""
DREAM GIRL THEME SONG — "dream girl (diary in pink)" v1
150 BPM, F minor, TV-size 99.6s (62 bars), built for dream-girl-intro-v1.mp4.
Style: deko + YAMEII hyperpop/trap x ITSOKTOCRY alt-rap swagger x neptune
babii dreamy blue — mixed into the Dream Girl diary/pink Sailor Moon vibe.
Canon-centered lyrics (English + Japanese), draft — owner writes his own
English version after hearing this; Japanese rhyme work follows.

Render: pure-Python DSP (numpy/scipy) — real synthesis, no samples.
Vocal: formant lead = VOCAL GUIDE (melody + phrasing audible). AVANNA's
voicebank is commercial and not obtainable free; the guide is replaced by
a real vocal synth (Avanna / SynthV / DiffSinger) once the owner locks
his lyrics. The guide is NEVER presented as Avanna singing.
"""
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
import struct, os, math

SR = 44100
BPM = 150.0
BEAT = 60.0 / BPM            # 0.4s
BAR = BEAT * 4               # 1.6s
TOTAL_BARS = 62
TOTAL_SEC = TOTAL_BARS * BAR + 0.4   # 99.6s
N = int(TOTAL_SEC * SR)

WORK = os.path.dirname(os.path.abspath(__file__))

# ---------------- helpers ----------------
def mtof(m):
    return 440.0 * 2.0 ** ((m - 69) / 12.0)

def sec_to_idx(t):
    return int(round(t * SR))

def empty():
    return np.zeros(N, dtype=np.float64)

def lp(x, cutoff, order=2):
    if cutoff >= SR / 2 - 1:
        return x
    sos = butter(order, cutoff, btype='low', fs=SR, output='sos')
    return sosfilt(sos, x)

def hp(x, cutoff, order=2):
    if cutoff <= 1:
        return x
    sos = butter(order, cutoff, btype='high', fs=SR, output='sos')
    return sosfilt(sos, x)

def bp(x, center, q=1.0, order=2):
    sos = butter(order, [center / (2 ** (1.0 / (2 * q))), center * (2 ** (1.0 / (2 * q)))],
                 btype='band', fs=SR, output='sos')
    return sosfilt(sos, x)

def env_adsr(n, sr, a, d, s, r, peak=1.0):
    """ADSR envelope, n samples. a/d/r in seconds, s = sustain level 0..1."""
    t = np.arange(n) / sr
    e = np.zeros(n)
    a_n, d_n, r_n = int(a * sr), int(d * sr), int(r * sr)
    if a_n > 0:
        e[:a_n] = np.linspace(0, 1, a_n)
    d_end = min(n, a_n + d_n)
    if d_end > a_n:
        e[a_n:d_end] = np.linspace(1, s, d_end - a_n)
    sus_end = max(a_n + d_n, n - r_n)
    if sus_end > a_n + d_n:
        e[a_n + d_n:sus_end] = s
    if r_n > 0 and n > sus_end:
        e[sus_end:] = np.linspace(s, 0, n - sus_end)
    return e * peak

def exp_decay(n, sr, tau):
    t = np.arange(n) / sr
    return np.exp(-t / tau)

def softclip(x, k=1.5):
    return np.tanh(x * k) / np.tanh(k)

def make_reverb_ir(sr, dur=1.6, decay=3.0):
    n = int(dur * sr)
    rng = np.random.default_rng(7)
    ir = rng.standard_normal(n) * np.exp(-np.arange(n) / sr * decay)
    ir = ir / np.max(np.abs(ir))
    return ir

REVERB_IR = make_reverb_ir(SR)

def add_reverb(x, wet=0.18):
    if wet <= 0:
        return x
    conv = fftconvolve(x, REVERB_IR, mode='full')[:len(x)]
    conv = conv / (np.max(np.abs(conv)) + 1e-9) * (np.max(np.abs(x)) + 1e-9)
    return x + wet * conv

def place(track, sig, t0):
    i0 = sec_to_idx(t0)
    i1 = i0 + len(sig)
    if i0 >= N:
        return
    if i1 > N:
        sig = sig[:N - i0]
        i1 = N
    track[i0:i1] += sig

# ---------------- drum / bass voices ----------------
def kick(dur=0.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 45.0 + 115.0 * np.exp(-t / 0.03)
    ph = 2 * np.pi * np.cumsum(f) / SR
    sig = np.sin(ph) * np.exp(-t / 0.11)
    # click
    click = np.random.default_rng(1).standard_normal(int(0.01 * SR))
    click = hp(click, 3000) * np.exp(-np.arange(len(click)) / SR / 0.002)
    sig[:len(click)] += click * 0.5
    return sig

def snare(dur=0.25):
    n = int(dur * SR)
    rng = np.random.default_rng(2)
    noise = rng.standard_normal(n)
    noise = bp(noise, 1800, q=0.8)
    body = np.sin(2 * np.pi * 190 * np.arange(n) / SR)
    return (noise * np.exp(-np.arange(n) / SR / 0.07) * 0.9
            + body * np.exp(-np.arange(n) / SR / 0.09) * 0.5)

def clap(dur=0.3):
    n = int(dur * SR)
    rng = np.random.default_rng(3)
    noise = rng.standard_normal(n)
    noise = bp(noise, 1200, q=0.7)
    e = np.zeros(n)
    for off in (0.0, 0.012, 0.024):
        i0 = int(off * SR)
        e[i0:] += np.exp(-(np.arange(n - i0)) / SR / 0.05)
    return noise * np.clip(e, 0, 1) * 0.8

def hat(dur=0.06, open_=False):
    n = int(dur * SR)
    rng = np.random.default_rng(4)
    noise = rng.standard_normal(n)
    noise = hp(noise, 7500)
    tau = 0.09 if open_ else 0.018
    return noise * np.exp(-np.arange(n) / SR / tau) * 0.5

def bass808(freq, dur=0.4):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = freq * (1.0 + 0.6 * np.exp(-t / 0.04))
    ph = 2 * np.pi * np.cumsum(f) / SR
    sig = np.sin(ph)
    sig = softclip(sig * 1.4, 1.2)
    return sig * np.exp(-t / max(dur * 0.55, 0.08)) * 0.9

# ---------------- melodic voices ----------------
def saw(freq, n, detune_cents=0.0):
    f = freq * 2.0 ** (detune_cents / 1200.0)
    ph = 2 * np.pi * f * np.arange(n) / SR
    return 2.0 * (ph / (2 * np.pi) - np.floor(ph / (2 * np.pi) + 0.5))

def pad_chord(freqs, dur, cutoff=1400.0, attack=0.5):
    n = int(dur * SR)
    sig = np.zeros(n)
    for f in freqs:
        for det in (-7, 0, 7):
            sig += saw(f, n, det) * 0.33
    sig = lp(sig, cutoff)
    e = env_adsr(n, SR, attack, 0.2, 0.75, 0.6)
    return sig * e * 0.30

def pluck(freq, dur=0.3, cutoff=3800.0):
    n = int(dur * SR)
    sig = saw(freq, n) * 0.6 + np.sin(2 * np.pi * freq * np.arange(n) / SR) * 0.4
    # simple cutoff sweep via two-stage lowpass blend
    sig = lp(sig, cutoff)
    e = np.exp(-np.arange(n) / SR / 0.09)
    return sig * e * 0.5

def piano_note(freq, dur=1.2):
    n = int(dur * SR)
    t = np.arange(n) / SR
    sig = np.zeros(n)
    for h, amp, tau in ((1, 1.0, 0.9), (2, 0.55, 0.45), (3, 0.28, 0.22),
                        (4, 0.14, 0.12), (5, 0.07, 0.07)):
        sig += amp * np.sin(2 * np.pi * freq * h * t) * np.exp(-t / tau)
    # hammer thump
    sig[:int(0.005 * SR)] += np.random.default_rng(5).standard_normal(int(0.005 * SR)) * 0.15
    return sig * 0.45

# formant table for the vocal guide (Hz): a e i o u
FORMANTS = {
    'a': (730, 1090), 'e': (530, 1840), 'i': (270, 2290),
    'o': (570, 840), 'u': (300, 870), 'n': (500, 1500),
}

def vocal_note(freq, dur, vowel='a', glide_from=None, vibrato=5.5, vib_amt=0.35):
    """Formant vocal-guide note. glide_from: start freq for portamento."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    if glide_from is not None and glide_from != freq:
        g = np.minimum(1.0, t / max(dur * 0.35, 0.03))
        f = glide_from + (freq - glide_from) * (g * g * (3 - 2 * g))
    else:
        f = np.full(n, freq)
    # vibrato in semitones
    vib = vib_amt * np.sin(2 * np.pi * vibrato * t) * np.minimum(1.0, t / 0.15)
    f = f * 2.0 ** (vib / 12.0)
    ph = 2 * np.pi * np.cumsum(f) / SR
    src = 2.0 * (ph / (2 * np.pi) - np.floor(ph / (2 * np.pi) + 0.5))
    src = src * 0.7 + np.sin(ph) * 0.3
    f1, f2 = FORMANTS.get(vowel, FORMANTS['a'])
    sig = bp(src, f1, q=1.2) * 0.8 + bp(src, f2, q=1.5) * 0.6
    # breath
    rng = np.random.default_rng(6)
    breath = bp(rng.standard_normal(n), 3000, q=0.5) * 0.03
    sig = sig + breath
    e = env_adsr(n, SR, 0.06, 0.08, 0.85, max(0.08, dur * 0.25))
    return sig * e * 0.55

def riser(dur=1.6):
    n = int(dur * SR)
    rng = np.random.default_rng(8)
    noise = rng.standard_normal(n)
    # rising lowpass: approximate with a moving cutoff via chunked filtering
    out = np.zeros(n)
    chunks = 16
    cs = n // chunks
    for i in range(chunks):
        c0 = 400 + (9000 - 400) * (i / chunks) ** 2
        seg = noise[i * cs:(i + 1) * cs]
        out[i * cs:(i + 1) * cs] = lp(seg, c0)
    e = np.linspace(0.05, 1.0, n) ** 2
    return out * e * 0.5

def impact(dur=0.8):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 30.0 + 50.0 * np.exp(-t / 0.05)
    ph = 2 * np.pi * np.cumsum(f) / SR
    boom = np.sin(ph) * np.exp(-t / 0.25)
    rng = np.random.default_rng(9)
    crash = hp(rng.standard_normal(n), 4000) * np.exp(-t / 0.3)
    return boom * 0.9 + crash * 0.35

def sparkle(freq, dur=0.4):
    n = int(dur * SR)
    t = np.arange(n) / SR
    sig = np.sin(2 * np.pi * freq * t) + 0.5 * np.sin(2 * np.pi * freq * 2 * t)
    return sig * np.exp(-t / 0.08) * 0.22

# ================= SONG DATA =================
# Chords: name -> (root midi, pad voicing midis)
CHORDS = {
    'Fm':  (41, [53, 56, 60]),
    'Db':  (49, [49, 53, 56]),
    'Ab':  (44, [56, 60, 63]),
    'Eb':  (51, [51, 55, 58]),
    'Bbm': (46, [58, 61, 65]),
    'C':   (48, [48, 52, 55]),
}
# (name, start_bar, n_bars, chord_seq, drums, intensity 0..1)
SECTIONS = [
    ('hook',        0,  4, ['Fm', 'Db', 'Ab', 'Eb'],                 'sparse', 0.45),
    ('verseA',      4,  8, ['Fm', 'Db', 'Ab', 'Eb'] * 2,             'verse',  0.60),
    ('verseB',     12,  4, ['Fm', 'Db', 'Bbm', 'Eb'],                'verse',  0.68),
    ('prechorus',  16,  4, ['Fm', 'Db', 'Bbm', 'C'],                 'pre',    0.75),
    ('chorus',     20,  8, ['Fm', 'Db', 'Ab', 'Eb'] * 2,             'chorus', 1.00),
    ('break',      28,  4, ['Fm', 'Db', 'Ab', 'Eb'],                 'break',  0.55),
    ('bridge',     32,  8, ['Db', 'Ab', 'Bbm', 'Eb', 'Db', 'Ab', 'Bbm', 'C'], 'verse', 0.65),
    ('finalchorus', 40, 14, ['Fm', 'Db', 'Ab', 'Eb'] * 3 + ['Fm', 'Db'], 'chorus', 1.00),
    ('outro',      54,  8, ['Fm', 'Db', 'Ab', 'Eb', 'Fm', 'Db', 'Fm', 'Fm'], 'outro', 0.40),
]

# Drum patterns: 16th steps 0..15
DRUMS = {
    'sparse':  {'kick': [0], 'snare': [8], 'hat': [0, 4, 8, 12], 'hat16': False, 'clap': False, 'bass': [0]},
    'verse':   {'kick': [0, 7, 10], 'snare': [4, 12], 'hat': [0, 2, 4, 6, 8, 10, 12, 14], 'hat16': False, 'clap': False, 'bass': [0, 7, 10]},
    'pre':     {'kick': [0, 8], 'snare': [4, 12], 'hat': list(range(0, 16, 2)), 'hat16': True, 'clap': False, 'bass': [0, 8]},
    'chorus':  {'kick': [0, 4, 8, 12, 14], 'snare': [4, 12], 'hat': list(range(16)), 'hat16': True, 'clap': True, 'bass': [0, 4, 8, 12]},
    'break':   {'kick': [0, 10], 'snare': [12], 'hat': [0, 8], 'hat16': False, 'clap': False, 'bass': [0]},
    'outro':   {'kick': [0], 'snare': [], 'hat': [0, 8], 'hat16': False, 'clap': False, 'bass': [0]},
}

# Vocal notes: (bar, beat, dur_beats, midi, vowel, EN syllable, JP syllable)
# EN = draft lyrics (placeholder — owner writes his own after hearing it).
# JP = Japanese version, same melody, morae mapped to the same notes
# (two morae on one note = melisma, written joined).
VOCAL = [
    # P1 HOOK bars 0-4 — "Dream girl, write it in pink / black and white, then color"
    (0, 0, 1, 77, 'i', 'Dream', 'ドリ'), (0, 1, 1, 75, 'a', 'girl', 'ーム'),
    (0, 2, 1, 72, 'a', 'write', 'ガー'), (0, 3, 1, 68, 'i', 'it', 'ル'),
    (1, 0, 1, 72, 'i', 'in', 'ピン'), (1, 1, 2, 77, 'i', 'pink', 'クに書いて'),
    (2, 0, 1, 75, 'a', 'black', '白黒'), (2, 1, 1, 72, 'a', 'and', 'のペ'),
    (2, 2, 1, 68, 'a', 'white', 'ージ'), (2, 3, 1, 65, 'e', 'then', '色が'),
    (3, 0, 1, 68, 'o', 'col-', 'にじ'), (3, 1, 2, 72, 'o', '-or', 'む'),
    (3, 3, 1, 77, 'a', '—', '—'),
    # P2 VERSE A bars 4-12 — "I know her from the pages, never met her in the light /
    #   pink ink in the diary, black and white turning bright"
    (4, 0, 1, 72, 'o', 'I', 'ペー'), (4, 1, 1, 70, 'o', 'know', 'ジで'),
    (4, 2, 1, 68, 'a', 'her', '知っ'), (4, 3, 1, 65, 'a', 'from', 'てる'),
    (5, 0, 1, 68, 'e', 'the', '光で'), (5, 1, 1, 70, 'e', 'pag-', '会え'),
    (5, 2, 1, 72, 'e', '-es', 'ない'),
    (6, 0, 1, 75, 'e', 'nev-', '日記'), (6, 1, 1, 72, 'e', '-er', 'のピ'),
    (6, 2, 1, 70, 'e', 'met', 'ンク'), (6, 3, 1, 68, 'a', 'her', '白黒'),
    (7, 0, 1, 70, 'i', 'in', 'が色'), (7, 1, 1, 72, 'a', 'the', 'づく'),
    (7, 2, 2, 75, 'a', 'light', '—'),
    (8, 0, 1, 72, 'i', 'pink', 'ピン'), (8, 1, 1, 70, 'i', 'ink', 'クイ'),
    (8, 2, 1, 68, 'i', 'in', 'ンク'), (8, 3, 1, 65, 'e', 'the', '日記'),
    (9, 0, 1, 68, 'a', 'di-', 'のピ'), (9, 1, 1, 70, 'a', '-a-', 'ンク'),
    (9, 2, 1, 72, 'a', '-ry', '白黒'),
    (10, 0, 1, 75, 'a', 'black', 'が色'), (10, 1, 1, 72, 'a', 'and', 'づく'),
    (10, 2, 1, 70, 'a', 'white', '—'),
    (11, 0, 1, 72, 'u', 'turn-', '—'), (11, 1, 1, 75, 'i', '-ing', '—'),
    (11, 2, 2, 77, 'a', 'bright', '—'),
    # P3 VERSE B bars 12-16 — "Janae got the buckles, glossy stars and candy shine"
    (12, 0, 1, 72, 'a', 'Ja-', 'ジャ'), (12, 1, 1, 70, 'e', '-nae', 'ナエ'),
    (12, 2, 1, 68, 'a', 'got', 'のバ'), (12, 3, 1, 65, 'e', 'the', 'ック'),
    (13, 0, 1, 68, 'u', 'buck-', 'ル星'), (13, 1, 1, 70, 'u', '-les', 'もキ'),
    (13, 2, 1, 72, 'o', 'gloss-', 'ャン'), (13, 3, 1, 75, 'a', '-y', 'ディ'),
    (14, 0, 1, 72, 'a', 'stars', 'も'), (14, 1, 1, 70, 'a', 'and', '—'),
    (14, 2, 1, 68, 'a', 'can-', '—'), (14, 3, 1, 70, 'a', '-dy', '—'),
    (15, 0, 1, 72, 'a', 'shine', '輝く'), (15, 1, 1, 75, 'a', '—', '—'),
    (15, 2, 2, 77, 'a', '—', '—'),
    # P4 PRE-CHORUS bars 16-20 — "When the dark comes down, the pink comes back /
    #   black ink on the page"
    (16, 0, 1, 72, 'e', 'When', '闇が'), (16, 1, 1, 70, 'a', 'the', '来た'),
    (16, 2, 1, 68, 'a', 'dark', 'らピ'), (16, 3, 1, 65, 'u', 'comes', 'ンク'),
    (17, 0, 1, 68, 'a', 'down', 'が戻'), (17, 1, 1, 70, 'e', 'the', 'る'),
    (17, 2, 1, 72, 'i', 'pink', '黒い'), (17, 3, 1, 75, 'u', 'comes', 'イン'),
    (18, 0, 1, 77, 'a', 'back', 'クペ'), (18, 1, 1, 75, 'a', '—', 'ージ'),
    (18, 2, 1, 72, 'a', 'black', 'に色'), (18, 3, 1, 70, 'i', 'ink', 'が'),
    (19, 0, 1, 68, 'a', 'on', '—'), (19, 1, 1, 70, 'e', 'the', '—'),
    (19, 2, 1, 72, 'a', 'page', '—'), (19, 3, 2, 75, 'a', '—', '—'),
    # P5 CHORUS bars 20-28 — "Dream girl, dream girl, diary in the light /
    #   black and white to color, pink turning bright / dream girl, dream girl,
    #   welcome to the club"
    (20, 0, 1, 77, 'i', 'Dream', 'ドリ'), (20, 1, 1, 75, 'a', 'girl', 'ーム'),
    (20, 2, 1, 72, 'i', 'dream', 'ガー'), (20, 3, 1, 70, 'a', 'girl', 'ル'),
    (21, 0, 1, 72, 'a', 'di-', '日記'), (21, 1, 1, 70, 'a', '-a-', 'の光'),
    (21, 2, 1, 72, 'a', '-ry', '白黒'), (21, 3, 1, 75, 'i', 'in', 'から'),
    (22, 0, 1, 77, 'e', 'the', 'カラ'), (22, 1, 1, 75, 'a', 'light', 'ーピ'),
    (23, 0, 1, 75, 'a', 'black', 'ンク'), (23, 1, 1, 72, 'a', 'and', 'に輝'),
    (23, 2, 1, 70, 'a', 'white', 'く'), (23, 3, 1, 68, 'u', 'to', '—'),
    (24, 0, 1, 70, 'o', 'col-', 'ドリ'), (24, 1, 1, 72, 'o', '-or', 'ーム'),
    (24, 2, 1, 75, 'i', 'pink', 'ガー'), (24, 3, 1, 77, 'u', 'turn-', 'ル'),
    (25, 0, 1, 75, 'i', '-ing', 'よう'), (25, 1, 2, 77, 'a', 'bright', 'こそ'),
    (26, 0, 1, 77, 'i', 'Dream', 'クラ'), (26, 1, 1, 75, 'a', 'girl', 'ブへ'),
    (26, 2, 1, 72, 'i', 'dream', '—'), (26, 3, 1, 70, 'a', 'girl', '—'),
    (27, 0, 1, 72, 'e', 'wel-', '—'), (27, 1, 1, 70, 'u', '-come', '—'),
    (27, 2, 1, 72, 'u', 'to', '—'), (27, 3, 1, 75, 'e', 'the', '—'),
    (28, 0, 1, 77, 'u', 'club', '—'), (28, 1, 2, 75, 'a', '—', '—'),
    # P6 BREAK bars 28-32 — ad-libs
    (30, 0, 1, 77, 'u', 'ooh', '—'), (30, 2, 1, 75, 'u', 'ooh', '—'),
    (31, 0, 2, 72, 'a', 'ah', '—'),
    # P7 BRIDGE bars 32-40 — "Neptune blue, dream so deep / sailor moon and the
    #   diary keep / Quezada got the guardians, blue and red, side by side"
    (32, 0, 1, 72, 'u', 'Nep-', 'ネプ'), (32, 1, 1, 70, 'u', '-tune', 'チュ'),
    (32, 2, 1, 68, 'u', 'blue', 'ーン'), (32, 3, 1, 65, 'i', 'dream', 'ブル'),
    (33, 0, 1, 68, 'o', 'so', 'ー夢'), (33, 1, 1, 70, 'i', 'deep', 'は深'),
    (34, 0, 1, 72, 'e', 'sail-', 'いセ'), (34, 1, 1, 70, 'o', '-or', 'ーラ'),
    (34, 2, 1, 68, 'u', 'moon', 'ーム'), (34, 3, 1, 65, 'a', 'and', 'ーン'),
    (35, 0, 1, 68, 'e', 'the', '日記'), (35, 1, 1, 70, 'a', 'di-', 'を守'),
    (35, 2, 1, 72, 'a', '-a-', 'る'), (35, 3, 1, 75, 'a', '-ry', '—'),
    (36, 0, 2, 77, 'i', 'keep', '—'),
    (36, 2, 1, 75, 'a', 'Que-', 'ケザ'), (36, 3, 1, 72, 'a', '-za-', 'ダの'),
    (37, 0, 1, 70, 'a', '-da', '守護'), (37, 1, 1, 68, 'a', 'got', '霊'),
    (37, 2, 1, 70, 'e', 'the', '青と'), (37, 3, 1, 72, 'a', 'guard-', '赤'),
    (38, 0, 1, 75, 'i', '-i-', '—'), (38, 1, 1, 72, 'a', '-ans', '—'),
    (39, 0, 1, 70, 'u', 'blue', '—'), (39, 1, 1, 72, 'a', 'and', '—'),
    (39, 2, 1, 75, 'e', 'red', '—'), (39, 3, 1, 77, 'a', 'side', '—'),
    # P8 FINAL CHORUS bars 40-54 — chorus + "everybody's in the diary,
    #   everybody's showing love" + tag "dream girl, the girl in the diary"
    (40, 0, 1, 77, 'i', 'Dream', 'ドリ'), (40, 1, 1, 75, 'a', 'girl', 'ーム'),
    (40, 2, 1, 72, 'i', 'dream', 'ガー'), (40, 3, 1, 70, 'a', 'girl', 'ル'),
    (41, 0, 1, 72, 'a', 'di-', '日記'), (41, 1, 1, 70, 'a', '-a-', 'の光'),
    (41, 2, 1, 72, 'a', '-ry', '白黒'), (41, 3, 1, 75, 'i', 'in', 'から'),
    (42, 0, 1, 77, 'e', 'the', 'カラ'), (42, 1, 1, 75, 'a', 'light', 'ーピ'),
    (43, 0, 1, 75, 'a', 'black', 'ンク'), (43, 1, 1, 72, 'a', 'and', 'に輝'),
    (43, 2, 1, 70, 'a', 'white', 'く'), (43, 3, 1, 68, 'u', 'to', '—'),
    (44, 0, 1, 70, 'o', 'col-', 'ドリ'), (44, 1, 1, 72, 'o', '-or', 'ーム'),
    (44, 2, 1, 75, 'i', 'pink', 'ガー'), (44, 3, 1, 77, 'u', 'turn-', 'ル'),
    (45, 0, 1, 75, 'i', '-ing', 'よう'), (45, 1, 2, 77, 'a', 'bright', 'こそ'),
    (46, 0, 1, 77, 'i', 'Dream', 'クラ'), (46, 1, 1, 75, 'a', 'girl', 'ブへ'),
    (46, 2, 1, 72, 'i', 'dream', '—'), (46, 3, 1, 70, 'a', 'girl', '—'),
    (47, 0, 1, 72, 'e', 'wel-', '—'), (47, 1, 1, 70, 'u', '-come', '—'),
    (47, 2, 1, 72, 'u', 'to', '—'), (47, 3, 1, 75, 'e', 'the', '—'),
    (48, 0, 1, 77, 'u', 'club', '—'), (48, 1, 1, 75, 'a', '—', '—'),
    (49, 0, 1, 75, 'e', 'ev-', 'みん'), (49, 1, 1, 72, 'e', '-ery-', 'な日'),
    (49, 2, 1, 70, 'o', '-bod-', '記の'), (49, 3, 1, 68, 'a', "-y's", '中'),
    (50, 0, 1, 70, 'i', 'in', 'みん'), (50, 1, 1, 72, 'e', 'the', 'な愛'),
    (50, 2, 1, 75, 'a', 'di-', 'して'), (50, 3, 1, 77, 'a', '-a-', 'る'),
    (51, 0, 1, 75, 'a', '-ry', '—'), (51, 1, 1, 72, 'o', 'show-', '—'),
    (51, 2, 1, 70, 'i', '-ing', '—'), (51, 3, 1, 68, 'u', 'love', '—'),
    (52, 0, 1, 77, 'i', 'Dream', 'ドリ'), (52, 1, 1, 75, 'a', 'girl', 'ーム'),
    (52, 2, 1, 72, 'e', 'the', 'ガー'), (52, 3, 1, 70, 'a', 'girl', 'ル'),
    (53, 0, 1, 72, 'i', 'in', '日記'), (53, 1, 1, 75, 'e', 'the', 'の少'),
    (53, 2, 2, 77, 'a', 'diary', '女'),
    # P9 OUTRO bars 54-62 — hook reprise, soft
    (54, 0, 1, 77, 'i', 'Dream', 'ドリ'), (54, 1, 1, 75, 'a', 'girl', 'ーム'),
    (54, 2, 2, 72, 'i', '—', 'ガー'),
    (56, 0, 1, 75, 'a', 'write', 'ルピ'), (56, 1, 1, 72, 'i', 'it', 'ンク'),
    (56, 2, 2, 68, 'i', 'in', 'に書'),
    (58, 0, 1, 72, 'i', 'pink', 'いて'), (58, 1, 2, 77, 'i', '—', '—'),
    (60, 0, 3, 75, 'a', '—', '—'),
]

# ================= RENDER =================
def bar_t(bar):
    return bar * BAR

def beat_t(bar, beat):
    return bar * BAR + beat * BEAT

def shift_ms(x, ms):
    """Delay a mono signal by ms (zero-pad, no wrap)."""
    d = int(ms * SR / 1000.0)
    if d <= 0:
        return x
    out = np.zeros_like(x)
    out[d:] = x[:-d]
    return out

def render():
    drums = empty(); bass = empty(); pads = empty(); piano = empty()
    arp = empty(); vocal = empty(); fx = empty()
    # --- sections ---
    for (name, sbar, nbars, chords, dpat, inten) in SECTIONS:
        pat = DRUMS[dpat]
        for b in range(nbars):
            bar = sbar + b
            ch = chords[b % len(chords)]
            root, voicing = CHORDS[ch]
            t0 = bar_t(bar)
            # pads: whole bar
            place(pads, pad_chord([mtof(m) for m in voicing], BAR + 0.5,
                                  cutoff=1100 + 900 * inten), t0)
            # piano: broken chord 8ths (verse/pre/bridge/hook/outro)
            if dpat in ('verse', 'pre', 'sparse', 'outro'):
                for i, m in enumerate(voicing * 2 + [voicing[0] + 12]):
                    tt = t0 + i * BEAT / 2
                    place(piano, piano_note(mtof(m), BEAT * 0.55), tt)
                place(piano, piano_note(mtof(root - 12), BAR * 0.9), t0)
            # arp: 8th-note chord arpeggio in chorus / hook
            if dpat in ('chorus', 'sparse'):
                arp_notes = voicing + [v + 12 for v in voicing]
                for i in range(8):
                    m = arp_notes[i % len(arp_notes)]
                    place(arp, pluck(mtof(m), BEAT * 0.45), t0 + i * BEAT / 2)
            # drums + 808 per 16th pattern
            for step in range(16):
                st = t0 + step * BEAT / 4
                if step in pat['kick']:
                    place(drums, kick(), st)
                if step in pat['snare']:
                    place(drums, snare(), st)
                if pat['clap'] and step in (4, 12):
                    place(drums, clap(), st)
                if step in pat['hat']:
                    place(drums, hat(open_=(step % 8 == 6)), st)
                if step in pat['bass']:
                    place(bass, bass808(mtof(root), BEAT * 1.1), st)
            # riser into chorus (last bar of pre/bridge), impact at chorus starts
            if name in ('prechorus', 'bridge') and b == nbars - 1:
                place(fx, riser(BAR), t0)
            if name in ('chorus', 'finalchorus') and b == 0:
                place(fx, impact(), t0)
            # sparkles in hook + outro
            if name in ('hook', 'outro'):
                for i, f in enumerate((1568, 2093, 2637)):
                    place(fx, sparkle(f, 0.4), t0 + (i * 0.37))
    # --- vocal guide (EN) + harmony in choruses ---
    prev_freq = None
    for (bar, beat, dur, midi, vowel, en, jp) in VOCAL:
        t0 = beat_t(bar, beat)
        f = mtof(midi)
        sig = vocal_note(f, dur * BEAT + 0.08, vowel=vowel,
                         glide_from=prev_freq)
        place(vocal, sig, t0)
        # harmony a fifth above in chorus / final chorus
        if 20 <= bar < 28 or 40 <= bar < 54:
            place(vocal, vocal_note(mtof(midi + 7), dur * BEAT + 0.08,
                                    vowel=vowel, glide_from=None) * 0.35, t0)
        prev_freq = f
    # --- reverb sends ---
    pads = add_reverb(pads, 0.25)
    vocal = add_reverb(vocal, 0.22)
    piano = add_reverb(piano, 0.18)
    arp = add_reverb(arp, 0.12)
    drums = add_reverb(drums, 0.05)
    fx = add_reverb(fx, 0.10)
    # --- mix (mono groups -> stereo with Haas width) ---
    groups = [(drums, 0.90, 0), (bass, 0.85, 0), (pads, 0.50, 14),
              (piano, 0.55, 7), (arp, 0.40, 11), (vocal, 0.85, 9),
              (fx, 0.60, 5)]
    L = np.zeros(N); R = np.zeros(N)
    for g, gain, haas in groups:
        L += g * gain
        R += g * shift_ms(g, haas)
    mix = np.stack([L, R], axis=1)
    # --- master: soft clip + normalize to -1 dBFS ---
    peak = np.max(np.abs(mix)) + 1e-9
    mix = softclip(mix / peak * 0.98, 1.3)
    mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.891  # -1 dBFS
    return mix, {'drums': drums, 'bass': bass, 'pads': pads, 'piano': piano,
                 'arp': arp, 'vocal_guide': vocal, 'fx': fx}

def write_wav(path, stereo, sr=SR):
    """Write float stereo (-1..1) as 16-bit PCM WAV."""
    import wave
    pcm = np.clip(stereo, -1, 1)
    pcm16 = (pcm * 32767).astype(np.int16)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm16.tobytes())

def write_wav_mono(path, mono, sr=SR):
    import wave
    pcm = np.clip(mono, -1, 1)
    pcm16 = (pcm * 32767).astype(np.int16)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm16.tobytes())

# ================= MIDI (pure-Python SMF writer) =================
def vlq(n):
    out = bytearray([n & 0x7F])
    n >>= 7
    while n:
        out.insert(0, 0x80 | (n & 0x7F))
        n >>= 7
    return bytes(out)

class MidiTrack:
    def __init__(self):
        self.events = []  # (tick, bytes)
    def add(self, tick, data):
        self.events.append((tick, data))
    def note(self, tick, dur, ch, pitch, vel=96):
        self.add(tick, bytes([0x90 | ch, pitch, vel]))
        self.add(tick + dur, bytes([0x80 | ch, pitch, 0]))
    def meta(self, tick, mtype, data):
        if isinstance(data, str):
            data = data.encode('utf-8')
        self.add(tick, bytes([0xFF, mtype, len(data)]) + data)
    def render(self):
        self.events.sort(key=lambda e: e[0])
        out = bytearray()
        last = 0
        for tick, data in self.events:
            out += vlq(tick - last)
            out += data
            last = tick
        out += b'\x00\xff\x2f\x00'
        return b'MTrk' + struct.pack('>I', len(out)) + bytes(out)

def write_midi(path):
    TPQ = 480
    def tick(bar, beat):
        return int((bar * 4 + beat) * TPQ)
    tracks = []
    # conductor
    cond = MidiTrack()
    cond.meta(0, 0x51, bytes([0x06, 0x1A, 0x80]))  # 400000 us/q = 150 BPM
    cond.meta(0, 0x03, 'dream girl (diary in pink) — 150 BPM F minor')
    tracks.append(cond)
    # vocal EN
    v = MidiTrack()
    v.meta(0, 0x03, 'Vocal guide — EN draft lyrics (Avanna range ref: D2-G4; guide sings F4-Ab5)')
    for (bar, beat, dur, midi, vowel, en, jp) in VOCAL:
        t = tick(bar, beat)
        v.note(t, int(dur * TPQ), 0, midi, 100)
        if en != '—':
            v.meta(t, 0x05, en)
    tracks.append(v)
    # vocal JP
    vj = MidiTrack()
    vj.meta(0, 0x03, 'Vocal — JP lyrics (same melody, morae mapped to the same notes)')
    for (bar, beat, dur, midi, vowel, en, jp) in VOCAL:
        t = tick(bar, beat)
        vj.note(t, int(dur * TPQ), 0, midi, 100)
        if jp != '—':
            vj.meta(t, 0x05, jp)
    tracks.append(vj)
    # chords
    c = MidiTrack()
    c.meta(0, 0x03, 'Chords / pads')
    for (name, sbar, nbars, chords, dpat, inten) in SECTIONS:
        for b in range(nbars):
            ch = chords[b % len(chords)]
            root, voicing = CHORDS[ch]
            t = tick(sbar + b, 0)
            for m in voicing:
                c.note(t, int(4 * TPQ), 1, m, 70)
    tracks.append(c)
    # bass
    bs = MidiTrack()
    bs.meta(0, 0x03, '808 bass')
    for (name, sbar, nbars, chords, dpat, inten) in SECTIONS:
        pat = DRUMS[dpat]
        for b in range(nbars):
            ch = chords[b % len(chords)]
            root, _ = CHORDS[ch]
            for step in pat['bass']:
                bs.note(tick(sbar + b, step / 4), int(1.1 * TPQ), 2, root, 100)
    tracks.append(bs)
    # drums (GM channel 10)
    d = MidiTrack()
    d.meta(0, 0x03, 'Drums (GM)')
    for (name, sbar, nbars, chords, dpat, inten) in SECTIONS:
        pat = DRUMS[dpat]
        for b in range(nbars):
            for step in pat['kick']:
                d.note(tick(sbar + b, step / 4), int(0.5 * TPQ), 9, 36, 110)
            for step in pat['snare']:
                d.note(tick(sbar + b, step / 4), int(0.5 * TPQ), 9, 38, 100)
            for step in pat['hat']:
                d.note(tick(sbar + b, step / 4), int(0.25 * TPQ), 9, 42, 70)
    tracks.append(d)
    # piano
    p = MidiTrack()
    p.meta(0, 0x03, 'Piano')
    for (name, sbar, nbars, chords, dpat, inten) in SECTIONS:
        if dpat not in ('verse', 'pre', 'sparse', 'outro'):
            continue
        for b in range(nbars):
            ch = chords[b % len(chords)]
            root, voicing = CHORDS[ch]
            for i, m in enumerate(voicing * 2 + [voicing[0] + 12]):
                p.note(tick(sbar + b, i * 0.5), int(0.55 * TPQ), 3, m, 75)
    tracks.append(p)
    # arp
    a = MidiTrack()
    a.meta(0, 0x03, 'Arp / pluck lead')
    for (name, sbar, nbars, chords, dpat, inten) in SECTIONS:
        if dpat not in ('chorus', 'sparse'):
            continue
        for b in range(nbars):
            ch = chords[b % len(chords)]
            _, voicing = CHORDS[ch]
            notes = voicing + [x + 12 for x in voicing]
            for i in range(8):
                a.note(tick(sbar + b, i * 0.5), int(0.45 * TPQ), 4,
                       notes[i % len(notes)], 65)
    tracks.append(a)
    data = b'MThd' + struct.pack('>IHHH', 6, 1, len(tracks), TPQ)
    for tr in tracks:
        data += tr.render()
    with open(path, 'wb') as f:
        f.write(data)

# ================= MAIN =================
if __name__ == '__main__':
    import hashlib, json
    print('rendering...', flush=True)
    mix, groups = render()
    wav = os.path.join(WORK, 'dream-girl-theme-v1.wav')
    write_wav(wav, mix)
    dur = len(mix) / SR
    print(f'WAV: {wav}  {dur:.2f}s  {os.path.getsize(wav)} bytes', flush=True)
    # stems (mono, mix level, peak-limited)
    stem_dir = os.path.join(WORK, 'stems')
    os.makedirs(stem_dir, exist_ok=True)
    for name, g in groups.items():
        p = np.clip(g, -1, 1)
        pk = np.max(np.abs(p)) + 1e-9
        if pk > 0.99:
            p = p / pk * 0.99
        write_wav_mono(os.path.join(stem_dir, f'stem-{name}.wav'), p)
        print(f'stem {name}: {os.path.getsize(os.path.join(stem_dir, f"stem-{name}.wav"))} bytes', flush=True)
    midi = os.path.join(WORK, 'dream-girl-theme-v1.mid')
    write_midi(midi)
    print(f'MIDI: {midi}  {os.path.getsize(midi)} bytes', flush=True)
    h = hashlib.sha256(open(wav, 'rb').read()).hexdigest()
    print(f'WAV sha256: {h}')
    print('DONE')

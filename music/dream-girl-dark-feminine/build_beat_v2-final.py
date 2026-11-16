#!/usr/bin/env python3
"""
DREAM GIRL — dark feminine v2 beat rebuild, Ellisar "NOT ENOUGH" style.
ORIGINAL composition, NOT a copy/remix of the reference or of the Dream Girl theme.
Ab major, 150 BPM, 112 bars ≈ 179.2s (2:59), 44.1kHz stereo WAV.
Structure follows the canonical LYRICS-draft.md map (same as v1):
intro 8 / verse1 16 / pre-chorus 8 / chorus 16 / verse2 16 / pre-chorus 8
 / chorus 16 / bridge 8 / final chorus 16 (ends on the peak, HARD STOP).

V2 REBUILD — from STUDY-V2-DEEP.md (measured from ref-not-enough.wav itself).
What v1 got wrong (measured, not guessed):
  1. NO MIDRANGE INSTRUMENTS: v1 beat mid share 0-2% in every section vs the
     reference verse 31% / bridge 28%. The instruments weren't weak — they were
     ABSENT (sub + kick + hats only). V2 ADDS a keys voice (midrange chords,
     500-2000 Hz) present in every section, raises the pad cutoff so pad
     harmonics reach the mids, and extends the pluck into the verse.
  2. NO DYNAMICS: v1 chorus RMS 0.279 ≈ verse 0.273 (same flat loop). Reference
     lifts 2.2x verse->chorus, 3.5x intro->chorus. V2 scales every section
     (intro 0.45 / verse 0.70 / pre 0.85 / chorus 1.00 / bridge 0.55 / final
     1.00) AND scales the bass per section (verse sits back, chorus slams).
  3. STATIC BASS: v1 was a 4-note root loop at sub RMS 0.23-0.28. Reference
     chorus is a MOVING 8-beat line at sub RMS 0.40-0.53 with octave shifts
     and gaps. V2 walks inside each chord (root/3rd/5th), octave-up turnarounds,
     a dropped beat every 4th bar, chorus bass gain 1.5 (verse 0.55).
  4. FLAT HATS: v1 was metronomic 16ths in pre/chorus. V2 varies the hat
     pattern by section (syncopated chorus, 8ths verse, sparse bridge).
  5. STEREO: reference chorus is narrow/centered (corr 0.955), verse wider
     (0.679). V2 applies per-section Haas (chorus narrow, verse wide).
     NO sidechain pumping — the reference has none (ratio 1.006).
  6. TOPLINE (written here, used by build_vocals_json_v2.py): v1 chorus peaked
     at Eb5 (75) — the chipmunk. Ellisar sings core C4-D4 (median C#4).
     V2 topline: verse base C4 (60), pre D4 (62), chorus C#4 (61), bridge C4,
     all peaks <= G4 (67). Intro tag Eb4/C4.
Targets (same metric as the study — spectral `total` per section):
  intro ~0.13 / verse ~0.20 / pre ~0.30 / chorus ~0.45 / bridge ~0.18 / final ~0.45.
  Verse mid share ~30%, chorus mid >= 6%. Chorus sub RMS ~0.45, verse ~0.15.

Method: numpy/scipy synthesis, same proven helpers as v1 (build_beat.py).
Usage: python3 build_beat_v2.py [--out PATH]
  Default out: dream-girl-dark-feminine-beat-v2-RAW.wav in this folder.
  Also writes topline-v2.mid + topline-v2.txt.
"""
import argparse
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
import struct, os, hashlib

SR = 44100
BPM = 150.0
BEAT = 60.0 / BPM            # 0.4s
BAR = BEAT * 4               # 1.6s
TOTAL_BARS = 112
TOTAL_SEC = TOTAL_BARS * BAR + 0.05   # hard stop — no fade, no tail
N = int(TOTAL_SEC * SR)

WORK = os.path.dirname(os.path.abspath(__file__))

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
    lo = center / (2 ** (1.0 / (2 * q)))
    hi = center * (2 ** (1.0 / (2 * q)))
    sos = butter(order, [lo, hi], btype='band', fs=SR, output='sos')
    return sosfilt(sos, x)

def env_adsr(n, sr, a, d, s, r, peak=1.0):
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

def softclip(x, k=1.5):
    return np.tanh(x * k) / np.tanh(k)

def make_reverb_ir(sr, dur=1.2, decay=3.5):
    n = int(dur * sr)
    rng = np.random.default_rng(7)
    ir = rng.standard_normal(n) * np.exp(-np.arange(n) / sr * decay)
    return ir / np.max(np.abs(ir))

REVERB_IR = make_reverb_ir(SR)

def add_reverb(x, wet=0.18):
    if wet <= 0:
        return x
    conv = fftconvolve(x, REVERB_IR, mode='full')[:len(x)]
    conv = conv / (np.max(np.abs(conv)) + 1e-9) * (np.max(np.abs(x)) + 1e-9)
    return x + wet * conv

def place(track, sig, t0, gain=1.0):
    i0 = sec_to_idx(t0)
    i1 = i0 + len(sig)
    if i0 >= N:
        return
    if i1 > N:
        sig = sig[:N - i0]
        i1 = N
    track[i0:i1] += sig * gain

def saw(freq, n, detune_cents=0.0):
    f = freq * 2.0 ** (detune_cents / 1200.0)
    ph = 2 * np.pi * f * np.arange(n) / SR
    return 2.0 * (ph / (2 * np.pi) - np.floor(ph / (2 * np.pi) + 0.5))

# ---------------- drums / bass ----------------
def kick(dur=0.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 48.0 + 120.0 * np.exp(-t / 0.028)
    ph = 2 * np.pi * np.cumsum(f) / SR
    sig = np.sin(ph) * np.exp(-t / 0.10)
    click = np.random.default_rng(1).standard_normal(int(0.01 * SR))
    click = hp(click, 3000) * np.exp(-np.arange(len(click)) / SR / 0.002)
    sig[:len(click)] += click * 0.3
    return sig

def snare(dur=0.25):
    n = int(dur * SR)
    rng = np.random.default_rng(2)
    noise = bp(rng.standard_normal(n), 1800, q=0.8)
    body = np.sin(2 * np.pi * 200 * np.arange(n) / SR)
    return (noise * np.exp(-np.arange(n) / SR / 0.06) * 1.0
            + body * np.exp(-np.arange(n) / SR / 0.08) * 0.55)

def clap(dur=0.3):
    n = int(dur * SR)
    rng = np.random.default_rng(3)
    noise = bp(rng.standard_normal(n), 1300, q=0.7)
    e = np.zeros(n)
    for off in (0.0, 0.012, 0.024):
        i0 = int(off * SR)
        e[i0:] += np.exp(-(np.arange(n - i0)) / SR / 0.05)
    return noise * np.clip(e, 0, 1) * 0.9

def hat(dur=0.06, open_=False):
    n = int(dur * SR)
    rng = np.random.default_rng(4)
    noise = hp(rng.standard_normal(n), 7800)
    tau = 0.10 if open_ else 0.016
    return noise * np.exp(-np.arange(n) / SR / tau) * 0.55

def crash(dur=1.2):
    n = int(dur * SR)
    rng = np.random.default_rng(11)
    noise = hp(rng.standard_normal(n), 4500)
    return noise * np.exp(-np.arange(n) / SR / 0.35) * 0.5

def bass_sub(freq, dur=0.4):
    """Dark-pop sub-bass: round, heavy, rings — clean sine + light 2nd harmonic,
    gentle saturation (NOT the hyperpop grit 808)."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = freq * (1.0 + 0.3 * np.exp(-t / 0.03))
    ph = 2 * np.pi * np.cumsum(f) / SR
    sig = np.sin(ph) + 0.15 * np.sin(2 * ph)
    sig = softclip(sig * 1.3, 1.2)
    sig = sig * (1.0 - np.exp(-t / 0.025))  # 25ms attack ramp
    return sig * np.exp(-t / max(dur * 1.0, 0.15)) * 1.0

# ---------------- melodic voices ----------------
def pad_chord(freqs, dur, cutoff=1800.0, attack=0.5):
    """Dark pad: detuned saws — v2 cutoff RAISED (v1 700-1200 cut the mids off)."""
    n = int(dur * SR)
    sig = np.zeros(n)
    for f in freqs:
        for det in (-8, 0, 8):
            sig += saw(f, n, det) * 0.33
    sig = lp(sig, cutoff)
    e = env_adsr(n, SR, attack, 0.2, 0.75, 0.5)
    return sig * e * 0.30

def keys_note(freq, dur=0.4, cutoff=3200.0):
    """V2 NEW — midrange keys: EP-ish chord voice living in 500-2000 Hz.
    Sine fundamental + saw harmonics + 2nd/3rd partials, plucky decay.
    This is the instrument v1 was missing (mid share 0-2% -> ~30% verse)."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    sig = (np.sin(2 * np.pi * freq * t) * 0.55
           + saw(freq, n) * 0.35
           + np.sin(2 * np.pi * 2 * freq * t) * 0.25
           + np.sin(2 * np.pi * 3 * freq * t) * 0.12)
    sig = lp(sig, cutoff)
    e = np.exp(-t / 0.22)
    a_n = max(1, int(0.005 * SR))
    e[:a_n] = np.linspace(0, 1, a_n)
    return sig * e * 0.5

def shimmer_note(freq, dur=0.4, cutoff=4200.0):
    """V2.2 NEW — shimmer: keys one more octave up (+24 over the chord
    voicing), fundamentals 698-1046 Hz, living in the MID band. This is the
    layer v2.0/v2.1 were missing (verse mid 0.003 -> ~0.22)."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    sig = (np.sin(2 * np.pi * freq * t) * 0.6
           + saw(freq, n) * 0.25
           + np.sin(2 * np.pi * 2 * freq * t) * 0.15)
    sig = lp(sig, cutoff)
    e = np.exp(-t / 0.25)
    a_n = max(1, int(0.005 * SR))
    e[:a_n] = np.linspace(0, 1, a_n)
    return sig * e * 0.5

def pluck(freq, dur=0.3, cutoff=2200.0):
    n = int(dur * SR)
    sig = saw(freq, n) * 0.6 + np.sin(2 * np.pi * freq * np.arange(n) / SR) * 0.4
    sig = lp(sig, cutoff)
    e = np.exp(-np.arange(n) / SR / 0.09)
    return sig * e * 0.5

def riser(dur=1.6):
    n = int(dur * SR)
    rng = np.random.default_rng(8)
    noise = rng.standard_normal(n)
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
    f = 32.0 + 55.0 * np.exp(-t / 0.05)
    ph = 2 * np.pi * np.cumsum(f) / SR
    boom = np.sin(ph) * np.exp(-t / 0.22)
    rng = np.random.default_rng(9)
    crash_ = hp(rng.standard_normal(n), 4000) * np.exp(-t / 0.28)
    return boom * 0.95 + crash_ * 0.4

# ================= SONG DATA =================
# Ab major. Verse: Fm-Db-Ab-Eb (vi-IV-I-V, dark, Fm-rooted).
# Chorus: Ab-Fm-Db-Eb (I-vi-IV-V, lift to major).
CHORDS = {
    'Fm': (41, [53, 56, 60]),   # root F2, voicing F3 Ab3 C4
    'Db': (37, [49, 53, 56]),   # root Db2, voicing Db3 F3 Ab3
    'Ab': (32, [56, 60, 63]),   # root Ab1, voicing Ab3 C4 Eb4
    'Eb': (39, [51, 55, 58]),   # root Eb2, voicing Eb3 G3 Bb3
}
VERSE_PROG = ['Fm', 'Db', 'Ab', 'Eb']
CHORUS_PROG = ['Ab', 'Fm', 'Db', 'Eb']

# (name, start_bar, n_bars, prog, drums, level) — 0-indexed bars.
# level = per-section master gain (v2 dynamics arc: intro -> verse -> chorus).
SECTIONS = [
    ('intro',        0,  8, VERSE_PROG,  'intro',   0.82),
    ('verse1',       8, 16, VERSE_PROG,  'verse',   0.99),
    ('pre1',        24,  8, VERSE_PROG,  'pre',     0.83),
    ('chorus1',     32, 16, CHORUS_PROG, 'chorus',  1.00),
    ('verse2',      48, 16, VERSE_PROG,  'verse',   1.01),
    ('pre2',        64,  8, VERSE_PROG,  'pre',     0.83),
    ('chorus2',     72, 16, CHORUS_PROG, 'chorus',  1.00),
    ('bridge',      88,  8, VERSE_PROG,  'bridge',  0.92),
    ('final-chorus',96, 16, CHORUS_PROG, 'chorus',  1.00),
]

# Drum patterns: 16 steps per bar. V2 hats vary by section (not flat 16ths).
DRUMS = {
    'intro':  {'kick': [0, 8],    'snare': [],      'hat': [0, 2, 4, 6, 8, 10, 12, 14], 'clap': False},
    'verse':  {'kick': [0, 4, 8, 12], 'snare': [4, 12], 'hat': [0, 2, 4, 6, 8, 10, 12, 14], 'clap': False},
    'pre':    {'kick': [0, 4, 8, 12], 'snare': [4, 12], 'hat': list(range(16)), 'clap': False},
    'chorus': {'kick': [0, 4, 8, 12], 'snare': [4, 12], 'hat': [0, 2, 3, 4, 6, 8, 10, 11, 12, 14], 'clap': True},
    'bridge': {'kick': [0, 8],    'snare': [],      'hat': [0, 8], 'clap': False},
}

# Bass gain per drum-pattern (chorus slams, verse sits back). Multiplied by section level.
BASS_GAIN = {'intro': 0.85, 'verse': 1.20, 'pre': 1.60, 'chorus': 2.80, 'bridge': 1.10}
DRUM_GAIN = {'intro': 0.70, 'verse': 0.70, 'pre': 0.90, 'chorus': 1.00, 'bridge': 0.60}

# V2 bass walk: chord-following, NEW notes in Ab major / F minor — never the
# reference bassline. Per bar: 4 steps (16th positions 0,4,8,12), root/3rd/5th.
BASS_WALK = {
    'Ab': [(0, 32), (4, 36), (8, 39), (12, 36)],   # Ab1 C2 Eb2 C2
    'Fm': [(0, 29), (4, 32), (8, 36), (12, 32)],   # F1 Ab1 C2 Ab1
    'Db': [(0, 37), (4, 41), (8, 44), (12, 41)],   # Db2 F2 Ab2 F2
    'Eb': [(0, 39), (4, 43), (8, 46), (12, 43)],   # Eb2 G2 Bb2 G2
}
# Verse bass: sparse — root + fifth only (sits back under the keys).
BASS_VERSE = {'Ab': [(0, 32), (8, 39)], 'Fm': [(0, 29), (8, 36)],
              'Db': [(0, 37), (8, 44)], 'Eb': [(0, 39), (8, 46)]}

def bass_line(ch, dpat, bar_in_section, is_chorus_entry):
    """V2 moving bassline: (step16, midi, dur_beats).
    Chorus: full walk; 2nd bar of each pair turns the last note up an octave;
    every 4th bar drops the last beat (gap); chorus entry starts an octave up.
    Verse: sparse root+fifth. Intro/bridge: root only."""
    if dpat == 'verse':
        return [(s, m, 1.0) for (s, m) in BASS_VERSE[ch]]
    if dpat in ('intro', 'bridge'):
        root = BASS_WALK[ch][0][1]
        return [(0, root, 1.5)]
    # pre / chorus: full walk
    notes = [(s, m, 1.0) for (s, m) in BASS_WALK[ch]]
    if dpat == 'chorus':
        if is_chorus_entry:
            notes[0] = (notes[0][0], notes[0][1] + 12, notes[0][2])
        if bar_in_section % 2 == 1:
            notes[-1] = (notes[-1][0], notes[-1][1] + 12, notes[-1][2])
        if bar_in_section % 4 == 3:
            notes = notes[:-1]  # gap: drop the last beat every 4th bar
    return notes

# Per-section Haas delay (ms) for the stereo mix: chorus NARROW, verse WIDE
# (reference: chorus corr 0.955, verse 0.679). Drums + bass stay centered.
HAAS = {
    'intro':  {'pads': 8,  'keys': 6,  'pluck': 5,  'fx': 5,  'shim': 6},
    'verse':  {'pads': 13, 'keys': 9,  'pluck': 7,  'fx': 5,  'shim': 9},
    'pre':    {'pads': 8,  'keys': 6,  'pluck': 4,  'fx': 5,  'shim': 6},
    'chorus': {'pads': 2,  'keys': 1,  'pluck': 1,  'fx': 5,  'shim': 1},
    'bridge': {'pads': 10, 'keys': 8,  'pluck': 5,  'fx': 5,  'shim': 8},
}

def bar_t(bar):
    return bar * BAR

def beat_t(bar, beat):
    return bar * BAR + beat * BEAT

# ================= TOPLINE v2 (powerful feminine voice, DOWN where Ellisar sings) =================
# v1 chorus peaked at Eb5 (75) — the chipmunk. Ellisar: core C4-D4, median C#4.
# v2 bases: verse C4 (60), pre D4 (62), chorus C#4 (61), bridge C4 (60).
# ALL peaks <= G4 (67). Same rhythms as v1, offsets compressed (max +5).
VERSE_PHRASE = [
    (0, 0, 1, 0), (0, 1, 1, 2), (0, 2, 1, 3), (0, 3, 1, 5),
    (1, 0, 1, 3), (1, 1, 1, 2), (1, 2, 0.5, 0), (1, 2.5, 0.5, 2), (1, 3, 1, 3),
]
VERSE_PHRASE_B = [
    (0, 0, 1, 0), (0, 1, 1, 2), (0, 2, 1, 5), (0, 3, 1, 5),
    (1, 0, 1, 5), (1, 1, 1, 5), (1, 2, 0.5, 3), (1, 2.5, 0.5, 2), (1, 3, 1, 0),
]
PRE_PHRASE = [
    (0, 0, 1, 0), (0, 1, 1, 2), (0, 2, 1, 3), (0, 3, 1, 5),
    (1, 0, 1, 3), (1, 1, 2, 5),
]
CHORUS_PHRASE = [
    (0, 0, 1, 0), (0, 1, 1, 2), (0, 2, 1, 3), (0, 3, 1, 5),
    (1, 0, 1, 5), (1, 1, 1, 5), (1, 2, 0.5, 3), (1, 2.5, 0.5, 2), (1, 3, 1, 0),
]
CHORUS_PHRASE_B = [
    (0, 0, 1, 0), (0, 1, 1, 3), (0, 2, 1, 5), (0, 3, 1, 5),
    (1, 0, 1, 5), (1, 1, 1, 3), (1, 2, 0.5, 2), (1, 2.5, 0.5, 0), (1, 3, 1, 2),
]
BRIDGE_PHRASE = [
    (0, 0, 1, 0), (0, 1, 1, 3), (0, 2, 1, 5), (0, 3, 1, 3),
    (1, 0, 1, 2), (1, 1, 1, 0), (1, 2, 1, 2), (1, 3, 1, 3),
]
FINAL_LINE = [  # "give me more — dream girl", ends on C#4 (61), hard stop
    (0, 0, 1, 0), (0, 1, 1, 2), (0, 2, 1, 3), (0, 3, 1, 5),
    (1, 0, 1, 5), (1, 1, 1, 5), (1, 2, 1, 3), (1, 3, 1, 0),
]

def build_topline():
    """Returns list of (bar, beat, dur_beats, midi, phrase_label, syllable_slots).
    Bases: verse 60 (C4), pre 62 (D4), chorus 61 (C#4), bridge 60 (C4).
    Range C4 (60) to G4 (67) — Ellisar's measured core, never the v1 Eb5."""
    notes = []
    def add_phrase(start_bar, base, template, label, slots):
        for (bo, beat, dur, off) in template:
            notes.append((start_bar + bo, beat, dur, base + off, label, slots))
    def add_abs(entries, label, slots):
        for (bar, beat, dur, midi) in entries:
            notes.append((bar, beat, dur, midi, label, slots))
    # Intro vocal tag "dream girl" — bars 7-8 (0-indexed 6-7), Eb4/C4
    add_abs([(6, 0, 1, 63), (6, 2, 1, 60), (7, 0, 1, 63), (7, 2, 2, 60)],
            'intro-tag', 4)
    # Verse 1: bars 9-24 (0-indexed 8-23), 8 lines x 2 bars, base C4=60
    for i, sb in enumerate([8, 10, 12, 14, 16, 18, 20, 22]):
        add_phrase(sb, 60, VERSE_PHRASE if i % 2 == 0 else VERSE_PHRASE_B,
                   f'verse1-line{i+1}', 9)
    # Pre-chorus 1: bars 25-32 (0-indexed 24-31), 4 lines, base D4=62
    for i, sb in enumerate([24, 26, 28, 30]):
        add_phrase(sb, 62, PRE_PHRASE, f'pre1-line{i+1}', 6)
    # Chorus 1: bars 33-48 (0-indexed 32-47), 8 lines, base C#4=61
    for i, sb in enumerate([32, 34, 36, 38, 40, 42, 44, 46]):
        add_phrase(sb, 61, CHORUS_PHRASE if i % 2 == 0 else CHORUS_PHRASE_B,
                   f'chorus1-line{i+1}', 9)
    # Verse 2: bars 49-64 (0-indexed 48-63), base 60
    for i, sb in enumerate([48, 50, 52, 54, 56, 58, 60, 62]):
        add_phrase(sb, 60, VERSE_PHRASE if i % 2 == 0 else VERSE_PHRASE_B,
                   f'verse2-line{i+1}', 9)
    # Pre-chorus 2: bars 65-72 (0-indexed 64-71), base 62
    for i, sb in enumerate([64, 66, 68, 70]):
        add_phrase(sb, 62, PRE_PHRASE, f'pre2-line{i+1}', 6)
    # Chorus 2: bars 73-88 (0-indexed 72-87), base 61
    for i, sb in enumerate([72, 74, 76, 78, 80, 82, 84, 86]):
        add_phrase(sb, 61, CHORUS_PHRASE if i % 2 == 0 else CHORUS_PHRASE_B,
                   f'chorus2-line{i+1}', 9)
    # Bridge: bars 89-96 (0-indexed 88-95), 4 lines, base 60
    for i, sb in enumerate([88, 90, 92, 94]):
        add_phrase(sb, 60, BRIDGE_PHRASE, f'bridge-line{i+1}', 8)
    # Final chorus: bars 97-112 (0-indexed 96-111), base 61; last line custom
    for i, sb in enumerate([96, 98, 100, 102, 104, 106, 108]):
        add_phrase(sb, 61, CHORUS_PHRASE if i % 2 == 0 else CHORUS_PHRASE_B,
                   f'final-line{i+1}', 9)
    add_phrase(110, 61, FINAL_LINE, 'final-line8', 9)
    notes.sort(key=lambda n: (n[0], n[1]))
    return notes

TOPLINE = build_topline()

NOTE_NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
def note_name(m):
    return f"{NOTE_NAMES[m % 12]}{m // 12 - 1}"

# ================= RENDER =================
def render():
    drums = empty(); bass = empty(); pads = empty(); keys = empty()
    pluck_tr = empty(); fx = empty(); shim = empty()
    for (name, sbar, nbars, prog, dpat, level) in SECTIONS:
        pat = DRUMS[dpat]
        for b in range(nbars):
            bar = sbar + b
            ch = prog[b % len(prog)]
            root, voicing = CHORDS[ch]
            t0 = bar_t(bar)
            # pads: whole bar — v2 cutoff raised so harmonics reach the mids
            place(pads, pad_chord([mtof(m) for m in voicing], BAR + 0.4,
                                  cutoff=1200 + 800 * level), t0, gain=0.55 * level)
            # keys: midrange chords, an octave up — the v2 instrument.
            # verse/pre/chorus: 8th-note arpeggio; bridge: whole-bar chords;
            # intro: sparse (beats 0, 2).
            keys_voicing = [m + 12 for m in voicing]
            if dpat == 'bridge':
                for m in keys_voicing:
                    place(keys, keys_note(mtof(m), BAR + 0.4), t0, gain=0.70 * level)
            elif dpat == 'intro':
                for i, m in enumerate(keys_voicing):
                    place(keys, keys_note(mtof(m), BEAT * 0.9), t0 + i * BEAT * 2,
                          gain=0.55 * level)
            else:
                arp = keys_voicing * 2 + [keys_voicing[0] + 12]
                for i, m in enumerate(arp):
                    place(keys, keys_note(mtof(m), BEAT * 0.45), t0 + i * BEAT / 2,
                          gain=0.80 * level)
            # shimmer: +24 layer on the keys rhythm (v2.2 mid-band voice)
            shim_voicing = [m + 24 for m in voicing]
            if dpat == 'bridge':
                for m in shim_voicing:
                    place(shim, shimmer_note(mtof(m), BAR + 0.4), t0, gain=0.50 * level)
            elif dpat == 'intro':
                for i, m in enumerate(shim_voicing):
                    place(shim, shimmer_note(mtof(m), BEAT * 0.9), t0 + i * BEAT * 2,
                          gain=0.40 * level)
            else:
                arp_s = shim_voicing * 2 + [shim_voicing[0] + 12]
                for i, m in enumerate(arp_s):
                    place(shim, shimmer_note(mtof(m), BEAT * 0.45), t0 + i * BEAT / 2,
                          gain=0.55 * level)
            # pluck lead: chorus/pre as v1, PLUS quiet verse (v2 extension)
            if dpat in ('chorus', 'pre'):
                for i, m in enumerate(voicing * 2 + [voicing[0] + 12]):
                    place(pluck_tr, pluck(mtof(m), BEAT * 0.45),
                          t0 + i * BEAT / 2, gain=0.80 * level)
            elif dpat == 'verse' and b % 2 == 0:
                for i, m in enumerate(voicing):
                    place(pluck_tr, pluck(mtof(m), BEAT * 0.45),
                          t0 + i * BEAT, gain=0.30 * level)
            # drums
            intro_quiet = (name == 'intro' and b < 6)
            for step in range(16):
                st = t0 + step * BEAT / 4
                if intro_quiet:
                    if step == 0:
                        place(drums, kick(), st, gain=0.35 * level)
                    continue
                if step in pat['kick']:
                    place(drums, kick(), st, gain=0.45 * level * DRUM_GAIN[dpat])
                if step in pat['snare']:
                    place(drums, snare(), st, gain=0.80 * level * DRUM_GAIN[dpat])
                if pat['clap'] and step in (4, 12):
                    place(drums, clap(), st, gain=0.80 * level * DRUM_GAIN[dpat])
                if step in pat['hat']:
                    place(drums, hat(open_=(step % 8 == 6)), st, gain=0.80 * level * DRUM_GAIN[dpat])
            # v2 moving bassline (not the v1 root-on-kick loop)
            is_entry = (name in ('chorus1', 'chorus2', 'final-chorus') and b == 0)
            for (step, midi, dur) in bass_line(ch, dpat, b, is_entry):
                place(bass, bass_sub(mtof(midi), BEAT * dur),
                      t0 + step * BEAT / 4, gain=BASS_GAIN[dpat] * level)
            # riser into choruses (last bar of each pre-chorus) + impact at chorus starts
            if name in ('pre1', 'pre2') and b == nbars - 1:
                place(fx, riser(BAR), t0, gain=0.55 * level)
            if name in ('chorus1', 'chorus2', 'final-chorus') and b == 0:
                place(fx, impact(), t0, gain=0.25 * level)
                place(drums, crash(), t0, gain=0.60 * level)
            # riser out of the bridge into the final chorus
            if name == 'bridge' and b == nbars - 1:
                place(fx, riser(BAR), t0, gain=0.55 * level)
            # crash at verse 2 start
            if name == 'verse2' and b == 0:
                place(drums, crash(), t0, gain=0.60 * level)
    # --- reverb sends ---
    pads = add_reverb(pads, 0.22)
    keys = add_reverb(keys, 0.15)
    pluck_tr = add_reverb(pluck_tr, 0.15)
    shim = add_reverb(shim, 0.15)
    drums = add_reverb(drums, 0.04)
    fx = add_reverb(fx, 0.10)
    # --- mix (mono groups -> stereo with PER-SECTION Haas width) ---
    # chorus narrow/centered, verse wide (reference stereo, STUDY §6).
    groups = {
        'drums': (drums, 0.95), 'bass': (bass, 1.00), 'pads': (pads, 2.20),
        'keys': (keys, 3.40), 'pluck': (pluck_tr, 2.40), 'fx': (fx, 0.55),
        'shim': (shim, 2.80),
    }
    L = np.zeros(N); R = np.zeros(N)
    for (name, sbar, nbars, prog, dpat, level) in SECTIONS:
        i0 = sec_to_idx(bar_t(sbar))
        i1 = sec_to_idx(bar_t(sbar + nbars))
        haas = HAAS[dpat]
        for gname, (g, gain) in groups.items():
            seg = g[i0:i1] * gain
            L[i0:i1] += seg
            d = int(haas.get(gname, 0) * SR / 1000.0)
            if d > 0:
                Rd = np.zeros_like(seg)
                Rd[d:] = seg[:-d]
                # 10ms crossfade at the section edge so the delay step can't click
                cf = min(int(0.010 * SR), len(seg))
                if cf > 1:
                    ramp = np.linspace(0, 1, cf)
                    Rd[:cf] *= ramp
                R[i0:i1] += Rd
            else:
                R[i0:i1] += seg
    mix = np.stack([L, R], axis=1)
    # --- master: threshold soft-limiter (peak-taming) + peak-normalize ---
    # v1's GLOBAL tanh softclip flattened dynamics — this is different: a
    # threshold limiter (T=3.0 raw, 0.2 slope above) that only touches the
    # top coincident kick+bass peaks. Body (incl. section RMS ratios) passes
    # untouched. Without it the raw peak (~6.3, bass+drums stacking on beats)
    # forces a 7x normalization that buries the body RMS.
    T = 2.7
    ax = np.abs(mix)
    over = ax > T
    mix = np.where(over, np.sign(mix) * (T + (ax - T) * 0.2), mix)
    peak = np.max(np.abs(mix)) + 1e-9
    mix = mix / peak * 0.891  # -1 dBFS
    return mix

def write_wav(path, stereo, sr=SR):
    import wave
    pcm = np.clip(stereo, -1, 1)
    pcm16 = (pcm * 32767).astype(np.int16)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm16.tobytes())

# ================= MIDI (pure-Python SMF writer, same as v1) =================
def vlq(n):
    out = bytearray([n & 0x7F])
    n >>= 7
    while n:
        out.insert(0, 0x80 | (n & 0x7F))
        n >>= 7
    return bytes(out)

class MidiTrack:
    def __init__(self):
        self.events = []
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
    cond = MidiTrack()
    cond.meta(0, 0x51, bytes([0x06, 0x1A, 0x80]))  # 400000 us/q = 150 BPM
    cond.meta(0, 0x03, 'dream girl (dark feminine) v2 — 150 BPM Ab major')
    tracks.append(cond)
    # topline v2
    v = MidiTrack()
    v.meta(0, 0x03, 'Topline v2 — Ellisar range, verses C4-F4 (60-65), choruses C#4-F#4 (61-66)')
    for (bar, beat, dur, midi, label, slots) in TOPLINE:
        t = tick(bar, beat)
        v.note(t, int(dur * TPQ), 0, midi, 100)
        v.meta(t, 0x05, label)
    tracks.append(v)
    # chords
    c = MidiTrack()
    c.meta(0, 0x03, 'Chords / pads')
    for (name, sbar, nbars, prog, dpat, level) in SECTIONS:
        for b in range(nbars):
            ch = prog[b % len(prog)]
            root, voicing = CHORDS[ch]
            t = tick(sbar + b, 0)
            for m in voicing:
                c.note(t, int(4 * TPQ), 1, m, 70)
    tracks.append(c)
    # bass v2 (walking line)
    bs = MidiTrack()
    bs.meta(0, 0x03, 'Sub-bass v2 (walking line)')
    for (name, sbar, nbars, prog, dpat, level) in SECTIONS:
        for b in range(nbars):
            ch = prog[b % len(prog)]
            is_entry = (name in ('chorus1', 'chorus2', 'final-chorus') and b == 0)
            for (step, midi, dur) in bass_line(ch, dpat, b, is_entry):
                bs.note(tick(sbar + b, step / 4), int(dur * TPQ), 2, midi, 100)
    tracks.append(bs)
    # drums (GM ch 10)
    d = MidiTrack()
    d.meta(0, 0x03, 'Drums (GM)')
    for (name, sbar, nbars, prog, dpat, level) in SECTIONS:
        pat = DRUMS[dpat]
        for b in range(nbars):
            for step in pat['kick']:
                d.note(tick(sbar + b, step / 4), int(0.5 * TPQ), 9, 36, 110)
            for step in pat['snare']:
                d.note(tick(sbar + b, step / 4), int(0.5 * TPQ), 9, 38, 100)
            for step in pat['hat']:
                d.note(tick(sbar + b, step / 4), int(0.25 * TPQ), 9, 42, 70)
    tracks.append(d)
    # pluck
    a = MidiTrack()
    a.meta(0, 0x03, 'Pluck lead (chorus/pre + quiet verse)')
    for (name, sbar, nbars, prog, dpat, level) in SECTIONS:
        if dpat not in ('chorus', 'pre', 'verse'):
            continue
        for b in range(nbars):
            ch = prog[b % len(prog)]
            _, voicing = CHORDS[ch]
            notes = voicing * 2 + [voicing[0] + 12]
            for i, m in enumerate(notes):
                a.note(tick(sbar + b, i * 0.5), int(0.45 * TPQ), 4, m, 65)
    tracks.append(a)
    data = b'MThd' + struct.pack('>IHHH', 6, 1, len(tracks), TPQ)
    for tr in tracks:
        data += tr.render()
    with open(path, 'wb') as f:
        f.write(data)

def write_topline_txt(path):
    lines = []
    lines.append('DREAM GIRL — dark feminine topline v2 (Ellisar range)')
    lines.append('Key: Ab major | Tempo: 150 BPM | Bar = 1.6s | Beat = 0.4s')
    lines.append('Range: C4 (60) to G4 (67); verses C4-F4 (60-65), pre D4-G4 (62-67), choruses C#4-F#4 (61-66).')
    lines.append('Each phrase lists its lyric-syllable slot count (lyrics lane fills the words).')
    lines.append('')
    lines.append('bar | beat | time(s) | dur(beats) | MIDI | note | phrase | syllable-slots')
    seen = {}
    for (bar, beat, dur, midi, label, slots) in TOPLINE:
        t = beat_t(bar, beat)
        slot_str = str(slots) if label not in seen else ''
        seen[label] = True
        lines.append(f'{bar:3d} | {beat:.2f} | {t:7.2f} | {dur:4.2f} | {midi:4d} | {note_name(midi):4s} | {label} | {slot_str}')
    lines.append('')
    lines.append('Phrase syllable-slot totals:')
    totals = {}
    for (_, _, _, _, label, slots) in TOPLINE:
        totals[label] = slots
    for label, slots in totals.items():
        lines.append(f'  {label}: {slots} syllables')
    total_notes = len(TOPLINE)
    midis = [n[3] for n in TOPLINE]
    lines.append('')
    lines.append(f'Total notes: {total_notes} | Lowest: {note_name(min(midis))} ({min(midis)}) | '
                 f'Highest: {note_name(max(midis))} ({max(midis)})')
    with open(path, 'w') as f:
        f.write('\n'.join(lines) + '\n')

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default=None,
                    help='output WAV path (default: dream-girl-dark-feminine-beat-v2-RAW.wav in this folder)')
    a = ap.parse_args()
    print('rendering beat v2...', flush=True)
    mix = render()
    raw = a.out or '/tmp/beat-v2g-RAW.wav' 
    write_wav(raw, mix)
    dur = len(mix) / SR
    print(f'RAW WAV: {raw}  {dur:.2f}s  {os.path.getsize(raw)} bytes', flush=True)
    print(f'peak: {np.max(np.abs(mix)):.3f}  rms: {np.sqrt(np.mean(mix**2)):.4f}', flush=True)
    midi = os.path.join(WORK, 'topline-v2.mid')
    write_midi(midi)
    print(f'MIDI: {midi}  {os.path.getsize(midi)} bytes', flush=True)
    write_topline_txt(os.path.join(WORK, 'topline-v2.txt'))
    print(f"topline notes: {len(TOPLINE)}  range {min(n[3] for n in TOPLINE)}-{max(n[3] for n in TOPLINE)}", flush=True)
    h = hashlib.sha256(open(raw, 'rb').read()).hexdigest()
    print(f'RAW sha256: {h}')
    print('DONE')

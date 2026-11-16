#!/usr/bin/env python3
"""
DREAM GIRL — hyperpop beat in the style of 100 gecs "hand crushed by a mallet"
v2 REDO (2026-11-15, deep-study rebuild). ORIGINAL composition, NOT a copy/remix
of the reference or of the Dream Girl theme.
C# minor, 170 BPM, 88 bars ≈ 124.2s (2:04), 44.1kHz stereo WAV.
Structure follows the canonical LYRICS-draft.md map (NO pre-chorus):
intro 4 / verse1 16 / chorus 16 / verse2 16 / breakdown 8 (4 ska + 4 chiptune)
 / final chorus 16 / outro 12 (riff returns, hard stop).

v2 CHANGES (from DEEP-STUDY.md, all measured from the reference audio):
- Topline transposed DOWN 6 semitones: v1 A4-D5 (69-74, median B4=71) -> v2
  F4-A#4 (63-68, median F4=65). Reference vocal center is E4-F#4 (MIDI 64-66);
  v1 sang a perfect fifth too high — the chipmunk. Same contour/rhythm/slots.
- Beat low-end DYNAMICS rebuilt to the reference's shape (sub-band targets):
  intro -39 / verse1 -39 (808 OUT, bass-guitar plucks instead) / verse1 tail
  thins to -54 + riser / chorus -10 SLAM / verse2 -10 HOT / bridge -29 /
  drop -29 / final chorus -10 (first 2 bars thin, then slam) / outro drops.
  v1's sub was FLAT (~-20 everywhere); the reference swings 44 dB.
- Chorus 808 is a ~55 Hz (A1) pedal, not chord-root tracking (ref chorus 808s
  sit 46-59 Hz). Verse 808 is OUT; a bass-guitar pluck (90-140 Hz) carries it.
- Arp presence +10 dB (brighter, louder chiptune arp); lowmid +6-8 dB
  (fatter guitar/bass harmonics).
"""
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
import struct, os, hashlib

SR = 44100
BPM = 170.0
BEAT = 60.0 / BPM            # 0.35294s
BAR = BEAT * 4               # 1.41176s
TOTAL_BARS = 88
TOTAL_SEC = TOTAL_BARS * BAR + 0.6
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

def make_reverb_ir(sr, dur=1.4, decay=3.5):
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

def place(track, sig, t0):
    i0 = sec_to_idx(t0)
    i1 = i0 + len(sig)
    if i0 >= N:
        return
    if i1 > N:
        sig = sig[:N - i0]
        i1 = N
    track[i0:i1] += sig

def saw(freq, n, detune_cents=0.0):
    f = freq * 2.0 ** (detune_cents / 1200.0)
    ph = 2 * np.pi * f * np.arange(n) / SR
    return 2.0 * (ph / (2 * np.pi) - np.floor(ph / (2 * np.pi) + 0.5))

def square(freq, n):
    ph = 2 * np.pi * freq * np.arange(n) / SR
    return np.sign(np.sin(ph))

# ---------------- drums / bass ----------------
def kick(dur=0.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 48.0 + 120.0 * np.exp(-t / 0.028)
    ph = 2 * np.pi * np.cumsum(f) / SR
    sig = np.sin(ph) * np.exp(-t / 0.10)
    click = np.random.default_rng(1).standard_normal(int(0.01 * SR))
    click = hp(click, 3000) * np.exp(-np.arange(len(click)) / SR / 0.002)
    sig[:len(click)] += click * 0.6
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

def bass808(freq, dur=0.4):
    """Distorted 808: pitch-drop sine + heavy tanh saturation + 3rd harmonic."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = freq * (1.0 + 0.7 * np.exp(-t / 0.035))
    ph = 2 * np.pi * np.cumsum(f) / SR
    sig = np.sin(ph) + 0.35 * np.sin(3 * ph)
    sig = softclip(sig * 2.2, 1.6)          # heavy saturation = hyperpop grit
    return sig * np.exp(-t / max(dur * 0.6, 0.08)) * 0.95

def bass_pluck(freq, dur=0.3):
    """Bass-guitar pluck (verse low end, 90-140 Hz): saw+sine, short decay,
    lp 1200 — the reference's verse low end is a bass instrument, not a sub 808."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    sig = saw(freq, n) * 0.5 + np.sin(2 * np.pi * freq * t) * 0.5
    sig = lp(sig, 1200)
    e = np.exp(-t / 0.09)
    return sig * e * 0.8

# ---------------- melodic voices ----------------
def pad_chord(freqs, dur, cutoff=1500.0, attack=0.4):
    n = int(dur * SR)
    sig = np.zeros(n)
    for f in freqs:
        for det in (-8, 0, 8):
            sig += saw(f, n, det) * 0.33
    sig = lp(sig, cutoff)
    e = env_adsr(n, SR, attack, 0.2, 0.75, 0.5)
    return sig * e * 0.28

def pluck(freq, dur=0.3, cutoff=4200.0):
    n = int(dur * SR)
    sig = saw(freq, n) * 0.6 + np.sin(2 * np.pi * freq * np.arange(n) / SR) * 0.4
    sig = lp(sig, cutoff)
    e = np.exp(-np.arange(n) / SR / 0.09)
    return sig * e * 0.5

def square_arp_note(freq, dur=0.22):
    """Chiptune square-wave arp note, bright + slightly detuned shimmer."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    sig = square(freq, n) * 0.55 + square(freq * 1.005, n) * 0.25
    sig = lp(sig, 9000)
    e = np.exp(-t / 0.07)
    return sig * e * 0.42

def ska_guitar(freqs, dur=0.16):
    """Ska-punk 'skank': short staccato power-chord stab on the offbeat.
    Saw stack through a mid bandpass + pick-noise burst = punky, no amp sim needed."""
    n = int(dur * SR)
    sig = np.zeros(n)
    for f in freqs:
        sig += saw(f, n) * 0.5 + saw(f * 2, n) * 0.2
    sig = bp(sig, 900, q=0.5)
    # pick attack
    rng = np.random.default_rng(12)
    pick = hp(rng.standard_normal(int(0.012 * SR)), 2500) * 0.8
    sig[:len(pick)] += pick
    e = np.exp(-np.arange(n) / SR / 0.045)   # palm-muted short decay
    return sig * e * 0.85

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

def sparkle(freq, dur=0.4):
    n = int(dur * SR)
    t = np.arange(n) / SR
    sig = np.sin(2 * np.pi * freq * t) + 0.5 * np.sin(2 * np.pi * freq * 2 * t)
    return sig * np.exp(-t / 0.08) * 0.22

# ================= SONG DATA =================
CHORDS = {
    'C#m': (37, [61, 64, 68]),   # C#4 E4 G#4
    'G#m': (32, [56, 59, 63]),   # G#3 B3 D#4
    'G#':  (32, [56, 60, 63]),   # G#3 C4(B#) D#4 — major dominant
    'A':   (33, [57, 61, 64]),   # A3 C#4 E4
    'E':   (40, [52, 56, 59]),   # E3 G#3 B3
    'F#m': (30, [57, 61, 66]),   # A3 C#4 F#4
}
# LYRICS-TIMING MAP (canonical, from LYRICS-draft.md — 1-indexed bars in the doc,
# 0-indexed here). NO pre-chorus.
VERSE_PROG = ['C#m', 'F#m', 'A', 'G#']      # verse / breakdown family
CHORUS_PROG = ['C#m', 'A', 'E', 'G#']       # chorus leans C#m-A-E-G#
OUTRO_PROG = (['C#m', 'F#m', 'A', 'G#'] * 2
              + ['C#m', 'F#m', 'A', 'C#m'])  # 12 bars, ends on C#m

# (name, start_bar, n_bars, prog, drums, intensity, sub_gain, bass_voice)
# — 0-indexed bars. sub_gain multiplies the 808 (v1 = 1.0 everywhere: FLAT).
# bass_voice: '808' = distorted 808, 'pluck' = bass-guitar pluck (verse, 808 out).
# Targets from DEEP-STUDY.md §3 (sub-band dBFS): intro -39 / verse1 -39 /
# chorus -10 SLAM / verse2 -10 HOT / bridge -29 / drop -29 / finchorus -10.
SECTIONS = [
    ('intro',        0,  4, VERSE_PROG,  'intro',   0.35, 0.30, '808'),
    ('verse1',       4, 16, VERSE_PROG,  'verse',   0.65, 0.0,  'pluck'),
    ('chorus',      20, 16, CHORUS_PROG, 'chorus',  1.00, 6.0,  '808'),
    ('verse2',      36, 16, VERSE_PROG,  'verse',   0.68, 6.0,  '808'),
    ('bridge-ska',  52,  4, VERSE_PROG,  'ska',     0.75, 0.60, '808'),
    ('drop-chiptune',56, 4, CHORUS_PROG, 'drop',    0.70, 1.2,  '808'),
    ('final-chorus',60, 16, CHORUS_PROG, 'chorus',  1.00, 6.0,  '808'),
    ('outro',       76, 12, OUTRO_PROG,  'outro',   0.40, 0.30, '808'),
]

DRUMS = {
    'intro':  {'kick': [],        'snare': [],      'hat': [0, 4, 8, 12], 'clap': False, 'bass': [0]},
    'verse':  {'kick': [0, 7, 10], 'snare': [4, 12], 'hat': [0, 2, 4, 6, 8, 10, 12, 14], 'clap': False, 'bass': [0, 7, 10]},
    'pre':    {'kick': [0, 8],    'snare': [4, 12], 'hat': list(range(0, 16, 2)), 'clap': False, 'bass': [0, 8]},
    'thin':   {'kick': [],        'snare': [],      'hat': [0, 2, 4, 6, 8, 10, 12, 14], 'clap': False, 'bass': []},
    'chorus': {'kick': [0, 4, 8, 12], 'snare': [4, 12], 'hat': list(range(16)), 'clap': True, 'bass': [0, 4, 8, 12]},
    'ska':    {'kick': [0, 8],    'snare': [4, 12], 'hat': [0, 2, 4, 6, 8, 10, 12, 14], 'clap': False, 'bass': [0, 8]},
    'drop':   {'kick': [],        'snare': [],      'hat': [], 'clap': False, 'bass': [0]},
    'outro':  {'kick': [0],       'snare': [],      'hat': [0, 8], 'clap': False, 'bass': [0]},
}

def bar_t(bar):
    return bar * BAR

def beat_t(bar, beat):
    return bar * BAR + beat * BEAT

# ================= TOPLINE v2 (tenor, F4-A#4 / 63-68, mostly F4-F#4 / 63-66) =================
# Phrase templates: (bar_offset, beat, dur_beats, semitone offset from phrase base)
VERSE_PHRASE = [
    (0, 0, 1, 0), (0, 2, 1, 2), (1, 0, 1, 3), (1, 2, 1, 2),
    (2, 0, 1, 0), (2, 2, 1, 2), (3, 0, 1, 3), (3, 2, 2, 5),
]
VERSE_PHRASE_B = [
    (0, 0, 1, 0), (0, 2, 1, 2), (1, 0, 1, 1), (1, 2, 1, 3),
    (2, 0, 1, 2), (2, 2, 1, 0), (3, 0, 1, 2), (3, 2, 2, 3),
]
CHORUS_PHRASE = [
    (0, 0, 1, 0), (0, 1, 1, 2), (0, 2, 1, 3), (0, 3, 1, 2),
    (1, 0, 1, 0), (1, 2, 1, 2), (2, 0, 1, 3), (2, 2, 1, 2),
    (3, 0, 1, 0), (3, 1, 1, 1), (3, 2, 2, 3),
]
CHORUS_PHRASE_B = [
    (0, 0, 1, 3), (0, 2, 1, 2), (1, 0, 1, 0), (1, 2, 1, 2),
    (2, 0, 1, 3), (2, 2, 1, 1), (3, 0, 1, 2), (3, 2, 2, 3),
]
BRIDGE_PHRASE = [
    (0, 0, 1, 0), (0, 2, 1, 2), (1, 0, 2, 3), (2, 0, 1, 2),
    (2, 2, 1, 0), (3, 0, 2, 2),
]

def build_topline():
    """Returns list of (bar, beat, dur_beats, midi, phrase_label, syllable_slots)."""
    notes = []
    def add_phrase(start_bar, base, template, label, slots):
        for (bo, beat, dur, off) in template:
            notes.append((start_bar + bo, beat, dur, base + off, label, slots))
    # Intro vocal tag "dream girl, dream girl" — bars 1-2 (0-indexed 0-1)
    add_phrase(0, 63, [(0, 0, 1, 2), (0, 2, 1, 3), (1, 0, 1, 2), (1, 2, 2, 0)],
               'intro-tag', 4)
    # Verse 1: bars 5-20 (0-indexed 4-19), 4 phrases, base F4=63
    for i, sb in enumerate([4, 8, 12, 16]):
        add_phrase(sb, 63, VERSE_PHRASE if i % 2 == 0 else VERSE_PHRASE_B,
                   f'verse1-phrase{i+1}', 8)
    # Chorus: bars 21-36 (0-indexed 20-35), base F4=65 (offsets 0..3 -> 65..68)
    for i, sb in enumerate([20, 24, 28, 32]):
        add_phrase(sb, 65, CHORUS_PHRASE if i % 2 == 0 else CHORUS_PHRASE_B,
                   f'chorus-phrase{i+1}', 11)
    # Verse 2: bars 37-52 (0-indexed 36-51), base 63
    for i, sb in enumerate([36, 40, 44, 48]):
        add_phrase(sb, 63, VERSE_PHRASE if i % 2 == 0 else VERSE_PHRASE_B,
                   f'verse2-phrase{i+1}', 8)
    # Breakdown (bars 53-60, 0-indexed 52-59): ska phrase + chiptune-drop call
    add_phrase(52, 63, BRIDGE_PHRASE, 'bridge-phrase1', 6)
    add_phrase(56, 65, [(0, 0, 1, 3), (0, 2, 1, 2), (1, 0, 2, 0)],
               'drop-call1', 3)
    # Final chorus: bars 61-76 (0-indexed 60-75), base 71
    for i, sb in enumerate([60, 64, 68, 72]):
        add_phrase(sb, 65, CHORUS_PHRASE if i % 2 == 0 else CHORUS_PHRASE_B,
                   f'finalchorus-phrase{i+1}', 11)
    # Outro: bars 77-88 (0-indexed 76-87) — vocal tag returns, then soft reprise
    add_phrase(76, 63, [(0, 0, 1, 2), (0, 2, 1, 3), (1, 0, 1, 2), (1, 2, 2, 0)],
               'outro-tag', 4)
    add_phrase(84, 63, VERSE_PHRASE_B, 'outro-phrase', 8)
    notes.sort(key=lambda n: (n[0], n[1]))
    return notes

TOPLINE = build_topline()

NOTE_NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
def note_name(m):
    return f"{NOTE_NAMES[m % 12]}{m // 12 - 1}"

# ================= RENDER =================
def render():
    drums = empty(); bass = empty(); pads = empty(); arp = empty()
    guitar = empty(); pluck_tr = empty(); fx = empty()
    for (name, sbar, nbars, prog, dpat, inten, sub_gain, bass_voice) in SECTIONS:
        for b in range(nbars):
            bar = sbar + b
            ch = prog[b % len(prog)]
            # v2 dynamics: verse1 tail thins (sub out, drums thin, riser into
            # chorus — the ref's thin pre-chorus); final chorus opens thin for
            # 2 bars, then slams (ref finchorus bars 80-81 thin, 82-87 slam).
            eff_sub = sub_gain
            eff_dpat = dpat
            k_gain = 0.5 if name == 'verse1' else 1.0  # thin verse: kick sub halved
            if name == 'verse1' and b >= nbars - 4:
                eff_sub = 0.0
                eff_dpat = 'thin'
            if name == 'final-chorus' and b < 2:
                eff_sub = 0.15
            root, voicing = CHORDS[ch]
            t0 = bar_t(bar)
            # pads: whole bar (not in drop — chiptune only there)
            if dpat != 'drop':
                place(pads, pad_chord([mtof(m) for m in voicing], BAR + 0.4,
                                      cutoff=1100 + 900 * inten), t0)
            # chiptune square arp: 16ths in chorus/drop/intro, 8ths in verse
            if dpat in ('chorus', 'drop', 'intro'):
                arp_notes = voicing + [v + 12 for v in voicing] + [voicing[0] + 24]
                for i in range(16):
                    m = arp_notes[i % len(arp_notes)]
                    place(arp, square_arp_note(mtof(m), BEAT * 0.22),
                          t0 + i * BEAT / 4)
            elif dpat in ('verse', 'pre'):
                arp_notes = voicing + [v + 12 for v in voicing]
                for i in range(8):
                    m = arp_notes[i % len(arp_notes)]
                    place(arp, square_arp_note(mtof(m), BEAT * 0.4),
                          t0 + i * BEAT / 2)
            # pluck lead: 8th-note broken chord in verse/pre/ska
            if dpat in ('verse', 'pre', 'ska'):
                for i, m in enumerate(voicing * 2 + [voicing[0] + 12]):
                    place(pluck_tr, pluck(mtof(m), BEAT * 0.45),
                          t0 + i * BEAT / 2)
            # ska-punk guitar riff: offbeat stabs in bridge AND intro/outro (riff returns)
            if name in ('bridge-ska', 'intro', 'outro'):
                power = [root + 12, root + 19, root + 24]  # root, fifth, octave
                for step in (2, 6, 10, 14):
                    place(guitar, ska_guitar([mtof(m) for m in power], 0.16),
                          t0 + step * BEAT / 4)
            # drums + 808
            pat = DRUMS[eff_dpat]
            is_glitch_bar = (name == 'final-chorus' and b == nbars - 1)
            for step in range(16):
                st = t0 + step * BEAT / 4
                if is_glitch_bar and step < 8:
                    continue  # dropout before the stutter slam
                if step in pat['kick']:
                    place(drums, kick() * k_gain, st)
                if step in pat['snare']:
                    place(drums, snare(), st)
                if pat['clap'] and step in (4, 12):
                    place(drums, clap(), st)
                if step in pat['hat']:
                    place(drums, hat(open_=(step % 8 == 6)), st)
                if step in pat['bass']:
                    # v2 low voice: slam sections use a ~55 Hz (A1) 808 pedal
                    # (ref chorus 808s sit 46-59 Hz); verse uses the bass-guitar
                    # pluck (808 out); eff_sub sets the section's sub level.
                    if bass_voice == '808':
                        f808 = 55.0 if name in ('chorus', 'verse2', 'final-chorus') else mtof(root)
                        place(bass, bass808(f808, BEAT * 1.1) * eff_sub, st)
                    elif bass_voice == 'pluck':
                        place(bass, bass_pluck(mtof(root + 12), BEAT * 1.1), st)
            # GLITCH STUTTER: final chorus last bar — same square note chopped 8x
            if is_glitch_bar:
                stut_freq = mtof(voicing[0] + 12)
                for i in range(8):
                    place(arp, square_arp_note(stut_freq, BEAT * 0.22),
                          t0 + i * BEAT / 4)
                place(drums, kick(), t0 + 8 * BEAT / 4)
                place(drums, snare(), t0 + 12 * BEAT / 4)
                place(fx, impact(), t0 + 8 * BEAT / 4)
            # mini-stutter: last beat of verse 1 (no pre-chorus — riser straight into chorus)
            if name == 'verse1' and b == nbars - 1:
                for i in range(4):
                    place(drums, hat(), t0 + 3 * BEAT + i * BEAT / 8)
                place(fx, riser(BAR), t0)
            # riser into the chiptune drop (end of ska) + slam at drop start
            if name == 'bridge-ska' and b == nbars - 1:
                place(fx, riser(BAR), t0)
            if name == 'drop-chiptune' and b == 0:
                place(fx, impact(), t0)
            # riser into choruses, impact at chorus starts
            if name in ('chorus', 'final-chorus') and b == 0:
                place(fx, impact(), t0)
                place(drums, crash(), t0)
            if name == 'verse2' and b == 0:
                place(drums, crash(), t0)
            # sparkles in intro + outro
            if name in ('intro', 'outro'):
                for i, f in enumerate((1568, 2093, 2637)):
                    place(fx, sparkle(f, 0.4), t0 + (i * 0.37))
    # --- reverb sends ---
    pads = add_reverb(pads, 0.22)
    arp = add_reverb(arp, 0.10)
    pluck_tr = add_reverb(pluck_tr, 0.15)
    guitar = add_reverb(guitar, 0.08)
    drums = add_reverb(drums, 0.04)
    fx = add_reverb(fx, 0.10)
    # --- mix (mono groups -> stereo with Haas width) ---
    groups = [(drums, 0.95, 0), (bass, 0.95, 0), (pads, 0.55, 14),
              (arp, 1.50, 11), (pluck_tr, 0.42, 7), (guitar, 0.80, 9),
              (fx, 0.60, 5)]
    L = np.zeros(N); R = np.zeros(N)
    for g, gain, haas in groups:
        L += g * gain
        if haas:
            d = int(haas * SR / 1000.0)
            Rd = np.zeros_like(g); Rd[d:] = g[:-d]
            R += Rd * gain
        else:
            R += g * gain
    mix = np.stack([L, R], axis=1)
    # --- master: saturate + normalize to -1 dBFS peak (loudnorm pass after) ---
    peak = np.max(np.abs(mix)) + 1e-9
    mix = softclip(mix / peak * 0.98, 1.4)
    mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.891  # -1 dBFS
    return mix, {'drums': drums, 'bass808': bass, 'pads': pads, 'arp': arp,
                 'pluck': pluck_tr, 'guitar': guitar, 'fx': fx}

def write_wav(path, stereo, sr=SR):
    import wave
    pcm = np.clip(stereo, -1, 1)
    pcm16 = (pcm * 32767).astype(np.int16)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm16.tobytes())

# ================= MIDI (pure-Python SMF writer, same as build_theme.py) =================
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
    cond.meta(0, 0x51, bytes([0x06, 0x1A, 0x80]))  # 400000 us/q — placeholder, fixed below
    # 170 BPM = 352941 us per quarter
    cond.events = []
    cond.meta(0, 0x51, bytes([0x05, 0x62, 0xAD]))  # 352941 = 0x0562AD
    cond.meta(0, 0x03, 'dream girl (gecs-style hyperpop) — 170 BPM C# minor')
    tracks.append(cond)
    # topline
    v = MidiTrack()
    v.meta(0, 0x03, 'Topline v2 — tenor, mostly F4-F#4 (63-66), peaks A#4 (70)')
    for (bar, beat, dur, midi, label, slots) in TOPLINE:
        t = tick(bar, beat)
        v.note(t, int(dur * TPQ), 0, midi, 100)
        v.meta(t, 0x05, label)
    tracks.append(v)
    # chords
    c = MidiTrack()
    c.meta(0, 0x03, 'Chords / pads')
    for (name, sbar, nbars, prog, dpat, inten, sub_gain, bass_voice) in SECTIONS:
        for b in range(nbars):
            ch = prog[b % len(prog)]
            root, voicing = CHORDS[ch]
            t = tick(sbar + b, 0)
            for m in voicing:
                c.note(t, int(4 * TPQ), 1, m, 70)
    tracks.append(c)
    # bass
    bs = MidiTrack()
    bs.meta(0, 0x03, '808 bass')
    for (name, sbar, nbars, prog, dpat, inten, sub_gain, bass_voice) in SECTIONS:
        pat = DRUMS[dpat]
        for b in range(nbars):
            ch = prog[b % len(prog)]
            root, _ = CHORDS[ch]
            for step in pat['bass']:
                bs.note(tick(sbar + b, step / 4), int(1.1 * TPQ), 2, root, 100)
    tracks.append(bs)
    # drums (GM ch 10)
    d = MidiTrack()
    d.meta(0, 0x03, 'Drums (GM)')
    for (name, sbar, nbars, prog, dpat, inten, sub_gain, bass_voice) in SECTIONS:
        pat = DRUMS[dpat]
        for b in range(nbars):
            for step in pat['kick']:
                d.note(tick(sbar + b, step / 4), int(0.5 * TPQ), 9, 36, 110)
            for step in pat['snare']:
                d.note(tick(sbar + b, step / 4), int(0.5 * TPQ), 9, 38, 100)
            for step in pat['hat']:
                d.note(tick(sbar + b, step / 4), int(0.25 * TPQ), 9, 42, 70)
    tracks.append(d)
    # arp
    a = MidiTrack()
    a.meta(0, 0x03, 'Chiptune square arp')
    for (name, sbar, nbars, prog, dpat, inten, sub_gain, bass_voice) in SECTIONS:
        if dpat not in ('chorus', 'drop', 'intro', 'verse', 'pre'):
            continue
        steps = 16 if dpat in ('chorus', 'drop', 'intro') else 8
        step_beats = 0.25 if steps == 16 else 0.5
        for b in range(nbars):
            ch = prog[b % len(prog)]
            _, voicing = CHORDS[ch]
            notes = voicing + [x + 12 for x in voicing]
            for i in range(steps):
                a.note(tick(sbar + b, i * step_beats), int(0.22 * TPQ), 4,
                       notes[i % len(notes)], 65)
    tracks.append(a)
    # ska guitar
    g = MidiTrack()
    g.meta(0, 0x03, 'Ska-punk guitar stabs (offbeats)')
    for (name, sbar, nbars, prog, dpat, inten, sub_gain, bass_voice) in SECTIONS:
        if name not in ('bridge-ska', 'intro', 'outro'):
            continue
        for b in range(nbars):
            ch = prog[b % len(prog)]
            root, _ = CHORDS[ch]
            for step in (2, 6, 10, 14):
                for m in (root + 12, root + 19, root + 24):
                    g.note(tick(sbar + b, step / 4), int(0.35 * TPQ), 5, m, 80)
    tracks.append(g)
    data = b'MThd' + struct.pack('>IHHH', 6, 1, len(tracks), TPQ)
    for tr in tracks:
        data += tr.render()
    with open(path, 'wb') as f:
        f.write(data)

def write_topline_txt(path):
    lines = []
    lines.append('DREAM GIRL — hyperpop topline v2 (tenor, F4-A#4)')
    lines.append('Key: C# minor | Tempo: 170 BPM | Bar = 1.4118s | Beat = 0.3529s')
    lines.append('Range: F4 (63) to A#4 (70); mostly F4-F#4 (63-66).')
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

def write_retry(fn, desc, tries=240, delay=30):
    """Retry a file write through the flickering quota wall (Errno 122).
    The wall opens periodically; a write that fails now will land on a retry.
    Retries ONLY the write — never re-renders. Raises after `tries` attempts."""
    import time as _time
    last = None
    for i in range(tries):
        try:
            fn()
            if i:
                print(f'  [retry] {desc} landed on attempt {i+1}', flush=True)
            return
        except OSError as e:
            last = e
            print(f'  [retry] {desc} failed (attempt {i+1}/{tries}): {e}; waiting {delay}s...', flush=True)
            _time.sleep(delay)
    raise last

if __name__ == '__main__':
    print('rendering beat...', flush=True)
    mix, groups = render()
    raw = os.path.join(WORK, 'dream-girl-gecs-beat-v2-RAW.wav')
    write_retry(lambda: write_wav(raw, mix), 'beat WAV')
    dur = len(mix) / SR
    print(f'RAW WAV: {raw}  {dur:.2f}s  {os.path.getsize(raw)} bytes', flush=True)
    print(f'peak: {np.max(np.abs(mix)):.3f}  rms: {np.sqrt(np.mean(mix**2)):.4f}', flush=True)
    midi = os.path.join(WORK, 'topline-v2.mid')
    write_retry(lambda: write_midi(midi), 'topline MIDI')
    print(f'MIDI: {midi}  {os.path.getsize(midi)} bytes', flush=True)
    write_retry(lambda: write_topline_txt(os.path.join(WORK, 'topline-v2.txt')), 'topline TXT')
    print(f"topline notes: {len(TOPLINE)}  range {min(n[3] for n in TOPLINE)}-{max(n[3] for n in TOPLINE)}", flush=True)
    h = hashlib.sha256(open(raw, 'rb').read()).hexdigest()
    print(f'RAW sha256: {h}')
    print('DONE')

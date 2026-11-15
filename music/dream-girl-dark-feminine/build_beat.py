#!/usr/bin/env python3
"""
DREAM GIRL — dark feminine seductive high-energy song, Ellisar "NOT ENOUGH" style.
ORIGINAL composition, NOT a copy/remix of the reference or of the Dream Girl theme.
Ab major, 150 BPM, 112 bars ≈ 179.2s (2:59), 44.1kHz stereo WAV.
Structure follows the canonical LYRICS-draft.md map:
intro 8 / verse1 16 / pre-chorus 8 / chorus 16 / verse2 16 / pre-chorus 8
 / chorus 16 / bridge 8 / final chorus 16 (ends on the peak, HARD STOP).

Instruments: clean heavy sub-bass (808-style, round not gritty), four-on-the-floor
dark-pop drums (kick/snare/clap/hats), dark pads, sparse pluck lead, risers/impacts.
Topline: powerful feminine voice — verses C4-Ab4 (60-68), pre-chorus Eb4-Ab4 (63-68),
choruses Ab4-Eb5 (68-75), bridge C4-F4 (60-65).

Method: numpy/scipy synthesis, same proven approach as the sibling gecs beat
(build_beat.py) — synth helpers reused, song data entirely new.
"""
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

def bass_sub(freq, dur=0.4):
    """Dark-pop sub-bass: round, heavy, rings — clean sine + light 2nd harmonic,
    gentle saturation (NOT the hyperpop grit 808)."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = freq * (1.0 + 0.3 * np.exp(-t / 0.03))
    ph = 2 * np.pi * np.cumsum(f) / SR
    sig = np.sin(ph) + 0.15 * np.sin(2 * ph)
    sig = softclip(sig * 1.3, 1.2)
    return sig * np.exp(-t / max(dur * 0.7, 0.10)) * 1.0

# ---------------- melodic voices ----------------
def pad_chord(freqs, dur, cutoff=1000.0, attack=0.5):
    """Dark pad: detuned saws, LOW cutoff, slow attack — warmth, no brightness."""
    n = int(dur * SR)
    sig = np.zeros(n)
    for f in freqs:
        for det in (-8, 0, 8):
            sig += saw(f, n, det) * 0.33
    sig = lp(sig, cutoff)
    e = env_adsr(n, SR, attack, 0.2, 0.75, 0.5)
    return sig * e * 0.30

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

# (name, start_bar, n_bars, prog, drums, intensity) — 0-indexed bars
SECTIONS = [
    ('intro',        0,  8, VERSE_PROG,  'intro',   0.35),
    ('verse1',       8, 16, VERSE_PROG,  'verse',   0.65),
    ('pre1',        24,  8, VERSE_PROG,  'pre',     0.75),
    ('chorus1',     32, 16, CHORUS_PROG, 'chorus',  1.00),
    ('verse2',      48, 16, VERSE_PROG,  'verse',   0.68),
    ('pre2',        64,  8, VERSE_PROG,  'pre',     0.75),
    ('chorus2',     72, 16, CHORUS_PROG, 'chorus',  1.00),
    ('bridge',      88,  8, VERSE_PROG,  'bridge',  0.45),
    ('final-chorus',96, 16, CHORUS_PROG, 'chorus',  1.00),
]

# 16 steps per bar. kick four-on-the-floor in verse/pre/chorus.
DRUMS = {
    'intro':  {'kick': [0, 8],    'snare': [],      'hat': [0, 2, 4, 6, 8, 10, 12, 14], 'clap': False, 'bass': [0, 8]},
    'verse':  {'kick': [0, 4, 8, 12], 'snare': [4, 12], 'hat': [0, 2, 4, 6, 8, 10, 12, 14], 'clap': False, 'bass': [0, 4, 8, 12]},
    'pre':    {'kick': [0, 4, 8, 12], 'snare': [4, 12], 'hat': list(range(16)), 'clap': False, 'bass': [0, 4, 8, 12]},
    'chorus': {'kick': [0, 4, 8, 12], 'snare': [4, 12], 'hat': list(range(16)), 'clap': True,  'bass': [0, 4, 8, 12]},
    'bridge': {'kick': [0, 8],    'snare': [],      'hat': [0, 8], 'clap': False, 'bass': [0]},
}

def bar_t(bar):
    return bar * BAR

def beat_t(bar, beat):
    return bar * BAR + beat * BEAT

# ================= TOPLINE (powerful feminine voice) =================
# Phrase templates: (bar_offset, beat, dur_beats, semitone offset from phrase base)
VERSE_PHRASE = [
    (0, 0, 1, 0), (0, 1, 1, 2), (0, 2, 1, 3), (0, 3, 1, 5),
    (1, 0, 1, 3), (1, 1, 1, 2), (1, 2, 0.5, 0), (1, 2.5, 0.5, 2), (1, 3, 1, 3),
]
VERSE_PHRASE_B = [
    (0, 0, 1, 0), (0, 1, 1, 2), (0, 2, 1, 5), (0, 3, 1, 7),
    (1, 0, 1, 8), (1, 1, 1, 5), (1, 2, 0.5, 3), (1, 2.5, 0.5, 2), (1, 3, 1, 0),
]
PRE_PHRASE = [
    (0, 0, 1, 0), (0, 1, 1, 2), (0, 2, 1, 3), (0, 3, 1, 5),
    (1, 0, 1, 3), (1, 1, 2, 5),
]
CHORUS_PHRASE = [
    (0, 0, 1, 0), (0, 1, 1, 2), (0, 2, 1, 3), (0, 3, 1, 5),
    (1, 0, 1, 7), (1, 1, 1, 5), (1, 2, 0.5, 3), (1, 2.5, 0.5, 2), (1, 3, 1, 0),
]
CHORUS_PHRASE_B = [
    (0, 0, 1, 0), (0, 1, 1, 3), (0, 2, 1, 5), (0, 3, 1, 7),
    (1, 0, 1, 5), (1, 1, 1, 3), (1, 2, 0.5, 2), (1, 2.5, 0.5, 0), (1, 3, 1, 2),
]
BRIDGE_PHRASE = [
    (0, 0, 1, 0), (0, 1, 1, 3), (0, 2, 1, 5), (0, 3, 1, 3),
    (1, 0, 1, 2), (1, 1, 1, 0), (1, 2, 1, 2), (1, 3, 1, 3),
]
FINAL_LINE = [  # "give me more — dream girl", ends on Ab4 (68), hard stop
    (0, 0, 1, 0), (0, 1, 1, 2), (0, 2, 1, 3), (0, 3, 1, 5),
    (1, 0, 1, 7), (1, 1, 1, 5), (1, 2, 1, 3), (1, 3, 1, 0),
]

def build_topline():
    """Returns list of (bar, beat, dur_beats, midi, phrase_label, syllable_slots).
    Bases: verse 60 (C4), pre 63 (Eb4), chorus 68 (Ab4), bridge 60 (C4).
    Chorus peaks Eb5 (75)."""
    notes = []
    def add_phrase(start_bar, base, template, label, slots):
        for (bo, beat, dur, off) in template:
            notes.append((start_bar + bo, beat, dur, base + off, label, slots))
    def add_abs(entries, label, slots):
        for (bar, beat, dur, midi) in entries:
            notes.append((bar, beat, dur, midi, label, slots))
    # Intro vocal tag "dream girl" — bars 7-8 (0-indexed 6-7)
    add_abs([(6, 0, 1, 68), (6, 2, 1, 63), (7, 0, 1, 68), (7, 2, 2, 63)],
            'intro-tag', 4)
    # Verse 1: bars 9-24 (0-indexed 8-23), 8 lines x 2 bars, base C4=60
    for i, sb in enumerate([8, 10, 12, 14, 16, 18, 20, 22]):
        add_phrase(sb, 60, VERSE_PHRASE if i % 2 == 0 else VERSE_PHRASE_B,
                   f'verse1-line{i+1}', 9)
    # Pre-chorus 1: bars 25-32 (0-indexed 24-31), 4 lines, base Eb4=63
    for i, sb in enumerate([24, 26, 28, 30]):
        add_phrase(sb, 63, PRE_PHRASE, f'pre1-line{i+1}', 6)
    # Chorus 1: bars 33-48 (0-indexed 32-47), 8 lines, base Ab4=68
    for i, sb in enumerate([32, 34, 36, 38, 40, 42, 44, 46]):
        add_phrase(sb, 68, CHORUS_PHRASE if i % 2 == 0 else CHORUS_PHRASE_B,
                   f'chorus1-line{i+1}', 9)
    # Verse 2: bars 49-64 (0-indexed 48-63), base 60
    for i, sb in enumerate([48, 50, 52, 54, 56, 58, 60, 62]):
        add_phrase(sb, 60, VERSE_PHRASE if i % 2 == 0 else VERSE_PHRASE_B,
                   f'verse2-line{i+1}', 9)
    # Pre-chorus 2: bars 65-72 (0-indexed 64-71), base 63
    for i, sb in enumerate([64, 66, 68, 70]):
        add_phrase(sb, 63, PRE_PHRASE, f'pre2-line{i+1}', 6)
    # Chorus 2: bars 73-88 (0-indexed 72-87), base 68
    for i, sb in enumerate([72, 74, 76, 78, 80, 82, 84, 86]):
        add_phrase(sb, 68, CHORUS_PHRASE if i % 2 == 0 else CHORUS_PHRASE_B,
                   f'chorus2-line{i+1}', 9)
    # Bridge: bars 89-96 (0-indexed 88-95), 4 lines, base 60
    for i, sb in enumerate([88, 90, 92, 94]):
        add_phrase(sb, 60, BRIDGE_PHRASE, f'bridge-line{i+1}', 8)
    # Final chorus: bars 97-112 (0-indexed 96-111), base 68; last line custom
    for i, sb in enumerate([96, 98, 100, 102, 104, 106, 108]):
        add_phrase(sb, 68, CHORUS_PHRASE if i % 2 == 0 else CHORUS_PHRASE_B,
                   f'final-line{i+1}', 9)
    add_phrase(110, 68, FINAL_LINE, 'final-line8', 9)
    notes.sort(key=lambda n: (n[0], n[1]))
    return notes

TOPLINE = build_topline()

NOTE_NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
def note_name(m):
    return f"{NOTE_NAMES[m % 12]}{m // 12 - 1}"

# ================= RENDER =================
def render():
    drums = empty(); bass = empty(); pads = empty(); pluck_tr = empty(); fx = empty()
    for (name, sbar, nbars, prog, dpat, inten) in SECTIONS:
        pat = DRUMS[dpat]
        for b in range(nbars):
            bar = sbar + b
            ch = prog[b % len(prog)]
            root, voicing = CHORDS[ch]
            t0 = bar_t(bar)
            # pads: whole bar (dark, low cutoff)
            place(pads, pad_chord([mtof(m) for m in voicing], BAR + 0.4,
                                  cutoff=700 + 500 * inten), t0)
            # pluck lead: 8th-note broken chord in chorus/pre only
            if dpat in ('chorus', 'pre'):
                for i, m in enumerate(voicing * 2 + [voicing[0] + 12]):
                    place(pluck_tr, pluck(mtof(m), BEAT * 0.45),
                          t0 + i * BEAT / 2)
            # drums + sub-bass
            intro_quiet = (name == 'intro' and b < 6)
            for step in range(16):
                st = t0 + step * BEAT / 4
                if intro_quiet:
                    if step == 0:
                        place(bass, bass_sub(mtof(root), BEAT * 1.5), st, gain=0.5)
                    continue
                if step in pat['kick']:
                    place(drums, kick(), st)
                if step in pat['snare']:
                    place(drums, snare(), st)
                if pat['clap'] and step in (4, 12):
                    place(drums, clap(), st)
                if step in pat['hat']:
                    place(drums, hat(open_=(step % 8 == 6)), st)
                if step in pat['bass']:
                    place(bass, bass_sub(mtof(root), BEAT * 1.1), st)
            # riser into choruses (last bar of each pre-chorus) + impact at chorus starts
            if name in ('pre1', 'pre2') and b == nbars - 1:
                place(fx, riser(BAR), t0)
            if name in ('chorus1', 'chorus2', 'final-chorus') and b == 0:
                place(fx, impact(), t0)
                place(drums, crash(), t0)
            # riser out of the bridge into the final chorus
            if name == 'bridge' and b == nbars - 1:
                place(fx, riser(BAR), t0)
            # crash at verse 2 start
            if name == 'verse2' and b == 0:
                place(drums, crash(), t0)
    # --- reverb sends ---
    pads = add_reverb(pads, 0.22)
    pluck_tr = add_reverb(pluck_tr, 0.15)
    drums = add_reverb(drums, 0.04)
    fx = add_reverb(fx, 0.10)
    # --- mix (mono groups -> stereo with Haas width) ---
    groups = [(drums, 0.95, 0), (bass, 1.00, 0), (pads, 0.45, 14),
              (pluck_tr, 0.35, 7), (fx, 0.55, 5)]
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
    cond.meta(0, 0x51, bytes([0x06, 0x1A, 0x80]))  # 400000 us/q = 150 BPM
    cond.meta(0, 0x03, 'dream girl (dark feminine) — 150 BPM Ab major')
    tracks.append(cond)
    # topline
    v = MidiTrack()
    v.meta(0, 0x03, 'Topline — powerful feminine voice, verses C4-Ab4 (60-68), choruses Ab4-Eb5 (68-75)')
    for (bar, beat, dur, midi, label, slots) in TOPLINE:
        t = tick(bar, beat)
        v.note(t, int(dur * TPQ), 0, midi, 100)
        v.meta(t, 0x05, label)
    tracks.append(v)
    # chords
    c = MidiTrack()
    c.meta(0, 0x03, 'Chords / pads')
    for (name, sbar, nbars, prog, dpat, inten) in SECTIONS:
        for b in range(nbars):
            ch = prog[b % len(prog)]
            root, voicing = CHORDS[ch]
            t = tick(sbar + b, 0)
            for m in voicing:
                c.note(t, int(4 * TPQ), 1, m, 70)
    tracks.append(c)
    # bass
    bs = MidiTrack()
    bs.meta(0, 0x03, 'Sub-bass')
    for (name, sbar, nbars, prog, dpat, inten) in SECTIONS:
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
    for (name, sbar, nbars, prog, dpat, inten) in SECTIONS:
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
    a.meta(0, 0x03, 'Pluck lead (chorus/pre)')
    for (name, sbar, nbars, prog, dpat, inten) in SECTIONS:
        if dpat not in ('chorus', 'pre'):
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
    lines.append('DREAM GIRL — dark feminine topline (powerful feminine voice)')
    lines.append('Key: Ab major | Tempo: 150 BPM | Bar = 1.6s | Beat = 0.4s')
    lines.append('Range: C4 (60) to Eb5 (75); verses C4-Ab4 (60-68), choruses Ab4-Eb5 (68-75).')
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
    print('rendering beat...', flush=True)
    mix = render()
    raw = os.path.join(WORK, 'dream-girl-dark-feminine-beat-RAW.wav')
    write_wav(raw, mix)
    dur = len(mix) / SR
    print(f'RAW WAV: {raw}  {dur:.2f}s  {os.path.getsize(raw)} bytes', flush=True)
    print(f'peak: {np.max(np.abs(mix)):.3f}  rms: {np.sqrt(np.mean(mix**2)):.4f}', flush=True)
    midi = os.path.join(WORK, 'topline.mid')
    write_midi(midi)
    print(f'MIDI: {midi}  {os.path.getsize(midi)} bytes', flush=True)
    write_topline_txt(os.path.join(WORK, 'topline.txt'))
    print(f"topline notes: {len(TOPLINE)}  range {min(n[3] for n in TOPLINE)}-{max(n[3] for n in TOPLINE)}", flush=True)
    h = hashlib.sha256(open(raw, 'rb').read()).hexdigest()
    print(f'RAW sha256: {h}')
    print('DONE')

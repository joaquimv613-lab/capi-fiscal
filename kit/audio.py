import numpy as np, json, sys, glob, soundfile as sf
SR = 44100
rng = np.random.default_rng(7)
def mtof(m): return 440 * 2 ** ((m - 69) / 12)

def add(buf, t, sig):
    i = int(t * SR)
    if i >= len(buf): return
    n = min(len(sig), len(buf) - i); buf[i:i + n] += sig[:n]

def env(n, a=0.005, d=2.0):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t * d)

def keys(f, dur, d=2.2):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 4) + 0.12 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 6)
    trem = 1 + 0.08 * np.sin(2 * np.pi * 4.5 * t)
    return s * env(n, 0.008, d) * trem

def pluck(f, dur=0.5):
    n = int(dur * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 3 * f * t)) * env(n, 0.002, 9)

def kick():
    n = int(0.22 * SR); t = np.arange(n) / SR
    f = 45 + 80 * np.exp(-t * 30); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * env(n, 0.001, 14)

def hat():
    n = int(0.04 * SR); x = rng.standard_normal(n); x = np.diff(np.concatenate([[0], x]))
    return x * env(n, 0.0005, 90)

def snap():
    n = int(0.15 * SR); x = rng.standard_normal(n)
    x = x - np.convolve(x, np.ones(8) / 8, mode="same")
    return x * env(n, 0.001, 28)

def music(length, bpm=96):
    buf = np.zeros(int((length + 2) * SR))
    beat = 60 / bpm; bar = 4 * beat
    prog = [(36, [60, 64, 67, 71]), (43, [59, 62, 67, 69]), (45, [60, 64, 67, 69]), (41, [57, 60, 64, 65])]
    nb = int(length / bar) + 1
    for b in range(nb):
        bass, ch = prog[b % 4]; t0 = b * bar
        for hit, ln in ((0, 2.2 * beat), (2.5 * beat, 1.4 * beat)):
            for m in ch: add(buf, t0 + hit, 0.11 * keys(mtof(m), ln + 0.6))
        for k in (0, 2):
            add(buf, t0 + k * beat, 0.35 * keys(mtof(bass), beat * 1.6, d=3.5))
            add(buf, t0 + k * beat, 0.55 * kick())
        for k in (1, 3): add(buf, t0 + k * beat, 0.18 * snap())
        for e in range(8):
            add(buf, t0 + e * beat / 2 + beat / 4, 0.05 * hat())
            if b >= 2:
                m = (ch + [x + 12 for x in ch])[(e * 3 + b) % 8] + 12
                add(buf, t0 + e * beat / 2, 0.035 * pluck(mtof(m)))
    buf = buf[:int(length * SR)]
    # filtro passa-baixa simples (clima lo-fi)
    k = np.ones(5) / 5; buf = np.convolve(buf, k, mode="same")
    fi, fo = int(1.0 * SR), int(2.0 * SR)
    buf[:fi] *= np.linspace(0, 1, fi); buf[-fo:] *= np.linspace(1, 0, fo)
    return buf

def sfx(kind):
    if kind == "pop":
        n = int(0.09 * SR); t = np.arange(n) / SR
        f = 900 * np.exp(-t * 18) + 260; ph = 2 * np.pi * np.cumsum(f) / SR
        return 0.5 * np.sin(ph) * env(n, 0.001, 40)
    if kind == "tick":
        n = int(0.03 * SR); t = np.arange(n) / SR
        return 0.18 * np.sin(2 * np.pi * 1800 * t) * env(n, 0.0005, 160)
    if kind == "ding":
        n = int(0.7 * SR); t = np.arange(n) / SR
        s = np.sin(2 * np.pi * 1568 * t) + 0.6 * np.sin(2 * np.pi * 2349 * t) * np.exp(-t * 3) + 0.3 * np.sin(2 * np.pi * 3136 * t) * np.exp(-t * 6)
        return 0.22 * s * env(n, 0.002, 6)
    if kind == "whoosh":
        n = int(0.42 * SR); x = rng.standard_normal(n); y = np.zeros(n); a = 0.0
        for i in range(n):
            k = 0.02 + 0.25 * (i / n); a += k * (x[i] - a); y[i] = a
        e = np.sin(np.pi * np.arange(n) / n) ** 2
        return 0.9 * y * e
    raise ValueError(kind)

def sfx_track(events, length):
    buf = np.zeros(int((length + 1) * SR)); last = {}
    for t, kind in sorted(events):
        if t < 0: continue
        if t - last.get(kind, -9) < 0.12: continue
        last[kind] = t
        add(buf, t, sfx(kind))
    return buf[:int(length * SR)]

def rms(x): return np.sqrt(np.mean(x ** 2) + 1e-12)

def mix(voice_wav, events_glob, out_wav):
    v, sr = sf.read(voice_wav)
    if sr != SR:
        import subprocess
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", voice_wav, "-ar", str(SR), "_v44.wav"], check=True)
        v, _ = sf.read("_v44.wav")
    L = len(v) / SR
    ev = []
    for f in sorted(glob.glob(events_glob)): ev += [tuple(e) for e in json.load(open(f))]
    m = music(L); s = sfx_track(ev, L)
    # ducking: trilha abaixa quando a voz fala
    a = np.abs(v); w = int(0.15 * SR)
    envv = np.convolve(a, np.ones(w) / w, mode="same"); envv = envv / (envv.max() + 1e-9)
    duck = 1 - 0.45 * np.clip(envv * 6, 0, 1)
    vr = rms(v[np.abs(v) > 0.01])
    m = m / rms(m) * vr * 0.16 * duck
    s = s / (np.abs(s).max() + 1e-9) * np.abs(v).max() * 0.35
    out = v + m + s
    out = out / np.abs(out).max() * 0.95
    sf.write(out_wav, out, SR)

if __name__ == "__main__":
    mix(sys.argv[1], sys.argv[2], sys.argv[3])

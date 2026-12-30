"""موسیقی و صدای فیلم‌ها، تماماً ساخته‌شده با numpy (بدون نیاز به مجوز).  python3 score.py meta.json out_dir"""
import json, sys, wave, numpy as np
SR = 44100
f = lambda m: 440 * 2 ** ((m - 69) / 12)
tt = lambda d: np.arange(int(d * SR)) / SR
def flt(x, lo=None, hi=None):
    X = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR)
    if hi: X = X / (1 + (q / hi) ** 4)
    if lo: X = X * (1 - 1 / (1 + (q / lo) ** 4))
    return np.fft.irfft(X, len(x))
def fade(x, a=.004, z=.05):
    x = x.copy(); n, m = int(a * SR), int(z * SR); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m); return x
def felt(m, v=1.):                       # پیانوی نرم
    t = tt(3.6); q = f(m); x = sum(np.sin(2 * np.pi * q * k * (1 + .0004 * k * k) * t + k) * k ** -1.9 * np.exp(-t * (1.0 + .75 * k + q / 900)) for k in range(1, 8))
    return fade(x * v, .009, .3)
def pad(ms, d, rng, warm):
    t = tt(d); x = 0
    for m in ms:
        for e in (-.003, .0, .0031): x = x + np.sin(2 * np.pi * f(m) * (1 + e) * t + rng.random() * 6.3) + (.12 + .2 * warm) * np.sin(4 * np.pi * f(m) * (1 + e) * t + rng.random() * 6.3)
    return x / len(ms) / 3 * np.sin(np.pi * np.linspace(0, 1, len(t))) ** .6
def sfx(k, rng):
    n = lambda d: rng.standard_normal(int(d * SR))
    if k == "chime": t = tt(2.6); return fade(sum(a * np.sin(2 * np.pi * f(m) * t) * np.exp(-t * d) for m, a, d in ((84, .5, 2.2), (91, .3, 3), (96, .16, 4))), .003, .3) * .34, .7
    if k == "warm": t = tt(3.4); return sum(np.sin(2 * np.pi * f(m) * t) for m in (60, 64, 67, 72)) / 4 * np.sin(np.pi * np.linspace(0, 1, len(t))) * .42, .6
    if k == "low": t = tt(2.4); return fade((np.sin(2 * np.pi * f(33) * t) + .5 * np.sin(2 * np.pi * f(40) * t) + .3 * np.sin(2 * np.pi * f(45.4) * t)) * np.exp(-t * 1.5), .05, .3) * .42, .4
    if k == "heart":
        t = tt(.9); b = lambda o, a: a * np.sin(2 * np.pi * (52 * np.maximum(t - o, 0) + 1.1 * (1 - np.exp(-np.maximum(t - o, 0) * 30)))) * np.exp(-np.maximum(t - o, 0) * 15) * (t >= o); return fade(b(0, 1) + b(.24, .7)) * .7, .12
    if k == "thump": t = tt(.8); return fade(np.sin(2 * np.pi * (46 * t + 1.6 * (1 - np.exp(-t * 28)))) * np.exp(-t * 8) + .3 * flt(n(.8), hi=700) * np.exp(-t * 22), .001) * .8, .3
    if k == "knock":
        t = tt(.75); x = np.zeros_like(t)
        for o in (0, .2, .4): u = np.maximum(t - o, 0); x += (np.sin(2 * np.pi * 185 * u) * np.exp(-u * 34) + .5 * np.sin(2 * np.pi * 420 * u) * np.exp(-u * 60)) * (t >= o)
        return fade(x + .1 * 0, .001) * .5, .35
    if k == "step": t = tt(.2); return fade(flt(n(.2), 120, 900) * np.exp(-t * 28), .002) * .55, .2
    if k == "tick": t = tt(.25); return fade(np.sin(2 * np.pi * 880 * t) * np.exp(-t * 38), .001) * .2, .5
    if k == "pop": t = tt(.3); q = rng.choice([392, 440, 523, 587, 659]); return fade(np.sin(2 * np.pi * q * t) * np.exp(-t * 17), .002) * .16, .5
    if k == "whoosh": x = n(1.3); e = np.sin(np.pi * np.linspace(0, 1, len(x))) ** 2; return flt(x, 250, 1400) * e * .3, .4
    if k == "rise": t = tt(2.6); return sum(np.sin(2 * np.pi * f(m) * t) for m in (60, 67, 72, 76)) / 4 * np.linspace(0, 1, len(t)) ** 2 * np.linspace(1, 0, len(t)) ** .4 * .6, .6
    raise KeyError(k)
def score(fid, F):
    if F["music"].get("track"): import tracks; return tracks.make(F["music"]["track"], f"{sys.argv[2]}/{fid}.wav", F["T"])      # قطعهٔ اختصاصی
    T, M = F["T"], F["music"]; N = int(T * SR); rng = np.random.default_rng(sum(map(ord, fid))); dry = np.zeros((2, N + SR * 5)); wet = dry.copy()
    def put(x, t, g=1., pan=0., send=.5):
        i = int(max(t, 0) * SR)
        if i >= N: return
        x = x[:dry.shape[1] - i]; a, b = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
        for c, k in ((0, a), (1, b)): dry[c, i:i + len(x)] += x * g * k; wet[c, i:i + len(x)] += x * g * k * send
    bar, ch = 4.0, M["ch"]
    for i in range(int(T / bar) + 1):
        c = ch[i % 4]; t0 = i * bar; w = 1. if t0 >= M["warm"] - 1 else 0.
        put(flt(pad(c, 6.4, rng, w), hi=1100 + 1500 * w), t0 - 1.2, .5, 0, .5); put(pad([c[0] - 12], 6, rng, 0), t0 - .8, .3, 0, .1)
        pat = [(0, 0), (1, 2), (2, 3), (3, 1)] if not w else [(0, 0), (.5, 1), (1, 2), (1.5, 3), (2, 2), (2.5, 3), (3, 1), (3.5, 2)]
        for b, k in pat: put(felt(c[k] + 12, .7 + .3 * rng.random()), t0 + b + rng.random() * .02, .17 if w else .13, (k - 1.5) * .28, .7)
        if w: put(felt(c[(i + 2) % 4] + 24, .8), t0 + 2, .09, .3, .9)
    d = np.interp(np.arange(N + SR * 5) / SR, *zip(*M["dyn"])); dry *= d; wet *= d
    for t, k in F["cues"]: x, s = sfx(k, rng); put(x, t, 1, rng.uniform(-.2, .2), s)
    ir = lambda: flt(rng.standard_normal(int(2.8 * SR)) * np.exp(-tt(2.8) * 2.6), 200, 4200)
    out = []
    for c in (0, 1): h = ir(); n = 1 << int(np.ceil(np.log2(wet.shape[1] + len(h)))); r = np.fft.irfft(np.fft.rfft(wet[c], n) * np.fft.rfft(h, n), n)[:N]; out.append(dry[c, :N] + r * .022)
    o = np.stack(out, 1); o = np.tanh(o / np.percentile(np.abs(o), 99.7) * .75); o *= .84 / np.abs(o).max(); z = int(1.6 * SR); o[-z:] *= np.linspace(1, 0, z)[:, None] ** 1.4; o[:2000] *= np.linspace(0, 1, 2000)[:, None]
    with wave.open(f"{sys.argv[2]}/{fid}.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o * 32767).astype("<i2").tobytes())
    print(fid, "rms dB", round(20 * np.log10(np.sqrt((o ** 2).mean())), 1))
if __name__ == "__main__":
    for k, v in json.load(open(sys.argv[1]))["films"].items(): score(k, v)

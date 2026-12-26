"""صدای دولایه: موسیقی مینیمال (ساخته‌شده با numpy) + صدای واقعی ضبط‌شده از snd/ .   python3 score.py out_dir [id ...]"""
import json, os, subprocess, sys, wave, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, ".."))
from score import SR, f, tt, flt, fade
def rec(n, rate=1.):                     # یک ضبط واقعی، تک‌کاناله؛ rate سرعت و زیری را با هم عوض می‌کند
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{HERE}/snd/{n}.mp3", "-af", f"aresample={SR},asetrate={int(SR * rate)},aresample={SR}", "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float)
    return x / max(np.abs(x).max(), 1e-6)
def loop(x, N, c=.6):                    # تکرار بدون شنیدن درز
    c = min(int(c * SR), len(x) // 3); o = np.zeros(N + len(x)); i = 0; r = np.sqrt(np.linspace(0, 1, c)); y = x.copy(); y[:c] *= r; y[-c:] *= r[::-1]
    while i < N: o[i:i + len(y)] += y; i += len(y) - c
    return o[:N]
part = lambda m, ks, d: sum(a * np.sin(2 * np.pi * f(m) * k * tt(d) + k) * np.exp(-tt(d) * z) for k, a, z in ks)
# هر سبک ساز، گام، ضرب‌آهنگ و الگوی خودش را دارد
MUSIC = {
    "marimba": dict(note=lambda m: fade(part(m, [(1, 1, 5), (3.93, .34, 14), (9.2, .1, 30)], 1.2), .002), beat=.5, oct=0, pat=[0, None, 2, 1, None, 2, 3, None], ch=[(60, 64, 67, 72), (57, 60, 64, 69), (65, 69, 72, 77), (55, 59, 62, 67)], rev=.35, pad=.10),
    "musicbox": dict(note=lambda m: fade(part(m, [(1, 1, 2.4), (2.01, .3, 4), (5.4, .16, 9)], 2.6), .002, .3), beat=.75, oct=12, pat=[0, 2, 3, 2, 1, 2], ch=[(62, 65, 69, 74), (58, 62, 65, 70), (55, 58, 62, 67), (57, 61, 64, 69)], rev=.9, pad=.16),
    "rhodes": dict(note=lambda m: fade(part(m, [(1, 1, 1.5), (2, .22, 2.4), (14, .06, 16)], 3) * (1 + .22 * np.sin(2 * np.pi * 4.6 * tt(3))), .006, .4), beat=2, oct=0, pat=["all", "all"], ch=[(53, 57, 60, 64), (52, 55, 59, 62), (50, 53, 57, 60), (55, 59, 62, 65)], rev=.5, pad=.05, pulse=True),
    "glass": dict(note=lambda m: fade(part(m, [(1, 1, .9), (2.76, .3, 1.6), (5.4, .12, 3)], 4.5), .02, .8), beat=2.4, oct=12, pat=[0, None, 3, 2], ch=[(57, 64, 71, 76), (53, 60, 67, 72), (50, 57, 64, 69), (52, 59, 64, 71)], rev=1.3, pad=.42),
}
def ambience(k, N, rng):
    if k == "clock": return flt(loop(rec("clock_tick-1"), N, .02), hi=5200) * .26
    if k == "rain": return flt(loop(rec("rain-1"), N), 180, 2600) * .30 + flt(loop(rec("rain-2"), N), 900, 6000) * .05
    if k == "night": return loop(rec("crickets-2"), N) * .19 + flt(loop(rec("crickets-4"), N), hi=3500) * .12
    if k == "paper":                     # خش‌خش آرام و نامنظم کاغذ، در تمام فیلم
        o = np.zeros(N + SR * 3); t = .2
        while t * SR < N: x = rec(f"paper-{rng.integers(1, 6)}", rng.uniform(.75, 1.05)); i = int(t * SR); o[i:i + len(x)] += x * rng.uniform(.12, .27); t += rng.uniform(.5, 1.5)
        return o[:N]
    raise KeyError(f"صدای محیطی «{k}» هنوز ساخته نشده")
def fx(k, rng):                          # هر صدا = چند ضبط پشت‌سرهم: (نام، تأخیر، بلندی، سرعت)
    L = {"jar": [("glass_004", 0, .5, .8), ("porcelain-2", .05, .8, .9)], "cupboard": [("doorOpen_1", 0, 1, .95), ("impactWood_light_000", .75, .7, .8)], "tick": [("impactWood_light_000", 0, .6, 1.3)],
         "pencil-write": [("pencil-1", 0, .7, 1), ("pencil-2", 1.0, .6, 1.08)], "pencil-draw": [("pencil-2", 0, .8, .85), ("pencil-1", .5, .6, .9)],
         "fabric": [("cloth1", 0, .8, .8), ("cloth4", .3, .7, .9)], "scissors": [("scissors-1", 0, .9, .9), ("scissors-3", .38, .8, .95)], "page": [("page_turn-2", 0, .9, .95)],
         "crumple": [(f"paper-{i}", .13 * j, .9, .8 + .05 * j) for j, i in enumerate((1, 3, 2, 5, 4, 3))], "tear": [("page_turn-5", 0, .7, .7)] + [(f"paper-{1 + i % 5}", .07 * i, .8, .7 + .06 * i) for i in range(10)]}[k]
    o = np.zeros(SR * 5)
    for n, d, g, r in L: x = rec(n, r); i = int(d * SR); o[i:i + len(x)] += x[:len(o) - i] * g
    return o
def score(fid, F, P, out):
    T = F["T"]; N = int(T * SR); rng = np.random.default_rng(sum(map(ord, fid))); M = MUSIC[P["music"]]; Z = N + SR * 6; dry = np.zeros((2, Z)); wet = np.zeros((2, Z))
    def put(x, t, g, pan=0., send=.4):
        i = int(max(t, 0) * SR)
        if i >= N: return
        x = x[:Z - i]
        for c, k in ((0, np.cos((pan + 1) * np.pi / 4)), (1, np.sin((pan + 1) * np.pi / 4))): dry[c, i:i + len(x)] += x * g * k; wet[c, i:i + len(x)] += x * g * k * send
    bar = M["beat"] * len(M["pat"])
    for b in range(int(T / bar) + 1):
        c = M["ch"][b % 4]; t0 = .3 + b * bar; warm = t0 > F["swap"]
        t = tt(bar + 2.4); env = np.sin(np.pi * np.linspace(0, 1, len(t))) ** .7
        put(sum(np.sin(2 * np.pi * f(m) * (1 + e) * t) for m in c for e in (-.002, .0023)) / 8 * env, t0 - 1, M["pad"] * (1.35 if warm else 1), 0, .6)
        put(np.sin(2 * np.pi * f(c[0] - 12) * t) * env, t0 - .8, .09, 0, .1)
        for i, k in enumerate(M["pat"]):
            if k is None or (not warm and M["beat"] < 1 and i % 2 and rng.random() < .55): continue      # نیمهٔ اول خلوت‌تر است
            at = t0 + i * M["beat"] + rng.random() * .015
            for j, m in enumerate(c if k == "all" else [c[k]]): put(M["note"](m + M["oct"]), at + j * .025, (.075 if k == "all" else .2) * rng.uniform(.8, 1), (j if k == "all" else k) * .22 - .3, M["rev"])
        if M.get("pulse") and warm:
            for i in range(int(bar / .5)): put(fade(np.sin(2 * np.pi * f(c[0] - 12) * tt(.22)) * np.exp(-tt(.22) * 14), .004), t0 + i * .5, .15 if i % 2 == 0 else .07, 0, .05)
    a = ambience(P["ambience"], N, rng); a *= np.interp(np.arange(N) / SR, [0, .8, F["end"], T - .3], [0, 1, .75, .3]); k = int(.011 * SR); dry[0, :N] += a; dry[1, k:N] += a[:N - k]
    for t, n, g in F["snd"]: put(fx(n, rng), t, g * .34, rng.uniform(-.25, .25), .12)
    o = []
    for c in (0, 1): h = flt(rng.standard_normal(int(2.6 * SR)) * np.exp(-tt(2.6) * 2.8), 200, 4500); n = 1 << int(np.ceil(np.log2(Z + len(h)))); o.append(dry[c, :N] + np.fft.irfft(np.fft.rfft(wet[c], n) * np.fft.rfft(h, n), n)[:N] * .02)
    o = np.stack(o, 1); o = np.tanh(o / np.percentile(np.abs(o), 99.7) * .8); o *= .84 / np.abs(o).max(); z = int(1.4 * SR); o[-z:] *= np.linspace(1, 0, z)[:, None] ** 1.4
    with wave.open(f"{out}/{fid}.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o * 32767).astype("<i2").tobytes())
    print(fid, P["music"], "+", P["ambience"], "| rms", round(20 * np.log10(np.sqrt((o ** 2).mean())), 1), "dB | محیط", round(20 * np.log10(np.sqrt((a ** 2).mean()) / np.sqrt((dry[:, :N] ** 2).mean())), 1), "dB")
if __name__ == "__main__":
    P = json.load(open(f"{HERE}/packages.json")); Fs = json.load(open(f"{HERE}/films.json"))
    for i in sys.argv[2:] or [k for k in Fs if k != "_"]: score(i, Fs[i], P[Fs[i]["style"]], sys.argv[1])

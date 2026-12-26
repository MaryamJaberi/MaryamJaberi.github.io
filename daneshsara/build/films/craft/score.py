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
    "santur": dict(note=lambda m: fade(part(m, [(1, 1, 2.2), (2.003, .55, 3), (3.01, .3, 4.5), (4.03, .16, 7), (7.1, .06, 14)], 2.4) + part(m + .06, [(1, .6, 2.4), (2.003, .3, 3.4)], 2.4), .0015, .3), beat=.4, oct=0, pat=[0, None, 2, 3, 2, 1, None, 2], ch=[(62, 65, 69, 74), (60, 65, 69, 72), (58, 62, 65, 70), (57, 62, 64, 69)], rev=.7, pad=.12),
    "duet": dict(note=lambda m: 0, beat=.3, oct=0, pat=[None] * 8, ch=[(60, 64, 67, 72), (57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67)], rev=.4, pad=.08),      # دو ساز: گردها نرم، چهارگوش‌ها زبر؛ نُت‌ها از روی صندلی‌ها ساخته می‌شوند
    "glass": dict(note=lambda m: fade(part(m, [(1, 1, .9), (2.76, .3, 1.6), (5.4, .12, 3)], 4.5), .02, .8), beat=2.4, oct=12, pat=[0, None, 3, 2], ch=[(57, 64, 71, 76), (53, 60, 67, 72), (50, 57, 64, 69), (52, 59, 64, 71)], rev=1.3, pad=.42),
}
VOICE = {"O": lambda m: fade(part(m, [(1, 1, 5), (2, .12, 9)], .8), .012), "X": lambda m: fade(part(m, [(1, .7, 6), (3, .33, 7), (5, .2, 8), (7, .12, 10)], .6), .003)}
def ambience(k, N, rng):
    if k == "clock": return flt(loop(rec("clock_tick-1"), N, .02), hi=5200) * .26
    if k == "rain": return flt(loop(rec("rain-1"), N), 180, 2600) * .30 + flt(loop(rec("rain-2"), N), 900, 6000) * .05
    if k == "night": return loop(rec("crickets-2"), N) * .19 + flt(loop(rec("crickets-4"), N), hi=3500) * .12
    if k == "plates":                    # همهمهٔ دور بشقاب‌ها
        o = np.zeros(N + SR * 3); t = .3
        while t * SR < N: x = flt(rec(f"impactPlate_light_00{rng.choice((1, 3, 4))}", rng.uniform(.9, 1.5)), hi=5000); i = int(t * SR); o[i:i + len(x)] += x * rng.uniform(.03, .1); t += rng.uniform(.25, 1.1)
        return o[:N]
    if k == "fire": return flt(loop(rec("campfire-1"), N), 90, 7000) * .34
    if k == "paper":                     # خش‌خش آرام و نامنظم کاغذ، در تمام فیلم
        o = np.zeros(N + SR * 3); t = .2
        while t * SR < N: x = rec(f"paper-{rng.integers(1, 6)}", rng.uniform(.75, 1.05)); i = int(t * SR); o[i:i + len(x)] += x * rng.uniform(.12, .27); t += rng.uniform(.5, 1.5)
        return o[:N]
    raise KeyError(f"صدای محیطی «{k}» هنوز ساخته نشده")
def fx(k, rng):                          # هر صدا = چند ضبط پشت‌سرهم: (نام، تأخیر، بلندی، سرعت)
    L = {"plates": [("impactPlate_light_001", 0, .5, 1.1), ("impactPlate_light_004", .22, .4, 1.3), ("porcelain-2", .5, .35, 1)], "chair": [("cloth1", 0, .6, 1), ("footstep_wood_001", 1.2, 1, 1)], "chain": [("chain-1", 0, .8, .8)], "horse": [("horse-1", 0, 1, .95)], "laugh": [("laugh-2", 0, .8, .9), ("laugh-2", .35, .5, .78)], "birds": [("bird-1", 0, .6, 1)], "jar": [("glass_004", 0, .5, .8), ("porcelain-2", .05, .8, .9)], "cupboard": [("doorOpen_1", 0, 1, .95), ("impactWood_light_000", .75, .7, .8)], "tick": [("impactWood_light_000", 0, .6, 1.3)],
         "pencil-write": [("pencil-1", 0, .7, 1), ("pencil-2", 1.0, .6, 1.08)], "pencil-draw": [("pencil-2", 0, .8, .85), ("pencil-1", .5, .6, .9)],
         "fabric": [("cloth1", 0, .8, .8), ("cloth4", .3, .7, .9)], "scissors": [("scissors-1", 0, .9, .9), ("scissors-3", .38, .8, .95)], "page": [("page_turn-2", 0, .9, .95)],
         "crumple": [(f"paper-{i}", .13 * j, .9, .8 + .05 * j) for j, i in enumerate((1, 3, 2, 5, 4, 3))], "tear": [("page_turn-5", 0, .7, .7)] + [(f"paper-{1 + i % 5}", .07 * i, .8, .7 + .06 * i) for i in range(10)]}[k]
    o = np.zeros(SR * 5)
    for n, d, g, r in L: x = rec(n, r); i = int(d * SR); o[i:i + len(x)] += x[:len(o) - i] * g
    return o
def spline(q, u):                        # همان منحنی craft.js، تا صدا و خط روی تصویر یکی باشند
    u = min(max(u, 0), 1) * (len(q) - 1); n = min(int(u), len(q) - 2); v = u - n; g = lambda j: q[min(max(j, 0), len(q) - 1)]
    return [.5 * (2 * B + (D - A) * v + (2 * A - 5 * B + 4 * D - E) * v * v + (3 * B - A - 3 * D + E) * v ** 3) for A, B, D, E in zip(g(n - 1), g(n), g(n + 1), g(n + 2))]
CMAJ = [m for m in range(24, 100) if m % 12 in (0, 2, 4, 5, 7, 9, 11)]
def down(m, k): i = min(range(len(CMAJ)), key=lambda i: abs(CMAJ[i] - m)); return CMAJ[max(i - k, 0)]
PENTA = [62, 65, 67, 69, 74, 77, 79, 81, 86, 89]
sm = lambda x: (lambda c: c * c * (3 - 2 * c))(min(max(x, 0), 1))
def score(fid, F, P, out):
    """صدا را می‌سازد و هر نُت را هم در notes/<id>.json می‌نویسد؛ craft.js از روی همان فهرست تصویر را تکان می‌دهد."""
    T = F["T"]; N = int(T * SR); rng = np.random.default_rng(sum(map(ord, fid))); M = MUSIC[P["music"]]; Z = N + SR * 6; dry = np.zeros((2, Z)); wet = np.zeros((2, Z)); EV = []; S = F.get("syn", {}); sw = F["swap"]
    def put(x, t, g, pan=0., send=.4):
        i = int(max(t, 0) * SR)
        if i >= N: return
        x = x[:Z - i]
        for c, k in ((0, np.cos((pan + 1) * np.pi / 4)), (1, np.sin((pan + 1) * np.pi / 4))): dry[c, i:i + len(x)] += x * g * k; wet[c, i:i + len(x)] += x * g * k * send
    def play(m, t, g, kind="n", pan=None, send=None, **o):      # هر نُت: هم شنیده می‌شود هم دیده. p = زیری (۰ تا ۱)، v = بلندی
        p = min(max((m - 48) / 48, 0), 1); put(M["note"](m), t, g, (p - .5) * .9 if pan is None else pan, M["rev"] if send is None else send)
        if t < T: EV.append({"t": round(t, 3), "k": kind, "p": round(p, 3), "v": round(min(g / .2, 1.2), 2), **o})
    bar = M["beat"] * len(M["pat"]); walking = lambda t: "walk" in S and t < F["end"] - .4
    for b in range(int(T / bar) + 1):
        c = M["ch"][b % 4]; t0 = .3 + b * bar; warm = t0 > sw
        t = tt(bar + 2.4); env = np.sin(np.pi * np.linspace(0, 1, len(t))) ** .7
        put(sum(np.sin(2 * np.pi * f(m) * (1 + e) * t) for m in c for e in (-.002, .0023)) / 8 * env, t0 - 1, M["pad"] * (1.35 if warm else 1), 0, .6)
        put(np.sin(2 * np.pi * f(c[0] - 12) * t) * env, t0 - .8, .09, 0, .1)
        for i, k in enumerate(M["pat"]):
            at = t0 + i * M["beat"]
            if k is None or walking(at): continue
            if k == "all":               # آکورد: پیش از تغییر از بالا به پایین می‌ریزد، پس از آن از پایین به بالا باز می‌شود
                for j, m in enumerate(c if at > sw else c[::-1]): play(m, at + j * (.13 if at > sw else .09), .085, i=j if at > sw else 3 - j)
                continue
            m = c[k]; g = .2 * rng.uniform(.8, 1)
            if "drain" in S and at < sw:
                a, z = S["drain"]; q = min(max((at - a) / (z - a), 0), 1); m = down(m, round(11 * q)); g *= 1 - .45 * q
                if at > z: continue      # نیرو تمام شد: سکوت
            elif not warm and M["beat"] < 1 and i % 2 and rng.random() < .55: continue
            play(m + M["oct"], at + rng.random() * .012, g, i=k)
        if M.get("pulse") and warm:
            for i in range(int(bar / .5)):
                g = .15 if i % 2 == 0 else .07; put(fade(np.sin(2 * np.pi * f(c[0] - 12) * tt(.22)) * np.exp(-tt(.22) * 14), .004), t0 + i * .5, g, 0, .05); EV.append({"t": round(t0 + i * .5, 3), "k": "pulse", "p": 0, "v": round(g / .15, 2)})
    def stitch(t, path, u, loose, g=.2, kind="stitch"):
        x, y = spline(S["paths"][path], u); h = (1560 - y) / 1040; m = PENTA[min(max(round(h * 9), 0), 9)] + 12
        play(m + (rng.uniform(-.42, .42) if loose else 0), t, g, kind, (x - 540) / 540, path=path, u=round(u, 4), loose=round(rng.uniform(-1, 1), 2) if loose else 0)
    for a, z, path, u0, u1, loose in S.get("walk", []):
        t = a
        while t < z: stitch(t, path, u0 + (u1 - u0) * (t - a) / (z - a), loose, rng.uniform(.1, .15) if loose else .19); t += rng.uniform(.42, .95) if loose else .3125
    if "flags" in S:                     # هر تکهٔ کوتاه: پنج کوک مرتب و یک پرچم
        t, u0 = S["flags"][0], 0
        for u1 in S["flags"][1]:
            for i in range(5): stitch(t + i * .22, 1, u0 + (u1 - u0) * (i + .3) / 5.2, 0, .17)
            stitch(t + 1.12, 1, u1, 0, .2, "flag"); play(93, t + 1.24, .07, "mute"); t += 1.7; u0 = u1
    if "seats" in F:                     # هر نُت را یک نفر از سالن می‌زند: ردیف = زیری، ستون = چپ و راست، شکل = جنس صدا
        g = list("".join(F["seats"])); mv = [list(m) for m in F["moves"]]; b = 0; last = [None, None]
        while (t := .6 + b * .3) < T - 1.2:
            while mv and t >= mv[0][0] + .55: _, i, j = mv.pop(0); g[j], g[i] = g[i], "."
            fo = next((q for q in S["focus"] if q[0] <= t < q[1]), None); c = M["ch"][int(max(t - .3, 0) // 2.4) % 4]; k = "OX"[b % 2] if t < sw else "OX"[(b // 8) % 2]      # اول یکی‌درمیان با هم؛ آخر هر گروه جدا
            if fo: ks = [fo[2]] if b % 3 == 0 else []                    # تنها: یک صدا و سکوت
            elif b % 8 in (3, 6): ks = []
            else: C = [i for i in range(56) if g[i] == k and i not in last]; ks = [int(rng.choice(C))]
            for i in ks:
                if fo is None: last = [last[1], i]
                s = g[i]; m = sorted([n + o for n in c for o in (0, 12)])[7 - i // 7]; p = min(max((m - 48) / 48, 0), 1); v = .2 if t < F["end"] else .13
                put(VOICE[s](m), t, v, (i % 7 - 3) / 3.6, .4); EV.append({"t": round(t, 3), "k": "n", "p": round(p, 3), "v": 1, "i": i, "s": s})
            b += 1
        for n, (t, i, j) in enumerate(F["moves"]):                       # سُر خوردن صدا از جای قبلی به جای تازه، بعد نشستن
            d = 1.25 if n < 2 else .55; x = tt(d); u = np.linspace(0, 1, len(x)); hz = 330 * 2 ** (np.interp(u, [0, 1], [(7 - i // 7) / 8, (7 - j // 7) / 8]) + .25 * np.sin(np.pi * u)); put(np.sin(2 * np.pi * np.cumsum(hz) / SR) * np.sin(np.pi * u) ** .6, t, .07, (j % 7 - 3) / 3.6, .5)
            if n > 1: put(rec("footstep_wood_001", 1.2), t + d, .13, (j % 7 - 3) / 3.6, .1)
    for i, t in enumerate(S.get("sprout", [])): play((76, 79, 84)[i], t, .17, "sprout", .3)
    for v in S.get("voices", []):        # هر چیزی که نزدیک‌تر است بلندتر و بیشتر صدا می‌کند
        for part_, (a, z) in enumerate(((5.6, sw - .6), (sw + 1.6, F["end"] - .3))):
            t = a + (0 if v["hot"] else .6); g = v["loud"][part_]; near = g > .1
            while t < z:
                c = M["ch"][int(max(t - .3, 0) // bar) % 4]; pan = (v["at"][part_][0] - 540) / 600
                for j, m in enumerate((c[1], c[1]) if v["hot"] else ((c[2] + 12, c[3] + 12) if near else (c[3] + 12,))): play(m, t + j * (.16 if v["hot"] else .3), g, "voice", pan, .35 if near else 2.2, hot=v["hot"], at=v["at"][part_])
                t += (1.2 if v["hot"] else 2.4) if near else 4.8
    for a, _, q, hot in F.get("lines", []):                         # صدای خط: بلندی خط، زیری صدا
        t = tt(1.6); y = np.array([spline(q, sm(x / 1.5))[1] for x in np.linspace(0, 1.6, 200)]); hz = f(64) * 2 ** ((1250 - np.interp(t, np.linspace(0, 1.6, 200), y)) / 330)
        put(np.sin(2 * np.pi * np.cumsum(hz) / SR + .25 * np.sin(2 * np.pi * 5 * t)) * np.sin(np.pi * np.linspace(0, 1, len(t))) ** .5, a, .075, (q[-1][0] - 540) / 700, 1)
    a = ambience(P["ambience"], N, rng); a *= np.interp(np.arange(N) / SR, [0, .8, F["end"], T - .3], [0, 1, .75, .3]); k = int(.011 * SR); dry[0, :N] += a; dry[1, k:N] += a[:N - k]
    for t, n, g in F["snd"]: put(fx(n, rng), t, g * .34, rng.uniform(-.25, .25), .12); EV.append({"t": t, "k": "fx", "n": n, "p": 0, "v": g})
    o = []
    for c in (0, 1): h = flt(rng.standard_normal(int(2.6 * SR)) * np.exp(-tt(2.6) * 2.8), 200, 4500); n = 1 << int(np.ceil(np.log2(Z + len(h)))); o.append(dry[c, :N] + np.fft.irfft(np.fft.rfft(wet[c], n) * np.fft.rfft(h, n), n)[:N] * .02)
    if "open" in S:                      # فقط سایهٔ صدا (خفه) تا وقتی فقط سایه می‌بینیم؛ با دیدن واقعیت صدا کامل باز می‌شود
        k = np.interp(np.arange(N) / SR, *zip(*S["open"])) ** .7; o = [flt(x, hi=900) * 1.25 * (1 - k) + x * k for x in o]
    o = np.stack(o, 1); o = np.tanh(o / np.percentile(np.abs(o), 99.7) * .8); o *= .84 / np.abs(o).max(); z = int(1.4 * SR); o[-z:] *= np.linspace(1, 0, z)[:, None] ** 1.4
    with wave.open(f"{out}/{fid}.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o * 32767).astype("<i2").tobytes())
    os.makedirs(f"{HERE}/notes", exist_ok=True); EV.sort(key=lambda e: e["t"]); open(f"{HERE}/notes/{fid}.json", "w").write("[\n" + ",\n".join(json.dumps(e) for e in EV) + "\n]\n")
    print(fid, P["music"], "+", P["ambience"], "|", len(EV), "رویداد | rms", round(20 * np.log10(np.sqrt((o ** 2).mean())), 1), "dB")
if __name__ == "__main__":
    P = json.load(open(f"{HERE}/packages.json")); Fs = json.load(open(f"{HERE}/films.json"))
    for i in sys.argv[2:] or [k for k in Fs if k != "_"]: score(i, Fs[i], P[Fs[i]["style"]], sys.argv[1])

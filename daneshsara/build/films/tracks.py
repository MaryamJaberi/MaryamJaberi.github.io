"""آهنگ‌های اختصاصی: هر ویدیو قطعهٔ خودش را دارد و هیچ قطعه‌ای در دو ویدیو تکرار نمی‌شود.
سازها با مدل‌سازی فیزیکی سیم و چکش در همین فایل ساخته می‌شوند؛ هیچ نمونهٔ ضبط‌شده یا موسیقی دیگران در آن نیست.
python3 tracks.py نام خروجی.wav [مدت]"""
import os, sys, wave, numpy as np
SR = 44100
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
tt = lambda d: np.arange(int(d * SR)) / SR
def flt(x, lo=0, hi=0):
    X = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR)
    if hi: X = X / (1 + (q / hi) ** 4)
    if lo: X = X * (1 - 1 / (1 + (q / lo) ** 4))
    return np.fft.irfft(X, len(x))
def fade(x, a=.003, z=.2):
    x = x.copy(); n, m = max(int(a * SR), 1), int(z * SR); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m) ** 1.5; return x
def pluck(m, d=3., bright=.5, damp=1., pos=.28, det=0., seed=0):
    """سیم زخمه‌خورده: هر هارمونیک با میرایی و ناکوکی واقعی سیم؛ pos جای زخمه"""
    f0 = hz(m) * 2 ** (det / 1200); t = tt(d); rng = np.random.default_rng(int(m * 100) + seed); x = np.zeros_like(t); K = min(int(9000 / f0), 34)
    for k in range(1, K + 1):
        a = abs(np.sin(np.pi * k * pos)) / k ** (2.1 - 1.1 * bright)
        x += a * np.sin(2 * np.pi * f0 * k * np.sqrt(1 + 4e-5 * k * k) * t + rng.uniform(0, .6)) * np.exp(-t * damp * (.75 + .16 * k + f0 / 700 + .012 * k * k))
    n = flt(rng.standard_normal(int(.03 * SR)), 300, 3500) * np.exp(-np.arange(int(.03 * SR)) / SR * 180); x[:len(n)] += n * .10
    return fade(x / 1.4, .0025, min(.4, d / 3))
def nylon(m, v=1, d=3.4, seed=0): return pluck(m, d, .28 + .22 * v, .95, .3, 0, seed) * v
def setar(m, v=1, d=2.6, seed=0):        # دو سیم هم‌صدا، زخمه نزدیک خرک
    return (pluck(m, d, .78, 1.15, .13, 0, seed) + .55 * pluck(m, d, .7, 1.25, .15, 5, seed + 1) + .12 * pluck(m + 12, d, .6, 2, .2, 0, seed + 2)) * v * .62
def harp(m, v=1, d=4., seed=0): return pluck(m, d, .22 + .2 * v, .62, .46, 0, seed) * v
def felt(m, v=1, d=4.2):                 # پیانوی نمدی؛ آهسته = تیره‌تر
    q = hz(m); t = tt(d); x = sum(np.sin(2 * np.pi * q * k * (1 + .00035 * k * k) * t + k) * k ** (-2.5 + .7 * v) * (.72 * np.exp(-t * (1.6 + .6 * k + q / 500)) + .28 * np.exp(-t * (.45 + .3 * k))) for k in range(1, 9))
    return fade(x * v, .012, .6)
def box(m, v=1, d=2.8):                  # جعبهٔ موسیقی: تیغهٔ فلزی
    q = hz(m); t = tt(d); x = sum(a * np.sin(2 * np.pi * q * k * t) * np.exp(-t * z) for k, a, z in ((1, 1, 1.9), (2.0, .16, 3), (6.27, .13, 11), (3.01, .06, 5)))
    return fade(x * v * .7, .0015, .5)
def pad(ms, d, warm=.3, seed=0):         # لایهٔ نرم و دور؛ بی‌لرزش تند تا شبیه ویولن مصنوعی نشود
    rng = np.random.default_rng(seed); t = tt(d); x = 0
    for m in ms:
        for e in (-4, 0, 4): p = rng.random(3) * 6.3; f0 = hz(m) * 2 ** (e / 1200); x = x + np.sin(2 * np.pi * f0 * t + p[0]) + warm * .35 * np.sin(4 * np.pi * f0 * t + p[1]) + warm * .1 * np.sin(6 * np.pi * f0 * t + p[2])
    return x / len(ms) / 3 * np.sin(np.pi * np.linspace(0, 1, len(t))) ** .8
class Mix:
    def __init__(s, T, name): s.T = T; s.N = int(T * SR); s.dry = np.zeros((2, s.N + SR * 8)); s.wet = s.dry.copy(); s.rng = np.random.default_rng(sum(map(ord, name)))
    def put(s, x, t, g=1., pan=0., send=.4):
        i = int(max(t, 0) * SR)
        if i >= s.N: return
        x = x[:s.dry.shape[1] - i]
        for c, k in ((0, np.cos((pan + 1) * np.pi / 4)), (1, np.sin((pan + 1) * np.pi / 4))): s.dry[c, i:i + len(x)] += x * g * k; s.wet[c, i:i + len(x)] += x * g * k * send
    def h(s, k=.012): return s.rng.uniform(-k, k)                        # لرزش انسانی زمان
    def out(s, path, room=2.4, wet=.02, end=2.2):
        o = []
        for c in (0, 1): h = flt(s.rng.standard_normal(int(room * SR)) * np.exp(-tt(room) * 6.2 / room), 180, 3800); n = 1 << int(np.ceil(np.log2(s.wet.shape[1] + len(h)))); o.append((s.dry[c] + np.fft.irfft(np.fft.rfft(s.wet[c], n) * np.fft.rfft(h, n), n)[:s.dry.shape[1]] * wet)[:s.N])
        o = np.stack(o, 1); o = o / np.percentile(np.abs(o), 99.8) * .62; o = np.tanh(o * 1.05); r = np.sqrt((o ** 2).mean()); o *= min(.84 / np.abs(o).max(), 10 ** (-19 / 20) / r); z = int(end * SR); o[-z:] *= (np.linspace(1, 0, z) ** 1.6)[:, None]; o[:400] *= np.linspace(0, 1, 400)[:, None]
        with wave.open(path, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o * 32767).astype("<i2").tobytes())
        print(path, "rms", round(20 * np.log10(np.sqrt((o ** 2).mean())), 1), "peak", round(float(np.abs(o).max()), 2))

def quarrel(T):
    """گیتار نایلونی تنها. دعوا: دو صدای بم و زیر که حرف هم را قطع می‌کنند (ر مینور). آشتی: همان دو صدا با هم، ماژور. خانهٔ دوم: فقط یک صدا جواب می‌دهد و هر بار کوتاه‌تر می‌شود."""
    M = Mix(T, "quarrel"); g = lambda t, m, v=.7, p=0: M.put(nylon(m, v, seed=int(t * 100)), t + M.h(), .5, p, .45)
    def phrase(t, low, high, gap=.46):
        for i, m in enumerate(low): g(t + i * gap, m, .6, -.45)
        for i, m in enumerate(high): g(t + (i + .5) * gap, m, .46, .45)
    for t, m in ((.3, 50), (.75, 57), (1.2, 62), (1.65, 65), (2.6, 64), (3.3, 57)): g(t, m, .6)
    phrase(4.5, (50, 53, 52, 50, 49, 50, 45, 45), (69, 70, 69, 67, 65, 64, 65, 61)); g(8.35, 45, .7); g(8.4, 61, .5)
    for i, (b, u) in enumerate(((50, (62, 66, 69)), (55, (62, 67, 71)), (50, (62, 66, 74)))):     # آشتی: ر ماژور
        t = 9.5 + i * 1.6; g(t, b, .7, -.2); [g(t + .4 * (j + 1), m, .6, .2) for j, m in enumerate(u)]
    phrase(14.3, (45, 48, 47, 45, 44, 45, 40, 40), (64, 65, 64, 62, 60, 59, 60, 56)); g(18.2, 40, .7)
    for i, m in enumerate((64, 62, 60, 59)): g(19.4 + i * .55, m, .5, .45)                         # صدای زیر عذر می‌خواهد
    for i, m in enumerate((40, 40, 45)): g(21.8 + i * .6, m, .9, -.45)                             # بم عوض نمی‌شود
    for k, (t, v) in enumerate(((24.4, .5), (25.5, .36), (26.6, .24))): [g(t + i * .3, m, v, .4) for i, m in enumerate((64, 62, 60)[:3 - (k > 1)])]; g(t + .75, 40, .75, -.4)
    for t, ms in ((29.2, (50, 57, 62, 66)), (30.8, (45, 52, 57, 60)), (32.4, (41, 53, 57, 60)), (33.6, (40, 52, 56, 59))): [g(t + j * .16, m, .55, (j - 1.5) * .2) for j, m in enumerate(ms)]
    mel = ((35, 45, 60), (36.6, 41, 57), (38.2, 48, 64), (39.8, 43, 62), (41.2, 48, 60), (42.8, 48, 64))
    for t, b, u in mel: g(t, b, .6, -.2); [g(t + .4 * (j + 1), m, .5, .2) for j, m in enumerate((b + 7, b + 12, u))]
    M.put(pad((57, 60, 64), 8, .2, 1), 34.6, .10, 0, .8); return M, dict(room=1.9)
def pedestal(T):
    """والس جعبهٔ موسیقی. تشویق: هر بار یک پله بالاتر. ترس: کوک شل می‌شود و مینور. دوستت دارم: همان نغمه با پیانوی نرم زیرش."""
    M = Mix(T, "pedestal"); b = .42
    def waltz(t, bars, v=1, slow=1, piano=0):
        for bass, mel in bars:
            q = b * slow; M.put(box(bass, .55 * v), t + M.h(.005), .34, -.25, .5); [M.put(box(bass + k, .3 * v), t + q * (i + 1) + M.h(.005), .3, .1, .5) for i, k in enumerate((7, 12))]
            [M.put(box(m, .8 * v), t + q * i + M.h(.006), .36, .25, .6) for i, m in mel]
            if piano: [M.put(felt(m, .5), t + j * .05, .17 * piano, -.2 + j * .15, .6) for j, m in enumerate((bass - 12, bass - 5, bass, bass + 4))]
            t += 3 * q
        return t
    A = [(60, ((0, 76), (1, 79), (2, 84))), (65, ((0, 81), (1.5, 79), (2, 77))), (60, ((0, 76), (2, 79)))]
    waltz(.4, A); up = [(60 + s, ((0, 76 + s), (1, 79 + s), (2, 84 + s))) for s in (0, 2, 4)] + [(67, ((0, 91),))]; waltz(4.5, up, 1.05)
    waltz(9.6, [(57, ((0, 76), (1.5, 72))), (53, ((0, 72), (1.5, 69)))], .8, 1.15)
    waltz(13.4, [(57, ((0, 71), (1.5, 69))), (50, ((0, 65), (1.5, 64))), (52, ((0, 68),))], .62, 1.3); M.put(pad((45, 52, 57), 6, .1, 2), 13, .13, 0, .6)
    waltz(18.9, A, .85, 1.1, .5); waltz(23.3, [(65, ((0, 81), (1, 79), (2, 77))), (60, ((0, 79), (2, 76))), (55, ((0, 74), (1, 76), (2, 77))), (60, ((0, 76),))], .8, 1.1, 1.)
    waltz(28.9, [(57, ((0, 72), (1, 76), (2, 81))), (65, ((0, 81), (2, 77))), (55, ((0, 74), (1, 79), (2, 83)))], .75, 1.1, .9)
    waltz(33.1, A + [(55, ((0, 74), (1, 77), (2, 79))), (60, ((0, 76), (1, 79), (2, 84)))] , .85, 1.15, 1.); waltz(40.4, [(65, ((0, 81), (1.5, 77))), (60, ((0, 76), (1, 79), (2, 84)))], .6, 1.35, .9)
    return M, dict(room=2.2)
def social_trust(T):
    """سه‌تار تنها در شور (نغمه‌های ربع‌پرده). پردهٔ ۱ یک صدای مردد؛ پردهٔ ۲ فاصله‌ها و سکوت بیشتر؛ پردهٔ ۳ صدای دوم جواب می‌دهد و با هم می‌خوانند."""
    M = Mix(T, "social-trust-iran"); K = 1.5                               # شور ر: ر، می کرون، فا، سل، لا، سی بمل، دو
    D, E, F, G, A, B, C, D2 = 62, 62 + K, 65, 67, 69, 70, 72, 74
    s = lambda t, m, v=.75, p=-.15: M.put(setar(m, v, seed=int(t * 97)), t + M.h(.015), .5, p, .55)
    def riz(t, m, d, v=.5, p=-.15):                                        # ریز: زخمه‌های تند و نرم
        n = int(d / .095); [s(t + i * .095, m, v * (.45 + .55 * np.sin(np.pi * (i + 1) / (n + 1))), p) for i in range(n)]
    drone = lambda t, v=.4: (s(t, D - 12, v, -.1), s(t + .07, A - 12, v * .7, .1))
    for t, m, v in ((.4, A, .8), (1.0, G, .6), (1.35, A, .7), (2.3, G, .65), (2.75, F, .7), (3.2, E, .6), (4.0, D, .8), (5.5, F, .6), (5.9, G, .7), (6.6, F, .55), (6.95, E, .65), (7.4, D, .8)): s(t, m, v)
    drone(.3); drone(4.0, .45); drone(7.4, .4); riz(8.3, D, 1.1, .35)
    for t, m, v in ((10.4, D, .55), (12.0, E, .5), (12.4, D, .5), (14.2, F, .5), (14.7, E, .5), (15.2, D, .55), (17.2, C - 12, .55), (18.0, D, .6)): s(t, m, v)     # جزیره‌های تنها
    drone(10.4, .35); drone(15.2, .3)
    q = .5; ln = ((0, D), (1, F), (2, G), (3, A), (4.5, B), (5, A), (6, G), (7, A), (8, C), (9, B), (10, A), (11, G), (12, A), (13, G), (14, F), (15, E), (16, D))
    for i, m in ln: s(20.2 + i * q, m, .75)
    for i, m in ln[3:]: s(20.2 + (i + .02) * q, m - 12 if i % 2 else m - 7 if m in (A, D2) else m - 12, .5, .5)                                                   # صدای دوم
    for t in (20.2, 22.2, 24.2, 26.2, 28.2): drone(t, .5)
    M.put(pad((50, 57, 62), 10, .15, 3), 20, .13, 0, .7); riz(29.0, D, 1.2, .4); return M, dict(room=2.6)
def inner_critic(T):
    """پیانوی نمدی خیلی کم‌نُت. پردهٔ ۱: نیم‌پردهٔ ناراحت که تکرار می‌شود (صدای منتقد). پردهٔ ۲: سه آکورد برای سه سیستم. پردهٔ ۳: همان نغمه، گرم و باز."""
    M = Mix(T, "inner-critic"); p = lambda t, m, v=.5, pan=0: M.put(felt(m, v), t + M.h(.012), .5, pan, .7)
    for t in (.4, 3.6, 6.8): p(t, 45, .5, -.3); p(t + .1, 52, .35, -.2); p(t + .9, 72, .5, .2); p(t + 1.5, 71, .55, .2); p(t + 2.1, 72, .4, .2)
    p(9.2, 68, .4, .2)
    for t, ms, u in ((10.3, (40, 52, 59, 64), 71), (13.5, (43, 55, 59, 62), 74), (16.7, (41, 53, 57, 64), 72)): [p(t + j * .14, m, .45, (j - 1.5) * .2) for j, m in enumerate(ms)]; p(t + 1.5, u, .5, .25); p(t + 2.3, u - 3 if u != 72 else 69, .4, .25)
    seq = ((20.1, (48, 55, 60, 64), (76, 74, 72)), (22.9, (41, 53, 57, 60), (72, 69, 72)), (25.7, (43, 55, 59, 62), (74, 71, 74)), (28.3, (36, 48, 55, 64), (76, 79)))
    for t, ms, u in seq: [p(t + j * .2, m, .5, (j - 1.5) * .2) for j, m in enumerate(ms)]; [p(t + 1.0 + i * .55, m, .5, .25) for i, m in enumerate(u)]
    M.put(pad((60, 64, 67), 11.5, .15, 4), 19.6, .10, 0, .8); return M, dict(room=3.)
def addiction(T):
    """آرام‌بخش: موج دریا که نفس می‌کشد، لایهٔ نرم و چند نُت کُند گیتار. وسط (وسوسه) موج بالا می‌آید و آخر فرو می‌نشیند."""
    M = Mix(T, "addiction-craving"); t = tt(T + 4); r = M.rng; per = 7.75; ph = np.maximum(0, np.sin(np.pi * ((t / per) % 1))) ** 2.2; swell = np.interp(t, [0, 10, 21, 25, T], [.55, .7, 1, .8, .35])
    for c in (0, 1): n = r.standard_normal(len(t)); w = flt(n, 90, 700) * 2.2 * (.35 + .65 * np.roll(ph, c * 6000)) + flt(n, 900, 5200) * .55 * np.roll(ph, c * 6000 + 9000) ** 1.6; M.dry[c, :len(w)] += w * swell * .085
    ch = ((50, 57, 62, 66, 69), (47, 54, 62, 66, 69), (43, 55, 59, 62, 66), (45, 52, 59, 64, 69))
    for i in range(int(T / 4) + 1):
        c = ch[i % 4]; t0 = .3 + i * 4; M.put(pad(c[1:4], 7.5, .15, i), t0 - 1.4, .26, 0, .8); M.put(pad((c[0],), 6.5, .1, 50 + i), t0 - .9, .16, 0, .3)
        for b, k in ((0, 0), (1, 2), (2, 4), (3, 3)): M.put(nylon(c[k] + (12 if k == 4 and i % 2 else 0), .42, 4, i), t0 + b + M.h(.02), .34, (k - 2) * .18, .8)
    return M, dict(room=3.4, end=3.)
def trauma(T):
    """چنگ آرام. پردهٔ ۱: جمله‌ای که نیمه‌کاره می‌ماند. پردهٔ ۲: همان جمله با یک نُت عوض‌شده، تا جا بیفتد. پردهٔ ۳: جملهٔ کامل."""
    M = Mix(T, "trauma-resilience"); h = lambda t, m, v=.5, p=0: M.put(harp(m, v, seed=int(m)), t + M.h(.014), .5, p, .75)
    def roll(t, ms, v=.45): [h(t + j * .19, m, v, -.35 + j * .16) for j, m in enumerate(ms)]
    roll(.4, (43, 50, 58, 62)); [h(1.7 + i * .62, m, .55, .25) for i, m in enumerate((70, 69, 67))]; roll(4.4, (39, 51, 55, 62)); [h(5.7 + i * .62, m, .5, .25) for i, m in enumerate((67, 65))]; h(8.2, 62, .4, .2)
    roll(10.3, (43, 50, 58, 62)); [h(11.5 + i * .6, m, .5, .25) for i, m in enumerate((70, 69, 66))]; roll(14.0, (46, 53, 58, 65)); [h(15.2 + i * .6, m, .55, .25) for i, m in enumerate((70, 72, 74))]; roll(17.3, (41, 53, 57, 60)); h(18.6, 72, .5, .25); h(19.2, 69, .45, .25)
    for t, ms, u in ((20.2, (46, 53, 58, 62), (74, 72, 70)), (22.8, (51, 55, 58, 63), (70, 72, 74)), (25.4, (41, 53, 57, 60), (77, 74, 72)), (28.0, (34, 46, 53, 62), (70, 74))): roll(t, ms, .5); [h(t + 1.0 + i * .5, m, .55, .25) for i, m in enumerate(u)]
    M.put(pad((46, 53, 58), 11.5, .15, 7), 19.6, .15, 0, .8); M.put(pad((43, 50), 10, .1, 8), .2, .08, 0, .6); return M, dict(room=3.)
def stair_lamp(T):
    """گیتار کوتاه‌زخمه، مثل قدم روی پله. تاریکی: سه قدم بالا می‌رود و می‌ایستد، هیچ‌وقت نمی‌رسد. برگه (ث ۲۸): قدم چهارم. چراغ (ث ۳۲): همان قدم‌ها تا آخر بالا می‌روند و جعبهٔ موسیقی روشنشان می‌کند."""
    M = Mix(T, "stair-lamp"); st = lambda t, m, v=.55, p=0, d=1.5: M.put(nylon(m, v, d, int(t * 50)), t + M.h(.01), .55, p, .55); bx = lambda t, m, v=.4, p=.3: M.put(box(m, v), t + M.h(.01), .3, p, .8)
    dark = ((45, (57, 60, 64)), (41, (57, 60, 65)), (43, (55, 59, 62)), (40, (56, 59, 62)))
    for i in range(7):
        t = .4 + i * 3.9; b, u = dark[i % 4]; st(t, b, .6, -.3, 3.4); [st(t + .65 * (j + 1), m, .5 - .05 * j, -.1 + .2 * j) for j, m in enumerate(u)]
        if i % 2: st(t + 3.0, b + 12, .28, .3)
    M.put(pad((45, 52, 57), 14, .15, 3), 13.5, .09, 0, .6)
    for j, m in enumerate((55, 59, 62, 67)): st(28.0 + j * .85, m, .5 + .05 * j, -.2 + .15 * j, 2.6)
    light = ((48, (55, 60, 64, 67), 76), (43, (55, 59, 62, 67), 74), (45, (57, 60, 64, 69), 72), (41, (53, 57, 60, 65), 69))
    for i in range(5):
        t = 32.3 + i * 3.6; b, u, top = light[i % 4] if i < 4 else (48, (55, 60, 64, 72), 76); st(t, b, .65, -.3, 3.6); [st(t + .5 * (j + 1), m, .5, -.15 + .12 * j, 2.4) for j, m in enumerate(u)]; bx(t + 1.0, top); bx(t + 2.5, top + (3 if i in (1, 3) else -5 if i == 2 else 3), .32, -.2)
    M.put(pad((60, 64, 67), 19, .2, 5), 31.6, .13, 0, .8); st(50.2, 36 + 12, .5, 0, 3); return M, dict(room=2.6, end=2.6)
def fair_cake(T):
    """ماریمبای چوبی و گیتار کوتاه‌زخمه، مثل چیدن بشقاب روی میز. تقسیم (ث ۴٫۸): سه آکورد پُر و یک نُت کوچک تنها. هفتهٔ قبل (ث ۱۳٫۶): سبک و آرام. قرار روشن (ث ۲۴): چهار صدا به نوبت، هر کدام به اندازهٔ خودش. آخر: چهار صدا با هم آرام می‌گیرند."""
    M = Mix(T, "fair-cake")
    def wood(m, v=1, d=1.5): q = hz(m); t = tt(d); return fade((np.sin(2 * np.pi * q * t) * np.exp(-t * (2.6 + q / 260)) + .2 * np.sin(2 * np.pi * q * 3.93 * t) * np.exp(-t * 16) + .05 * np.sin(2 * np.pi * q * 9.5 * t) * np.exp(-t * 40)) * v, .003, .4)
    w = lambda t, m, v=.5, p=0: M.put(wood(m, v), t + M.h(.008), .62, p, .5); n = lambda t, m, v=.5, p=0, d=2.4: M.put(nylon(m, v, d, int(t * 60)), t + M.h(.01), .5, p, .5)
    def unfair(t, ms, small, v=.5):
        for j, p in enumerate((-.5, -.15, .5)): [w(t + j * .55, m, v, p) for m in ms[j]]; n(t + j * .55, ms[j][0] - 12, .5, p)
        w(t + 2.05, small, .26, .15)
    for j, (m, u) in enumerate(((48, (64, 67, 72)), (53, (69, 72, 76)))): n(.4 + j * 2, m, .5, -.2); [w(.4 + j * 2 + .4 * (i + 1), q, .42, -.2 + .2 * i) for i, q in enumerate(u)]   # پختن
    unfair(4.8, ((60, 64, 67), (62, 65, 69), (64, 67, 71)), 72); w(7.9, 72, .2, .15)
    for i in range(7): w(9.2 + i * .55, (69, 68)[i % 2], .24 + .03 * i, .15); (i % 2 or n(9.2 + i * .55, 45, .42 + .03 * i, -.2))          # ناراحتی: دو نُت نزدیک که تکرار می‌شوند
    for t, m, u in ((13.6, 53, (69, 72, 76)), (15.5, 48, (67, 72, 76)), (17.3, 55, (71, 74))): n(t, m, .42, -.2, 3); [w(t + .42 * (i + 1), q, .34, .15 * i) for i, q in enumerate(u)]            # یاد هفتهٔ قبل: سبک
    n(19.2, 48, .5, -.5); w(19.6, 72, .4, -.5); w(20.2, 76, .34, -.4); n(21.4, 45, .5, .5); w(21.8, 72, .4, .5); w(22.4, 68, .34, .4); M.put(pad((45, 52, 57), 6, .15, 2), 18.8, .07, 0, .6)   # همان نُت، دو حال
    size = ((48, (64, 67, 72, 76)), (52, (67, 71, 76)), (53, (69, 72)), (55, (71,)))                                           # سهم به اندازهٔ کار: ۴، ۳، ۲، ۱
    for k, t0 in enumerate((24.0, 29.8)):
        for j, (b, u) in enumerate(size):
            t = t0 + j * 1.25; n(t, b - 3 * k, .55, (-.5, -.2, .2, .5)[j]); [w(t + .14 * (i + 1), m - 3 * k, .42 - .03 * i, (-.5, -.2, .2, .5)[j]) for i, m in enumerate(u)]
    for t, b, u in ((34.9, 53, (69, 72, 76)), (36.5, 55, (71, 74, 79)), (38.1, 52, (67, 71, 76)), (39.8, 48, (67, 72, 76)), (41.8, 53, (69, 72, 77)), (43.8, 48, (64, 67, 72))): n(t, b, .55, -.2, 3); [w(t + .36 * (i + 1), m, .4, -.2 + .2 * i) for i, m in enumerate(u)]
    M.put(pad((60, 64, 67), 13, .2, 4), 34.4, .11, 0, .8); [n(45.2 + .05 * i, m, .42, -.3 + .2 * i, 3) for i, m in enumerate((48, 55, 64, 72))]; return M, dict(room=2.2, end=1.8)
def good_enough(T):
    """سنتور نرم. جمله‌ای که هر بار پیش از نُت آخر قطع می‌شود و از نو شروع می‌کند (نامه‌ای که پاک می‌شود). مهلت (ث ۱۴٫۶): یک نُت که کم‌جان می‌شود. دو فکر (ث ۲۳٫۶): صدای محکم و صدای لرزان. ساعت پنج (ث ۳۴٫۸): همان جمله این بار تا آخر می‌رود."""
    M = Mix(T, "good-enough"); s = lambda t, m, v=.5, p=0, d=3.6: [M.put(pluck(m, d, .42 + .3 * v, .7, .11, c, int(t * 40) + k) * v, t + M.h(.008) + k * .006, .34, p + k * .12, .7) for k, c in enumerate((-3, 4))]
    b = lambda t, m, v=.5: M.put(felt(m, v), t, .5, -.2, .5); mel = (62, 65, 69, 67, 65, 64)
    b(.4, 41, .5); [s(.5 + .55 * i, m, .5, -.2 + .1 * i) for i, m in enumerate((65, 69, 72, 69, 65))]                          # نامه آماده است
    b(4.9, 38, .5); [s(5.0 + .42 * i, m, .46, -.1) for i, m in enumerate(mel[:5])]; [s(7.4 + .17 * i, (70, 69)[i % 2], .15 + .02 * (i % 4), .4, 1.2) for i in range(10)]   # فکر: ریز لرزان
    for t0, n, v in ((9.7, 5, .48), (12.0, 4, .44), (13.6, 2, .38)): b(t0, 38, .5); [s(t0 + .4 * i, m, v, -.2 + .1 * i, 1.6 if i == n - 1 else 3) for i, m in enumerate(mel[:n])]
    for i in range(4): s(14.6 + i * 1.0, 69, .42 - .07 * i, .1, 2.4)                                                           # مهلت می‌رود
    b(14.6, 34, .5); b(16.6, 33, .45); b(18.8, 38, .5); [s(19.0 + .7 * i, m, .42, -.1 + .08 * i) for i, m in enumerate((65, 64, 62, 57, 61))]; M.put(pad((46, 53, 57), 8, .15, 2), 14.4, .08, 0, .6)
    b(23.6, 41, .6); [s(23.7 + .5 * i, m, .54, -.5) for i, m in enumerate((65, 69, 72, 77))]                                   # خوب باشد: محکم، سمت چپ
    [s(26.6 + .17 * i, (70, 69)[i % 2], .16 + .02 * (i % 4), .5, 1.2) for i in range(12)]; b(26.6, 34, .5)                     # بی‌غلط باشد: لرزان، سمت راست
    for i in range(8): s(29.6 + i * .6, (65, 72, 69, 72, 67, 72, 69, 74)[i], .4, -.3 + .08 * i, 2.4)                          # تیک‌تاک ساعت
    b(29.6, 41, .6); b(32.0, 36, .55)
    for i, m in enumerate(mel + (62,)): s(34.8 + .62 * i, m, .54, -.2 + .07 * i)                                               # همان جمله، این بار تا آخر
    b(34.8, 38, .6); b(37.2, 45, .55)
    for t, m in zip((39.8, 40.4, 41.0, 41.6, 42.3, 43.0, 43.8), (65, 69, 72, 74, 72, 69, 65)): s(t, m, .5, .1)
    b(39.8, 41, .6); b(42.3, 36, .55)
    for i, m in enumerate((62, 65, 69, 67, 65, 64, 62)): s(44.9 + .7 * i, m, .42 - .02 * i, -.15 + .05 * i, 4)
    for t, m in ((44.9, 38), (47.0, 34), (48.4, 45), (49.2, 38)): b(t, m, .5)
    s(49.4, 69, .26, .3, 3); M.put(pad((50, 57, 62), 13, .2, 4), 39.4, .10, 0, .8); return M, dict(room=2.8, end=2.0)
def handclap(seed, g=1.):
    r = np.random.default_rng(seed); n = int(.16 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for d, k in ((0, .6), (.009, .5), (.019, 1)): i = int(d * SR); x[i:] += flt(r.standard_normal(n), 700 + r.uniform(0, 300), 2600)[:n - i] * np.exp(-t[:n - i] * (45 if k == 1 else 160)) * k
    return fade(x * 1.6 * g, .001, .03)
def clap(T):
    """کف زدن واقعی قصه: ث ۱۳ یک نفر، ث ۱۷ دو و سه نفر، ث ۲۱ همهٔ سالن. بار دوم (ث ۲۹) یک نفر، تنها، و خاموش. زیرش گیتار آرام."""
    M = Mix(T, "clap"); r = M.rng; st = lambda t, m, v=.5, p=0, d=2.4: M.put(nylon(m, v, d, int(t * 40)), t + M.h(.01), .5, p, .6)
    def hands(a, b, who, g=.3, slow=0):
        for w in who:
            t = a + r.uniform(0, .12); per = .46 + r.uniform(-.05, .05); pan = r.uniform(-.8, .8) if w else -.2
            while t < b: M.put(handclap(w * 97 + int(t * 9)), t, g * r.uniform(.75, 1), pan, .5); t += per * (1 + r.uniform(-.06, .06)); per *= 1 + slow
    def arp(t, b, u, v=.45): st(t, b, .55, -.3, 3.2); [st(t + .5 * (j + 1), m, v, -.1 + .14 * j) for j, m in enumerate(u)]
    for t, b, u in ((.3, 50, (57, 62, 64)), (4.4, 47, (54, 59, 62)), (8.9, 43, (55, 59, 62)), (24.6, 50, (57, 62, 64)), (33.7, 47, (54, 59, 62)), (37.8, 43, (55, 59, 66)), (40.2, 45, (57, 61, 64))): arp(t, b, u)
    hands(13.5, 21, (0,), .34); hands(16.9, 21, (1,), .3); hands(19.0, 21, (2,), .3); hands(21.1, 24.2, range(26), .13)
    for t, b, u in ((13.4, 50, (57, 62, 66)), (16.7, 43, (55, 59, 62)), (18.8, 45, (57, 61, 64)), (21.2, 50, (57, 62, 66, 69, 74))): arp(t, b, u, .55)
    M.put(pad((50, 57, 62, 66), 4.5, .25, 2), 20.6, .2, 0, .7); hands(29.5, 32.6, (0,), .32, .17)
    for t, b, u in ((42.6, 50, (57, 62, 66)), (44.9, 43, (55, 59, 62)), (47.6, 45, (57, 61, 64)), (49.7, 50, (57, 62, 66, 69)), (52.6, 50, (57, 62, 66))): arp(t, b, u, .5)
    hands(43.0, 47.2, (0,), .2); hands(45.0, 47.2, (1,), .18); M.put(pad((50, 57, 62), 13, .15, 4), 42, .1, 0, .7); return M, dict(room=2.2, end=2.4)
def weak_ties(T):
    """گیتار نایلونی: یک چرخهٔ پنج‌نتی که مدام دور خودش می‌گردد (دوست‌های نزدیک، ث ۰ تا ۱۵). ث ۱۵ یک ساز تازه (جعبهٔ موسیقی) با نغمه‌ای دیگر می‌رسد. ث ۳۰ دو نغمه روی یک پل به هم می‌رسند و با هم می‌روند."""
    M = Mix(T, "weak-ties"); a = lambda t, m, v=.5, p=-.3: M.put(nylon(m, v, 2.6, int(t * 40)), t + M.h(.012), .5, p, .5); b = lambda t, m, v=.5, p=.35: M.put(box(m, v, 2.6), t + M.h(.012), .42, p, .7); lo = lambda t, m, v=.5: M.put(nylon(m, v, 3.4, int(t)), t + M.h(.01), .5, 0, .5)
    ring = (64, 67, 69, 67, 62)
    for i in range(5): t = .3 + i * 2.95; lo(t, (45, 45, 41, 45, 41)[i], .5); [a(t + .1 + j * .5, m, .48 - .03 * i) for j, m in enumerate(ring)]
    lo(15.2, 48, .6); [b(15.4 + i * .42, m, .5) for i, m in enumerate((72, 76, 79, 84, 79, 76))]; lo(18.0, 43, .5); [b(18.2 + i * .42, m, .46) for i, m in enumerate((74, 79, 83, 79))]
    lo(20.4, 48, .55); [b(20.6 + i * .5, m, .5) for i, m in enumerate((76, 79, 81, 79, 76))]; lo(23.0, 53, .5); [b(23.2 + i * .5, m, .44) for i, m in enumerate((77, 81, 84))]
    lo(25.4, 45, .5); [a(25.5 + j * .5, m, .4) for j, m in enumerate(ring)]; lo(28.0, 48, .45); [b(28.1 + j * .5, m, .4) for j, m in enumerate((79, 76, 72, 76))]
    for i, (n, x, y) in enumerate(((48, ring, (76, 79, 84, 79)), (53, (65, 69, 72, 69, 65), (77, 81, 84, 81)), (43, (62, 67, 71, 67, 62), (74, 79, 83, 79)), (48, (64, 67, 72, 67, 64), (76, 79, 84, 88)))):
        t = 30.5 + i * 2.65; lo(t, n, .6); [a(t + .05 + j * .5, m, .5) for j, m in enumerate(x)]; [b(t + .3 + j * .5, m, .42) for j, m in enumerate(y)]
    for t, n, x in ((41.2, 53, (65, 69, 72, 77)), (43.4, 43, (62, 67, 71, 74)), (45.5, 48, (60, 64, 67, 72))): lo(t, n, .5); [a(t + .1 + j * .45, m, .42) for j, m in enumerate(x)]
    b(46.4, 84, .3); M.put(pad((60, 64, 67), 17, .2, 3), 30.4, .10, 0, .7); return M, dict(room=2.2, end=2.0)
def if_then(T):
    """پیانوی نمدی و چنگ، گام پنج‌نتی. جملهٔ «فردا» سه بار شروع می‌شود و هر بار یک نُت زودتر می‌ماند (ث ۰، ۵، ۱۰). ث ۲۰ جمله عوض می‌شود: سؤال و جواب کامل. ث ۲۵٫۶ ریختن چای: چنگ پایین‌رونده؛ ث ۳۰ دو نُت زنگ، و بعد خنده."""
    M = Mix(T, "if-then"); f = lambda t, m, v=.5, p=-.1: M.put(felt(m, v), t + M.h(.01), .5, p, .5); h = lambda t, m, v=.5, p=.25: M.put(harp(m, v, 3.6, int(t * 40)), t + M.h(.01), .5, p, .7)
    q = (62, 64, 67, 69, 71)
    for t, k, n in ((.4, 5, 43), (5.0, 4, 40), (10.0, 3, 45)): f(t, n, .5); f(t + 1.9, n + 7, .32); [h(t + .3 + i * .55, m, .5 - .05 * (5 - k)) for i, m in enumerate(q[:k])]
    [f(6.9 + i * .3, m, .26, .4) for i, m in enumerate((74, 71, 74, 71, 76, 71))]
    for i in range(5): f(14.6 + i * 1.0, (71, 69)[i % 2], .34 - .03 * i, .1)
    f(14.6, 36, .45); f(17.0, 38, .45)
    f(19.8, 43, .6); [h(20.0 + i * .5, m, .55, -.3) for i, m in enumerate((62, 67, 71))]; f(22.4, 48, .55); [h(22.6 + i * .5, m, .55, .35) for i, m in enumerate((72, 71, 69, 67))]
    f(25.7, 45, .5); [h(25.9 + i * .16, m, .34, -.4 + i * .04) for i, m in enumerate((88, 86, 83, 81, 79, 76, 74, 71, 69, 67, 64, 62))]; [h(28.3 + i * .3, m, .5, .3) for i, m in enumerate((79, 83, 79, 83))]
    f(30.4, 43, .6); [h(30.5 + i * .28, m, .5, .3) for i, m in enumerate((79, 83, 79, 83))]; [h(32.1 + i * .4, m, .52, -.2) for i, m in enumerate((74, 76, 79, 83, 81, 79))]; f(32.8, 48, .55)
    f(35.5, 50, .55); [h(35.7 + i * .5, m, .5, -.3) for i, m in enumerate((62, 66, 69))]; f(38.0, 43, .55); [h(38.2 + i * .5, m, .5, .3) for i, m in enumerate((71, 69, 67))]
    for t, n, x in ((40.7, 48, (64, 67, 72)), (42.9, 50, (62, 69, 74)), (45.0, 43, (62, 67, 71, 79))): f(t, n, .5); [h(t + .15 + i * .5, m, .4, -.1 + .1 * i) for i, m in enumerate(x)]
    M.put(pad((55, 62, 67), 18, .15, 5), 29.8, .10, 0, .8); return M, dict(room=2.6, end=2.0)
def ladder(T):
    """کالیمبای گرم. فردا می‌رود (ث ۳٫۶): نغمه نیمه‌کاره می‌ماند. ده سال می‌ماند (ث ۱۳٫۴): همان نغمه رفت و برگشت دارد؛ یک صدا می‌پرسد، دیگری جواب می‌دهد."""
    M = Mix(T, "ladder"); k = lambda t, m, v=.5, p=0: (M.put(box(m, v, 2.2), t + M.h(.012), .42, p, .6), M.put(harp(m, v * .7, 2.2, int(m)), t, .3, p, .5)); lo = lambda t, m, v=.5: M.put(nylon(m, v, 3.2, int(t)), t + M.h(.01), .5, -.1, .5)
    q, a = (67, 69, 72, 71), (72, 71, 69, 67)
    lo(.3, 48); [k(.5 + i * .42, m, .5, -.35) for i, m in enumerate(q)]; lo(2.1, 52)
    for t, b, ms in ((3.8, 45, (64, 67, 69)), (6.4, 41, (65, 69, 67)), (9.0, 38, (65, 64, 62)), (11.3, 40, (59, 64))): lo(t, b, .55); [k(t + .4 + i * .5, m, .4 - i * .06, -.35) for i, m in enumerate(ms)]
    ch = (48, 53, 43, 48, 45, 53, 43, 48)
    for i in range(8):
        t = 13.5 + i * 4.4; b = ch[i]; s = (0, 5, -5 + 12, 0, -3, 5, 7, 0)[i]; s = s - 12 if s > 5 else s; lo(t, b, .55); lo(t + 1.1, b + 7, .35); lo(t + 2.2, b + 12, .38); lo(t + 3.3, b + 7, .32)
        sc = {48: (67, 69, 72, 76), 53: (65, 69, 72, 77), 43: (67, 71, 74, 71), 45: (64, 69, 72, 76)}[b]; [k(t + .1 + j * .5, m, .48, -.4) for j, m in enumerate(sc[:3])]; [k(t + 2.3 + j * .5, m, .44, .4) for j, m in enumerate((sc[3], sc[2], sc[1]))]
    lo(48.8, 48, .5); [k(49 + i * .3, m, .4, -.2 + i * .15) for i, m in enumerate((60, 64, 67, 72))]; M.put(pad((60, 64, 67), 20, .2, 6), 30, .08, 0, .7); return M, dict(room=2.0, end=2.4)
TRACKS = {"weak-ties": (weak_ties, 48.6), "if-then": (if_then, 48.0), "clap": (clap, 55.5), "ladder": (ladder, 52), "good-enough": (good_enough, 52.2), "fair-cake": (fair_cake, 47.2), "stair-lamp": (stair_lamp, 52.5), "quarrel": (quarrel, 45.4), "pedestal": (pedestal, 44.6), "social-trust-iran": (social_trust, 31), "inner-critic-compassion": (inner_critic, 31), "addiction-craving": (addiction, 31), "trauma-resilience": (trauma, 31)}
def make(name, path, T=None): fn, d = TRACKS[name]; M, o = fn(T or d); M.out(path, **o)
if __name__ == "__main__": make(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else None)

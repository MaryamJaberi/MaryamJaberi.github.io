"""قانون عدم تکرار: دو ویدیوی پشت‌سرهم نباید سبک، پالت، فونت یا صدای یکسان داشته باشند. و آزمون مفهوم: هر ویدیو باید در ../concept.json قبول شده باشد.   python3 check.py"""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); P = json.load(open(f"{H}/packages.json")); F = {k: v for k, v in json.load(open(f"{H}/films.json")).items() if k != "_"}
def lum(h): return sum(w * (c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4) for w, c in zip((.2126, .7152, .0722), (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))))
def contrast(a, b): x, y = sorted((lum(a), lum(b))); return (y + .05) / (x + .05)
def prompt(f): p = P[f["style"]]; return p["prompt"].replace("{scene}", f["scene"]) + " " + P["_tail"].replace("{colors}", ", ".join(dict.fromkeys(p["colors"])))
bad = []
for i, f in F.items():
    p = P[f["style"]]; k = contrast(p["colors"][0], p["colors"][3])
    if len(set(p["colors"])) > 4: bad.append(f"{i}: بیش از ۴ رنگ")
    if k < 4.5: bad.append(f"{i}: کنتراست متن {k:.1f} است؛ دست‌کم ۴٫۵ لازم است")
    if "9:16" not in prompt(f) or "zero text" not in prompt(f): bad.append(f"{i}: پرامپت باید 9:16 و بدون نوشته باشد")
L = list(F.items()); Q = f"{H}/../../../core/cinema/"
prev = [i["slug"] for i in json.load(open(Q + "master-youtube-queue.json"))["items"] if i["id"].startswith("cinema-")]      # ویدیویی که در صف انتشار درست پیش از اولین ویدیوی این پوشه است
if prev and L and json.load(open(f"{Q}episodes/{prev[-1]}.json"))["style"] == P[L[0][1]["style"]]["bible"]: bad.append(f"{prev[-1]} و {L[0][0]}: سبک یکسان است")
for (a, x), (b, y) in zip(L, L[1:]):
    p, q = P[x["style"]], P[y["style"]]
    for n, same in {"سبک": x["style"] == y["style"], "پالت": p["wada"] == q["wada"] or set(p["colors"]) == set(q["colors"]), "فونت تیتر": p["fonts"][0] == q["fonts"][0], "فونت متن": p["fonts"][1] == q["fonts"][1], "موسیقی": p["music"] == q["music"], "صدای محیطی": p["ambience"] == q["ambience"]}.items():
        if same: bad.append(f"{a} و {b}: {n} یکسان است")
C = json.load(open(f"{H}/../concept.json"))
for i in dict.fromkeys([*F, *(k for k in C if k not in ("_", "q"))]):
    c = C.get(i)
    if not c: bad.append(f"{i}: در concept.json ارزیابی نشده"); continue
    if c.get("replaced_by"): continue
    if len(c["s"]) != len(C["q"]) or sum(c["s"]) < 9 or 0 in c["s"] or not c["say"]: bad.append(f"{i}: مفهومش نمی‌رسد (نمره {sum(c['s'])} از ۱۲)؛ جمع دست‌کم ۹ و بدون صفر لازم است")
if __name__ == "__main__":
    if "--prompts" in sys.argv: print("\n\n".join(f"{i}: {prompt(f)}" for i, f in F.items()))
    print("\n".join(bad) or f"درست: {len(F)} ویدیو، هیچ دو تای پشت‌سرهم یکسان نیستند"); sys.exit(bool(bad))

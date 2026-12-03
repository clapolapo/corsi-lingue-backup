"""Usage: python3 validate.py ru|es [first_lesson last_lesson]  -> checks content/<lang>/Lnn.json"""
import json, sys, re, unicodedata, csv, os
S = "/tmp/claude-0/-home-user-jarvis-starter/0c9af1d8-f070-5f00-af7c-645a7d8c7fdb/scratchpad"
lang = sys.argv[1]; a, b = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (1, 40)
master = {}
for r in csv.DictReader(open(f"{S}/work/{lang}_master.tsv", encoding="utf-8"), delimiter="\t"):
    master.setdefault(int(r["lesson"]), []).append(r)
titles = {int(r["lesson"]): r["title_it"] for r in csv.DictReader(open(f"{S}/work/{lang}_lessons.tsv", encoding="utf-8"), delimiter="\t")}
ACC = "́"; VOW = "аоуыэяеёюи"
UNSTRESSED_OK = {"нибудь", "либо", "то", "ка", "таки", "кое"}
def ru_words(t):
    return re.findall(r"[А-Яа-яЁё́]+", unicodedata.normalize("NFD", t).replace("ё", "ё").replace("Ё", "Ё").replace("й", "й").replace("Й", "Й"))
def ru_check(t, where, errs):
    for w in ru_words(t):
        n = sum(1 for c in w.lower() if c in VOW); acc = w.count(ACC)
        if "ё" in w.lower() and acc == 0: continue
        if n >= 2 and acc != 1 and w.lower().replace(ACC, "") not in UNSTRESSED_OK:
            errs.append(f"{where}: stress marks {acc} in '{w}'")
        for m in re.finditer(ACC, w):
            if m.start() == 0 or w[m.start() - 1].lower() not in VOW: errs.append(f"{where}: accent not after vowel in '{w}'")
def nz(x): return isinstance(x, str) and x.strip() != ""
total_err = 0
for n in range(a, b + 1):
    p = f"{S}/content/{lang}/L{n:02d}.json"; errs = []
    if not os.path.exists(p): print(f"L{n:02d}: MISSING"); total_err += 1; continue
    try: d = json.load(open(p, encoding="utf-8"))
    except Exception as e: print(f"L{n:02d}: BAD JSON {e}"); total_err += 1; continue
    if d.get("n") != n: errs.append("n mismatch")
    if d.get("title") != titles[n]: errs.append(f"title should be '{titles[n]}'")
    for k in ["intro", "tip"]:
        if not nz(d.get(k)): errs.append(f"missing {k}")
    ws = d.get("words", [])
    if len(ws) != 50: errs.append(f"{len(ws)} words (need 50)")
    for i, (w, m) in enumerate(zip(ws, master.get(n, []))):
        req = ["w", "it", "pos", "ex", "ex_it"] + (["tr"] if lang == "ru" else [])
        for k in req:
            if not nz(w.get(k)): errs.append(f"word {i+1}: missing {k}")
        base = (unicodedata.normalize("NFC", unicodedata.normalize("NFD", w.get("w", "")).replace(ACC, "")) if lang == "ru" else unicodedata.normalize("NFC", w.get("w", ""))).lower()
        lem = m["lemma"].lower()
        if lang == "es": base = re.sub(r"^(el|la|los|las|un|una) ", "", base) if lem not in ("el", "la") else base
        if lem != base and lem not in base: errs.append(f"word {i+1}: '{w.get('w')}' does not match master lemma '{m['lemma']}'")
        if lang == "ru":
            ru_check(w.get("w", ""), f"word {i+1} w", errs); ru_check(w.get("ex", ""), f"word {i+1} ex", errs)
    g = d.get("grammar", {})
    if not nz(g.get("title")) or not g.get("text"): errs.append("grammar title/text missing")
    for j, e in enumerate(g.get("examples", [])):
        if not (nz(e.get("t")) and nz(e.get("it"))): errs.append(f"grammar example {j+1} incomplete")
        elif lang == "ru": ru_check(e["t"], f"grammar ex {j+1}", errs)
    if len(g.get("examples", [])) < 3: errs.append("grammar needs >=3 examples")
    tb = g.get("table")
    if tb and (not tb.get("head") or any(len(r) != len(tb["head"]) for r in tb.get("rows", []))): errs.append("grammar table rows/head length mismatch")
    dl = d.get("dialogue", {}); lines = dl.get("lines", [])
    if not nz(dl.get("title")) or not (8 <= len(lines) <= 14): errs.append(f"dialogue needs title and 8-14 lines (has {len(lines)})")
    for j, l in enumerate(lines):
        if l.get("s") not in ("A", "B") or not nz(l.get("name")) or not nz(l.get("t")) or not nz(l.get("it")): errs.append(f"dialogue line {j+1} incomplete (s must be A or B)")
        elif lang == "ru": ru_check(l["t"], f"dialogue {j+1}", errs)
    ph = d.get("phrases", [])
    if len(ph) != 6: errs.append(f"{len(ph)} phrases (need 6)")
    for j, e in enumerate(ph):
        if not (nz(e.get("t")) and nz(e.get("it"))): errs.append(f"phrase {j+1} incomplete")
        elif lang == "ru": ru_check(e["t"], f"phrase {j+1}", errs)
    ex = d.get("exercises", [])
    if len(ex) != 8: errs.append(f"{len(ex)} exercises (need 8)")
    for j, e in enumerate(ex):
        if not (nz(e.get("q")) and nz(e.get("a"))): errs.append(f"exercise {j+1} incomplete")
    total_err += len(errs)
    print(f"L{n:02d}: " + ("OK" if not errs else f"{len(errs)} errors"))
    for e in errs[:25]: print("   ", e)
print("TOTAL ERRORS:", total_err)

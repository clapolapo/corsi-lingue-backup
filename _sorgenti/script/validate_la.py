# -*- coding: utf-8 -*-
"""Controllo qualità dei sorgenti Latino.  Uso:  py validate_la.py [primo ultimo]
Verifica _sorgenti/latino/Lnn.json contro lo schema e la mappa la_lessons.tsv."""
import json, sys, os, csv

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(REPO, "_sorgenti", "latino")
a, b = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (1, 40)

titles = {}
with open(os.path.join(HERE, "la_lessons.tsv"), encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        titles[int(r["lesson"])] = r["title_it"]

def nz(x):
    return isinstance(x, str) and x.strip() != ""

total = 0
for n in range(a, b + 1):
    p = os.path.join(SRC, f"L{n:02d}.json")
    errs = []
    if not os.path.exists(p):
        print(f"L{n:02d}: MANCANTE"); total += 1; continue
    try:
        d = json.load(open(p, encoding="utf-8"))
    except Exception as e:
        print(f"L{n:02d}: JSON NON VALIDO {e}"); total += 1; continue
    if d.get("n") != n:
        errs.append("n non combacia")
    if n in titles and d.get("title") != titles[n]:
        errs.append(f"titolo dovrebbe essere '{titles[n]}' (ha '{d.get('title')}')")
    for k in ("intro", "tip"):
        if not nz(d.get(k)):
            errs.append(f"manca {k}")
    ws = d.get("words", [])
    if len(ws) != 50:
        errs.append(f"{len(ws)} parole (servono 50)")
    seen = set()
    for i, w in enumerate(ws):
        for k in ("w", "it", "pos", "ex", "ex_it"):
            if not nz(w.get(k)):
                errs.append(f"parola {i+1}: manca {k}")
        wl = (w.get("w") or "").strip().lower()
        if wl in seen:
            errs.append(f"parola {i+1}: duplicato '{w.get('w')}'")
        seen.add(wl)
    g = d.get("grammar", {})
    if not nz(g.get("title")) or not nz(g.get("text")):
        errs.append("grammatica: manca title/text")
    ex = g.get("examples", [])
    if len(ex) < 3:
        errs.append("grammatica: servono >=3 esempi")
    for j, e in enumerate(ex):
        if not (nz(e.get("t")) and nz(e.get("it"))):
            errs.append(f"grammatica esempio {j+1} incompleto")
    tb = g.get("table")
    if tb:
        if not tb.get("head") or any(len(r) != len(tb["head"]) for r in tb.get("rows", [])):
            errs.append("grammatica tabella: righe/intestazione non combaciano")
    dl = d.get("dialogue", {})
    lines = dl.get("lines", [])
    if not nz(dl.get("title")) or not (8 <= len(lines) <= 14):
        errs.append(f"dialogo: serve titolo e 8-14 righe (ha {len(lines)})")
    for j, l in enumerate(lines):
        if l.get("s") not in ("A", "B") or not nz(l.get("name")) or not nz(l.get("t")) or not nz(l.get("it")):
            errs.append(f"dialogo riga {j+1} incompleta (s deve essere A o B)")
    ph = d.get("phrases", [])
    if len(ph) != 6:
        errs.append(f"{len(ph)} frasi (servono 6)")
    for j, e in enumerate(ph):
        if not (nz(e.get("t")) and nz(e.get("it"))):
            errs.append(f"frase {j+1} incompleta")
    exs = d.get("exercises", [])
    if len(exs) != 8:
        errs.append(f"{len(exs)} esercizi (servono 8)")
    for j, e in enumerate(exs):
        if not (nz(e.get("q")) and nz(e.get("a"))):
            errs.append(f"esercizio {j+1} incompleto")
    total += len(errs)
    print(f"L{n:02d}: " + ("OK" if not errs else f"{len(errs)} ERRORI"))
    for e in errs[:30]:
        print("   -", e)
print("ERRORI TOTALI:", total)
sys.exit(1 if total else 0)

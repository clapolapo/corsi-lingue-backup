import csv, sys, collections, re
S = "/tmp/claude-0/-home-user-jarvis-starter/0c9af1d8-f070-5f00-af7c-645a7d8c7fdb/scratchpad"
for lang in ["ru", "es"]:
    master = [r["lemma"].lower() for r in csv.DictReader(open(f"{S}/work/{lang}_master.tsv", encoding="utf-8"), delimiter="\t")]
    parts = set()
    for m in master:
        for p in re.split(r"[ /]", m): parts.add(p)
    rows = [l.split() for l in open(f"{S}/freq/{lang}_50k.txt", encoding="utf-8")]
    total = sum(int(c) for _, c in rows)
    if lang == "ru":
        import pymorphy3; M = pymorphy3.MorphAnalyzer(); lem = lambda w: {p.normal_form for p in M.parse(w)[:2]}
    else:
        import simplemma; lem = lambda w: {simplemma.lemmatize(w, lang="es")}
    cov = 0
    for w, c in rows:
        L = lem(w) | {w}
        if L & parts: cov += int(c)
    print(lang, f"coverage of all word occurrences in the 50k list: {cov/total:.1%}")

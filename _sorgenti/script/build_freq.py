import sys, collections, re, json
S = "/tmp/claude-0/-home-user-jarvis-starter/0c9af1d8-f070-5f00-af7c-645a7d8c7fdb/scratchpad"
lang = sys.argv[1]
counts = collections.Counter(); forms = collections.defaultdict(list)
rows = [l.split() for l in open(f"{S}/freq/{lang}_50k.txt", encoding="utf-8")]
if lang == "ru":
    import pymorphy3
    m = pymorphy3.MorphAnalyzer()
    bad = {"Name","Surn","Patr","Geox","Orgn","Trad","Abbr","Init"}
    for w, c in rows[:40000]:
        c = int(c)
        if not re.fullmatch(r"[а-яё\-]+", w): continue
        p = m.parse(w)[0]
        if bad & set(str(p.tag).replace(" ", ",").split(",")): continue
        if "UNKN" in p.tag or "LATN" in p.tag: continue
        lem = p.normal_form
        counts[lem] += c
        if len(forms[lem]) < 3: forms[lem].append(w)
else:
    import simplemma
    for w, c in rows[:40000]:
        c = int(c)
        if not re.fullmatch(r"[a-záéíóúñü\-]+", w): continue
        lem = simplemma.lemmatize(w, lang="es")
        counts[lem] += c
        if len(forms[lem]) < 3: forms[lem].append(w)
top = counts.most_common(3200)
with open(f"{S}/work/{lang}_lemmas.tsv", "w", encoding="utf-8") as f:
    f.write("rank\tlemma\tcount\tforms\n")
    for i, (lem, c) in enumerate(top, 1):
        f.write(f"{i}\t{lem}\t{c}\t{','.join(forms[lem])}\n")
print(lang, len(counts), "lemmas; top 30:", [l for l, _ in top[:30]])
print("ranks 1990-2010:", [l for l, _ in top[1989:2010]])

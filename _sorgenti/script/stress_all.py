import json, sys, unicodedata, re, collections
sys.path.insert(0, "."); import ru_tts as r
VD = r.M + "/vits-piper-ru_RU-irina-medium"
def texts(d):
    for w in d["words"]: yield w["w"]; yield w["ex"]
    for x in d["grammar"]["examples"]: yield x["t"]
    for l in d["dialogue"]["lines"]: yield l["t"]
    for x in d["phrases"]: yield x["t"]
    for x in d["exercises"]: yield x["a"]
cache, dis, tot = {}, collections.defaultdict(set), 0
for n in range(1, 41):
    d = json.load(open(f"../content/ru/L{n:02d}.json", encoding="utf-8"))
    for t in texts(d):
        for part in re.findall(r"[А-Яа-яЁё́]+", unicodedata.normalize("NFC", t)):
            idx, nv = r.intended_index(part)
            if nv < 2 or idx is None: continue
            tot += 1; low = part.lower()
            if low not in cache:
                ipa = r.espeak_ipa(low.replace("́", ""), VD).replace(" ", "")
                toks = r.tok_ipa(ipa); vpos = [k for k, t2 in enumerate(toks) if t2 in r.VOW_IPA]
                cur = []
                for vi, k in enumerate(vpos):
                    j = k - 1
                    while j >= 0 and toks[j] not in r.VOW_IPA and toks[j] not in "ˈˌ": j -= 1
                    if j >= 0 and toks[j] == "ˈ": cur.append(vi)
                cache[low] = (len(vpos) == nv and idx not in cur, ipa)
            if cache[low][0]: dis[low].add(n)
print(f"{tot} word tokens; {len(cache)} unique forms; disagreements: {len(dis)} unique forms")
json.dump({k: sorted(v) for k, v in dis.items()}, open("stress_dis.json", "w"), ensure_ascii=False, indent=0)
print(" ".join(sorted(dis)))

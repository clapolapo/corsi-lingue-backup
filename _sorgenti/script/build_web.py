"""python3 build_web.py ru|es -> out/<lang>/web/{index.html,data.json} and out/<lang>/locale/index.html (data inline)"""
import json, sys, os
S = "/tmp/claude-0/-home-user-jarvis-starter/0c9af1d8-f070-5f00-af7c-645a7d8c7fdb/scratchpad"
L = sys.argv[1]
C = {"ru": dict(NAME="Russo", ADJ="russo", PRE="Russo", C1="#1d3b6e", C2="#b3261e", SOFT="#eef2f8", RU="true"),
     "es": dict(NAME="Spagnolo", ADJ="spagnolo", PRE="Spagnolo", C1="#a8321f", C2="#b07d00", SOFT="#fbf3ea", RU="false")}[L]
out = []
for n in range(0, 41):
    d = json.load(open(f"{S}/content/{L}/L{n:02d}.json", encoding="utf-8")); off = json.load(open(f"{S}/out/{L}/audio/offsets_{n:02d}.json"))
    if n == 0:
        rec = {"n": 0, "title": d["title"], "intro": "", "items": [{"label": i["label"], "t": i["t"], "tr": i.get("tr", ""), "it": i["it"]} for i in d["items"]], "off": off}
    else:
        rec = {"n": n, "title": d["title"], "intro": d["intro"],
               "words": [{"w": w["w"], "tr": w.get("tr", ""), "it": w["it"], "note": "" if (w.get("note") or "").strip() in ("—", "-") else w.get("note", ""), "ex": w["ex"], "ex_it": w["ex_it"]} for w in d["words"]],
               "dialogue": {"title": d["dialogue"]["title"], "lines": [{"s": l["s"], "name": l["name"], "t": l["t"], "it": l["it"]} for l in d["dialogue"]["lines"]]},
               "phrases": d["phrases"], "grammar": {"title": d["grammar"]["title"], "examples": d["grammar"]["examples"]}, "off": off}
    out.append(rec)
t = open(f"{S}/work/web_template.html", encoding="utf-8").read()
for k, v in C.items(): t = t.replace(f"__{k}__", v)
os.makedirs(f"{S}/out/{L}/web", exist_ok=True)
open(f"{S}/out/{L}/web/index.html", "w", encoding="utf-8").write(t)
with open(f"{S}/out/{L}/web/data.json", "w", encoding="utf-8") as f:
    f.write("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in out) + "\n]\n")
inline = t.replace("<script>\n{", "<script>window.DATA = " + json.dumps(out, ensure_ascii=False).replace("</", "<\\/") + ";</script>\n<script>\n{", 1)
open(f"{S}/out/{L}/web/locale.html", "w", encoding="utf-8").write(inline)
print("web built", os.path.getsize(f"{S}/out/{L}/web/data.json") // 1024, "KB data")

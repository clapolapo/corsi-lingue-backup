# -*- coding: utf-8 -*-
"""Assembla il corso di Latino (LETTURA) dai sorgenti _sorgenti/latino/L*.json.
Orientato alla lettura: forme di citazione, esempi latino->italiano, niente audio.
L'app mostra: Parole, Dialogo, Frasi utili, Grammatica (testo + tabelle), Esercizi.
Esegui:  py _sorgenti/script/build_latino.py
"""
import json, os, glob

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))                # .../corsi-lingue-backup
TEMPLATE = os.path.join(HERE, "web_template.html")
FOLDER = os.path.join(REPO, "Latino-2000-parole")
SRCDIR = os.path.join(REPO, "_sorgenti", "latino")

# ---------- carica i sorgenti ----------
files = sorted(glob.glob(os.path.join(SRCDIR, "L*.json")))
LESSONS = []
for f in files:
    with open(f, encoding="utf-8") as fh:
        LESSONS.append(json.load(fh))
LESSONS.sort(key=lambda d: d["n"])
assert LESSONS, "nessun sorgente trovato in " + SRCDIR

# ---------- record per l'app ----------
def clean_note(x):
    return "" if (x or "").strip() in ("—", "-") else (x or "")

def rec_for(d):
    if d["n"] == 0:
        return {"n": 0, "title": d["title"], "intro": "",
                "items": [{"label": i["label"], "t": i["t"], "tr": i.get("tr", ""), "it": i["it"]} for i in d["items"]],
                "off": {}}
    g = d.get("grammar", {})
    return {"n": d["n"], "title": d["title"], "intro": d.get("intro", ""),
            "words": [{"w": w["w"], "tr": w.get("tr", ""), "it": w["it"], "note": clean_note(w.get("note")),
                       "ex": w["ex"], "ex_it": w["ex_it"]} for w in d["words"]],
            "dialogue": {"title": d["dialogue"]["title"],
                         "lines": [{"s": l["s"], "name": l["name"], "t": l["t"], "it": l["it"]} for l in d["dialogue"]["lines"]]},
            "phrases": d["phrases"],
            "grammar": {"title": g.get("title", ""), "text": g.get("text", ""), "table": g.get("table"), "examples": g.get("examples", [])},
            "exercises": d.get("exercises", []),
            "tip": d.get("tip", ""),
            "off": {}}

records = [rec_for(d) for d in LESSONS]

# ---------- template ----------
C = dict(NAME="Latino", ADJ="latino", PRE="Latino", C1="#5a2d82", C2="#b08d2e", SOFT="#f3eff8", RU="false")
t = open(TEMPLATE, encoding="utf-8").read()
for k, v in C.items():
    t = t.replace(f"__{k}__", v)

# testo d'interfaccia: corso di LETTURA, nessun audio, nessun libro
t = t.replace("in 2000 parole · audio", "in 2000 parole · lettura")
t = t.replace("Tocca una parola o una frase per ascoltarla", "Corso di lettura · prova «Nascondi italiano» per allenarti")
t = t.replace("Voci sintetiche. ", "")
t = t.replace("Spagnolo di Spagna.", "Latino · corso di lettura. I macron (ā ē ī ō ū) segnano le vocali lunghe.")

# niente audio: disattiva il prefetch dei file mp3 (eviterebbe errori 404 in console)
t = t.replace(
"  if (!blobs[n]) blobs[n] = fetch(url(n)).then(r => { if (!r.ok) throw 0; return r.blob(); }).then(b => (blobs[n] = URL.createObjectURL(b))).catch(() => (blobs[n] = new URL(url(n), location.href).href));",
"  if (!blobs[n]) blobs[n] = null;")

# tab Esercizi in più
t = t.replace(
'[["w","Parole"],["d","Dialogo"],["p","Frasi utili"],["g","Grammatica"]]',
'[["w","Parole"],["d","Dialogo"],["p","Frasi utili"],["g","Grammatica"],["x","Esercizi"]]')

# tip della lezione sotto l'intro
t = t.replace(
'${d.intro ? `<p class="intro">${esc(d.intro)}</p>` : ""}',
'${d.intro ? `<p class="intro">${esc(d.intro)}</p>` : ""}${d.tip ? `<p class="tipbox">✨ ${esc(d.tip)}</p>` : ""}')

# Grammatica = testo + tabelle + esempi;  + render degli Esercizi
OLD_G = '''  else body = `<h3 class="gt">${esc(d.grammar.title)}</h3>` + d.grammar.examples.map((e, i) => lineRow(d, "g" + (i + 1), e.t, e.it, null)).join("") + `<p class="intro">La spiegazione completa è nel libro, lezione ${d.n}.</p>`;'''
NEW_G = r'''  else if (tab === "x") body = (d.exercises||[]).map((e,i)=>`<details class="exq"><summary><b>${i+1}.</b> ${esc(e.q)}</summary><div class="exa">${esc(e.a)}</div></details>`).join("");
  else { const g=d.grammar||{}; let gh=`<h3 class="gt">${esc(g.title||"Grammatica")}</h3>`; if(g.text) gh+=`<div class="gx">`+String(g.text).split("\n\n").map(p=>`<p>${esc(p)}</p>`).join("")+`</div>`; if(g.table&&g.table.head) gh+=`<table class="gtab"><thead><tr>`+g.table.head.map(h=>`<th>${esc(h)}</th>`).join("")+`</tr></thead><tbody>`+(g.table.rows||[]).map(r=>`<tr>`+r.map((c,ci)=>`<td${ci===0?' class="rh"':''}>${esc(c)}</td>`).join("")+`</tr>`).join("")+`</tbody></table>`; if(g.examples&&g.examples.length) gh+=`<h4 class="geh">Esempi</h4>`+g.examples.map((e,i)=>lineRow(d,"g"+(i+1),e.t,e.it,null)).join(""); body=gh; }'''
assert OLD_G in t, "stringa grammar non trovata nel template"
t = t.replace(OLD_G, NEW_G)

# CSS in più (solo Latino)
EXTRA_CSS = (
 ".pb,.full{display:none!important}"
 ".row{grid-template-columns:30px minmax(0,1fr)}"
 ".ex{grid-column:1/3}"
 ".tipbox{background:var(--soft);border-left:3px solid var(--c2);border-radius:8px;padding:8px 12px;margin:2px 0 14px;font-size:14px}"
 ".gx{margin:4px 0 14px}.gx p{margin:0 0 10px}"
 ".gtab{border-collapse:collapse;margin:8px 0 16px;font-size:15px;width:100%;max-width:560px}"
 ".gtab th,.gtab td{border:1px solid var(--line);padding:7px 10px;text-align:left;vertical-align:top}"
 ".gtab th{background:var(--soft);color:var(--ink);font-weight:700}"
 ".gtab td.rh{color:var(--mute);font-weight:700;white-space:nowrap}"
 ".geh{font-size:13px;color:var(--c2);margin:16px 0 6px;text-transform:uppercase;letter-spacing:.05em}"
 ".exq{border-bottom:1px solid var(--line);padding:11px 6px}"
 ".exq summary{cursor:pointer;font-size:16px;list-style:none;line-height:1.45}"
 ".exq summary::-webkit-details-marker{display:none}"
 ".exq summary::before{content:'\\25B8  ';color:var(--c2);font-weight:700}"
 ".exq[open] summary::before{content:'\\25BE  '}"
 ".exa{color:var(--c2);font:italic 15px/1.5 'PT Serif',serif;margin:8px 0 2px;padding-left:18px}"
 ".hideit .line .g{filter:blur(6px);transition:filter .2s}.hideit .line:hover .g{filter:none}"
 "</style>"
)
t = t.replace("</style>", EXTRA_CSS)

data_js = json.dumps(records, ensure_ascii=False).replace("</", "<\\/")
inline = t.replace("<script>\n{", "<script>window.DATA = " + data_js + ";</script>\n<script>\n{", 1)
assert "window.DATA" in inline, "inline fallito"

os.makedirs(FOLDER, exist_ok=True)
with open(os.path.join(FOLDER, "index.html"), "w", encoding="utf-8") as f:
    f.write(inline)
with open(os.path.join(FOLDER, "data.json"), "w", encoding="utf-8") as f:
    f.write("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in records) + "\n]\n")

ns = [d["n"] for d in LESSONS]
nwords = sum(len(d.get("words", [])) for d in LESSONS if d["n"] > 0)
idx = os.path.getsize(os.path.join(FOLDER, "index.html"))
print(f"OK. Lezioni: {ns}  ({len(ns)} file)")
print(f"Parole totali (L1+): {nwords}")
print(f"index.html: {idx//1024} KB")

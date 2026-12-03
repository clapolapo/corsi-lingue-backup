"""python3 build_book.py ru|es [toc.json] -> out/<lang>/book.html"""
import json, sys, html, base64, re, unicodedata, os, csv
S = "/tmp/claude-0/-home-user-jarvis-starter/0c9af1d8-f070-5f00-af7c-645a7d8c7fdb/scratchpad"
sys.path.insert(0, f"{S}/work"); import appendix
L = sys.argv[1]; TOC = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else {}
C = {"ru": dict(name="Russo", adj="russo", pre="Russo", c1="#1d3b6e", c2="#b3261e", soft="#eef2f8", cov="86%", voice="Irina e Dmitri", url="https://claude.ai/artifact/XqqguCUbaYDbeqgG464SXw"),
     "es": dict(name="Spagnolo", adj="spagnolo", pre="Spagnolo", c1="#a8321f", c2="#d99a00", soft="#fbf3ea", cov="87%", voice="Sharvard (voce femminile e maschile, Spagna)", url="https://claude.ai/artifact/SLJLE7EAPoCoUD59N9C393")}[L]
e = lambda t: html.escape(str(t or ""))
def font_css():
    out = []
    for fam, d in [("PT Serif", "fontsource-pt-serif-5.3.0"), ("PT Sans", "fontsource-pt-sans-5.3.0")]:
        css = open(f"{S}/fonts/{d}/index.css").read() + open(f"{S}/fonts/{d}/700.css").read() + open(f"{S}/fonts/{d}/400-italic.css").read() + open(f"{S}/fonts/{d}/700-italic.css").read()
        for block in re.findall(r"@font-face\s*{[^}]*}", css):
            m = re.search(r"url\(\./files/([^)]+\.woff2)\)", block)
            if not m or not re.search(r"-(cyrillic|latin)-\d", m.group(1)) or "cyrillic-ext" in m.group(1) or "latin-ext" in m.group(1): continue
            b64 = base64.b64encode(open(f"{S}/fonts/{d}/files/{m.group(1)}", "rb").read()).decode()
            block = re.sub(r"src:[^;]+;", f"src: url(data:font/woff2;base64,{b64}) format('woff2');", block)
            out.append(block)
    return "\n".join(out)
lessons = [json.load(open(f"{S}/content/{L}/L{n:02d}.json", encoding="utf-8")) for n in range(0, 41)]
def nt(x): return "" if (x or "").strip() in ("—", "-", "–") else x
def pg(key): return TOC.get(key, "")
CSS = """
@page { size: A4; margin: 16mm 15mm 17mm 15mm; @bottom-center { content: counter(page); font: 9pt 'PT Sans', sans-serif; color: #888; } }
@page cover { margin: 0; @bottom-center { content: none; } }
html { font-family: 'PT Serif', serif; font-size: 10pt; line-height: 1.42; color: #1e1e1e; }
body { margin: 0; }
h1, h2, h3, h4, .sans, table { font-family: 'PT Sans', sans-serif; }
.cover { page: cover; height: 297mm; width: 210mm; position: relative; background: C1; color: white; overflow: hidden; }
.cover .band { position: absolute; left: 0; right: 0; top: 168mm; height: 7mm; background: C2; }
.cover .inner { position: absolute; left: 20mm; right: 20mm; top: 52mm; }
.cover .kick { font: 700 12pt 'PT Sans'; letter-spacing: .18em; text-transform: uppercase; opacity: .85; }
.cover h1 { font: 700 46pt/1.05 'PT Sans'; margin: 6mm 0 4mm; }
.cover .sub { font: 400 16pt/1.35 'PT Serif'; opacity: .95; max-width: 150mm; }
.cover .facts { position: absolute; left: 20mm; right: 20mm; top: 190mm; font: 400 12.5pt/1.7 'PT Sans'; }
.cover .facts b { font-size: 20pt; display: inline-block; min-width: 26mm; }
.cover .foot { position: absolute; left: 20mm; bottom: 16mm; font: 400 9.5pt 'PT Sans'; opacity: .75; }
.chapter { break-before: page; }
h2.ch { font: 700 22pt/1.15 'PT Sans'; color: C1; margin: 0 0 5mm; padding-bottom: 2.5mm; border-bottom: 2.5pt solid C2; }
h3 { font: 700 12.5pt 'PT Sans'; color: C1; margin: 6mm 0 2.2mm; break-after: avoid; }
h4 { font: 700 10.5pt 'PT Sans'; margin: 4mm 0 1.5mm; break-after: avoid; }
p { margin: 0 0 2.4mm; }
.lead { font-size: 11pt; }
.toc { width: 100%; border-collapse: collapse; font-size: 10.5pt; }
.toc td { padding: 1.15mm 0; border-bottom: .4pt dotted #bbb; }
.toc td.n { width: 12mm; color: C2; font-weight: 700; }
.toc td.p { text-align: right; width: 14mm; color: #555; }
.toc a { color: inherit; text-decoration: none; }
.lhead { display: flex; align-items: center; gap: 5mm; margin-bottom: 4mm; padding-bottom: 3mm; border-bottom: 2.5pt solid C2; }
.lhead .num { font: 700 34pt/1 'PT Sans'; color: white; background: C1; border-radius: 3mm; min-width: 20mm; height: 20mm; display: flex; align-items: center; justify-content: center; }
.lhead .kick { font: 700 9pt 'PT Sans'; letter-spacing: .14em; text-transform: uppercase; color: C2; }
.lhead h2 { font: 700 21pt/1.12 'PT Sans'; color: C1; margin: 1mm 0 0; }
.meta { display: flex; gap: 4mm; margin: 0 0 3mm; font: 9pt 'PT Sans'; color: #444; }
.pill { background: SOFT; border-radius: 10pt; padding: 1mm 3mm; }
.pill b { color: C1; }
table.vocab { width: 100%; border-collapse: collapse; font-size: 9.2pt; }
table.vocab th { text-align: left; font: 700 8pt 'PT Sans'; text-transform: uppercase; letter-spacing: .06em; color: #666; border-bottom: 1pt solid C1; padding: 1mm 1.5mm; }
table.vocab td { vertical-align: top; padding: 1.3mm 1.5mm; border-bottom: .4pt solid #e2e2e2; }
table.vocab tr { break-inside: avoid; }
table.vocab td.i { color: #999; width: 6mm; font-size: 8pt; padding-top: 1.7mm; }
table.vocab td.w { width: 38mm; }
table.vocab td.w b { font: 700 10.6pt 'PT Sans'; color: #111; }
table.vocab .tr { display: block; color: C2; font: italic 9pt 'PT Serif'; }
table.vocab td.it { width: 40mm; }
table.vocab .note { display: block; color: #777; font-size: 8pt; line-height: 1.25; margin-top: .4mm; }
table.vocab td.ex { font-family: 'PT Serif'; }
table.vocab td.ex .t { display: block; font-style: italic; }
table.vocab td.ex .g { display: block; color: #777; font-size: 8.4pt; }
.box { background: SOFT; border-left: 3pt solid C1; padding: 3mm 4mm; margin: 3mm 0; break-inside: avoid; }
.gram p { margin-bottom: 2mm; }
table.g { border-collapse: collapse; margin: 2mm 0 3mm; font-size: 9pt; break-inside: avoid; }
table.g th { background: C1; color: white; padding: 1.1mm 2.4mm; text-align: left; font-weight: 700; }
table.g td { padding: 1.1mm 2.4mm; border-bottom: .4pt solid #d5d5d5; background: white; }
table.g tr:nth-child(even) td { background: #fafafa; }
.exs { margin: 1.5mm 0 0; padding: 0; list-style: none; }
.exs li { margin: .8mm 0; }
.exs .t { font-style: italic; font-weight: 700; }
.exs .g { color: #666; }
table.dia { width: 100%; border-collapse: collapse; font-size: 9.6pt; }
table.dia td { vertical-align: top; padding: 1.1mm 1.5mm; break-inside: avoid; }
table.dia td.s { width: 17mm; font: 700 8.8pt 'PT Sans'; color: C1; padding-top: 1.4mm; }
table.dia tr.B td.s { color: C2; }
table.dia td.t { width: 48%; font-style: italic; }
table.dia td.it { color: #555; }
table.dia tr { break-inside: avoid; border-bottom: .3pt solid #eee; }
ol.ex { margin: 1mm 0 0 5mm; padding: 0; }
ol.ex li { margin: 1.1mm 0; padding-left: 1mm; }
.tip { margin-top: 5mm; border: 1pt solid C2; border-radius: 2.5mm; padding: 3mm 4mm; break-inside: avoid; }
.tip b { color: C2; font-family: 'PT Sans'; }
table.g.alpha { break-inside: auto; }
.alpha td.big { font: 700 15pt 'PT Sans'; color: C1; white-space: nowrap; }
.cols2 { column-count: 2; column-gap: 7mm; }
.cols3 { column-count: 3; column-gap: 5mm; font-size: 8.4pt; line-height: 1.32; }
.cols3 p { margin: 0 0 .7mm; break-inside: avoid; }
.cols3 b { font-family: 'PT Sans'; }
.cols3 .ln { color: #999; font-size: 7.6pt; }
.letter { font: 700 13pt 'PT Sans'; color: C2; margin: 2.5mm 0 1mm; break-after: avoid; column-span: none; }
.sol h4 { color: C1; margin: 3mm 0 1mm; }
.sol ol { margin: 0 0 0 5mm; padding: 0; font-size: 8.8pt; }
.sol { font-size: 9pt; }
.rule { break-inside: avoid; margin-bottom: 3mm; }
.small { font-size: 8.8pt; color: #555; }
""".replace("C1", C["c1"]).replace("C2", C["c2"]).replace("SOFT", C["soft"])
H = []
A = H.append
A(f"<!DOCTYPE html><html lang='it'><head><meta charset='utf-8'><title>{C['name']} in 2000 parole</title><style>{font_css()}{CSS}</style></head><body>")
# Cover
A(f"""<section class='cover'><div class='inner'><div class='kick'>Corso di {C['adj']} per italiani</div><h1>{C['name']}<br>in 2000 parole</h1>
<div class='sub'>Le parole che si usano davvero, 40 lezioni con dialoghi e grammatica, e l'audio di ogni parola e frase.</div></div><div class='band'></div>
<div class='facts'><div><b>2000</b> parole, le più usate nel parlato</div><div><b>40</b> lezioni da 50 parole</div><div><b>{C['cov']}</b> delle parole di film e serie TV</div><div><b>41</b> tracce audio</div></div>
<div class='foot'>Preparato da Jarvis · dicembre 2026</div></section>""")
# TOC
toc_rows = [("", "Come usare questo libro", "intro"), ("0", lessons[0]["title"], "L0")] + [(str(n), lessons[n]["title"], f"L{n}") for n in range(1, 41)] + \
           [("A", "Grammatica in tabelle", "appA"), ("B", "Soluzioni degli esercizi", "appB"), ("C", f"Dizionario {C['adj']}-italiano", "appC"), ("D", f"Indice italiano-{C['adj']}", "appD")]
A("<section class='chapter' id='toc'><h2 class='ch'>Indice</h2><table class='toc'>")
for n, t, k in toc_rows: A(f"<tr><td class='n'>{e(n)}</td><td><a href='#{k}'>{e(t)}</a></td><td class='p'>{pg(k)}</td></tr>")
A("</table></section>")
# Intro
studied = "l'alfabeto cirillico e l'accento tonico" if L == "ru" else "le poche regole di pronuncia"
A(f"""<section class='chapter' id='intro'><h2 class='ch'>Come usare questo libro</h2>
<p class='lead'>Per parlare una lingua a livello di conversazione non servono 20.000 parole: ne bastano circa 2000, purché siano quelle giuste. Questo libro te le insegna tutte, in ordine di utilità, con l'audio per pronunciarle bene.</p>
<h3>Perché proprio queste 2000 parole</h3>
<p>Le parole di questo libro non sono scelte a caso. Sono le più frequenti del {C['adj']} parlato, ricavate da milioni di battute di film e serie TV (il corpus OpenSubtitles), ripulite da nomi propri e parolacce, più un piccolo gruppo di parole indispensabili che nei film compaiono poco: numeri, giorni, mesi, colori, cibo e il lessico della palestra.</p>
<p>Abbiamo misurato quanto coprono: <b>queste 2000 parole sono circa il {C['cov']} di tutte le parole pronunciate nei dialoghi di film e serie</b>. In pratica, in una conversazione normale riconosci quasi 9 parole su 10. La parola che manca di solito si capisce dal contesto, o si chiede.</p>
<p>Sii realista: 2000 parole ti portano a sostenere conversazioni quotidiane (presentarti, chiedere, raccontare la giornata, al bar, in viaggio, in palestra), non a seguire un telegiornale senza sforzo. Per arrivarci contano tre cose che il libro ti fa fare in ogni lezione: ascoltare, ripetere ad alta voce, usare le parole in frasi.</p>
<h3>Come è fatta ogni lezione</h3>
<p><b>Le parole</b>: 50 parole con {'pronuncia figurata, ' if L == 'ru' else ''}traduzione, note e una frase d'esempio. <b>Grammatica</b>: un solo argomento, spiegato in modo semplice e confrontato con l'italiano. <b>Dialogo</b>: una scena di vita reale che usa le parole della lezione. <b>Frasi utili</b>: sei frasi pronte da usare subito. <b>Esercizi</b>: otto prove veloci, con le soluzioni in fondo al libro. <b>Lo sapevi?</b>: una curiosità o un consiglio.</p>
<h3>Un piano di studio che funziona</h3>
<table class='g'><tr><th>Giorno</th><th>Cosa fare (15–20 minuti)</th></tr>
<tr><td>1</td><td>Ascolta la traccia della lezione leggendo le parole. Ripeti ad alta voce ogni parola.</td></tr>
<tr><td>2</td><td>Riascolta senza guardare il libro (in auto, in palestra, camminando). Leggi la grammatica.</td></tr>
<tr><td>3</td><td>Leggi e ascolta il dialogo, poi recitalo ad alta voce. Impara le sei frasi utili.</td></tr>
<tr><td>4</td><td>Fai gli esercizi e coprendo la colonna dell'italiano prova a tradurre le 50 parole. Segna quelle che sbagli e ripassale.</td></tr></table>
<p>Con una lezione ogni 4 giorni finisci il corso in circa 5 mesi. Se hai poco tempo, una lezione a settimana: 10 mesi. Più che la velocità conta la costanza: 15 minuti tutti i giorni valgono più di due ore la domenica. Ogni 5 lezioni torna indietro e riascolta le tracce delle 5 precedenti.</p>
<h3>Gli audio</h3>
<p>Ogni lezione ha la sua traccia: il file <b>{C['pre']}_12.mp3</b> è la lezione 12 (la traccia 00 è la pronuncia). Ogni traccia segue lo stesso schema: la parola in {C['adj']}, la traduzione in italiano, di nuovo la parola (ripetila tu nella pausa), poi la frase d'esempio; quindi il dialogo, le frasi utili e gli esempi di grammatica. Le parole sono nello stesso ordine del libro.</p>
<p>Insieme al libro trovi anche una <b>versione interattiva</b> da aprire sul telefono: tocchi una parola o una frase e la senti. È il modo più comodo per controllare la pronuncia di una singola parola. Indirizzo (si apre con il tuo account Claude): <a href='{C['url']}' style='color:inherit'>{C['url']}</a>. Nella cartella del libro trovi anche il file {C['pre']}_interattivo.html, che funziona dal computer anche senza internet, accanto alla cartella audio.</p>
<p class='small'>Le voci sono sintetiche ({C['voice']}): naturali e chiare, ma non perfette. Abbiamo verificato la pronuncia facendo trascrivere gli audio a un sistema di riconoscimento vocale. {'In russo l&#39;accento tonico è stato forzato sulla sillaba indicata nel libro: se senti una differenza, fidati del libro.' if L == 'ru' else ''}</p>
<h3>Simboli e abbreviazioni</h3>
<p>{'<b>´</b> sulla vocale = accento tonico (nei testi russi normali non è scritto). <b>Pronuncia figurata</b> in rosso sotto la parola: leggila come fosse italiano (le regole sono nella lezione 0). <b>m., f., n.</b> = maschile, femminile, neutro. <b>impf., pf.</b> = verbo imperfettivo, perfettivo (lo spieghiamo nella lezione 20). ' if L == 'ru' else '<b>el, la</b> davanti ai nomi indicano il genere: impara sempre il nome con il suo articolo. <b>FALSO AMICO</b> = parola che sembra italiana ma vuol dire altro. <b>America Latina</b> = la parola usata in Messico, Argentina e negli altri paesi americani, se diversa. '}</p>
</section>""")
# Lesson 0
d0 = lessons[0]
A(f"<section class='chapter' id='L0'><div class='lhead'><div class='num'>0</div><div><div class='kick'>Lezione 0</div><h2>{e(d0['title'])}</h2></div></div>")
A(f"<div class='meta'><span class='pill'><b>Traccia 00</b> · {C['pre']}_00.mp3</span></div>")
for sec in d0["sections"]:
    A(f"<h3>{e(sec['h'])}</h3>" + "".join(f"<p>{e(p)}</p>" for p in sec["p"]))
    if L == "ru" and sec["h"].startswith("L'alfabeto"):
        A("<table class='g alpha'><tr>" + "".join(f"<th>{h}</th>" for h in d0["alpha_head"]) + "</tr>")
        for it in d0["items"][:33]: A(f"<tr><td class='big'>{e(it['label'])}</td><td>{e(it['desc'])}</td><td><b>{e(it['t'])}</b></td><td style='color:{C['c2']}'><i>{e(it['tr'])}</i></td><td>{e(it['it'])}</td></tr>")
        A("</table>")
if L == "ru":
    A("<h3>Prova a leggere (traccia 00, in fondo)</h3><table class='g'><tr><th>Russo</th><th>Pronuncia</th><th>Significato</th><th>Cosa notare</th></tr>")
    for it in d0["items"][33:]: A(f"<tr><td><b>{e(it['t'])}</b></td><td style='color:{C['c2']}'><i>{e(it['tr'])}</i></td><td>{e(it['it'])}</td><td class='small'>{e(it['label'])}</td></tr>")
    A("</table>")
else:
    for r in d0["rules"]:
        A(f"<div class='rule'><h4>{e(r['h'])}</h4><p>{e(r['p'])}</p><p>" + " · ".join(f"<b><i>{e(x['t'])}</i></b> <span class='small'>({e(x['it'])})</span>" for x in r["ex"]) + "</p></div>")
A("</section>")
# Lessons
for d in lessons[1:]:
    n = d["n"]
    A(f"<section class='chapter' id='L{n}'><div class='lhead'><div class='num'>{n}</div><div><div class='kick'>Lezione {n}</div><h2>{e(d['title'])}</h2></div></div>")
    A(f"<p class='lead'>{e(d['intro'])}</p>")
    A(f"<div class='meta'><span class='pill'><b>Traccia {n:02d}</b> · {C['pre']}_{n:02d}.mp3</span><span class='pill'>Parole {50*(n-1)+1}–{50*n} di 2000</span><span class='pill'>Grammatica: {e(d['grammar']['title'])}</span></div>")
    A(f"<h3>Le parole</h3><table class='vocab'><tr><th></th><th>{C['name']}</th><th>Italiano</th><th>Esempio</th></tr>")
    for i, w in enumerate(d["words"], 1):
        tr = f"<span class='tr'>{e(w.get('tr'))}</span>" if L == "ru" else ""
        note = f"<span class='note'>{e(nt(w.get('note')))}</span>" if nt(w.get("note")) else ""
        A(f"<tr><td class='i'>{i}</td><td class='w'><b>{e(w['w'])}</b>{tr}</td><td class='it'>{e(w['it'])}{note}</td><td class='ex'><span class='t'>{e(w['ex'])}</span><span class='g'>{e(w['ex_it'])}</span></td></tr>")
    A("</table>")
    g = d["grammar"]
    A(f"<h3>Grammatica · {e(g['title'])}</h3><div class='gram'>" + "".join(f"<p>{e(p)}</p>" for p in g["text"]))
    tb = g.get("table")
    if tb and tb.get("head"):
        A("<table class='g'><tr>" + "".join(f"<th>{e(h)}</th>" for h in tb["head"]) + "</tr>" + "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in tb["rows"]) + "</table>")
    A("<div class='box'><ul class='exs'>" + "".join(f"<li><span class='t'>{e(x['t'])}</span> <span class='g'>— {e(x['it'])}</span></li>" for x in g["examples"]) + "</ul></div></div>")
    dl = d["dialogue"]
    A(f"<h3>Dialogo · {e(dl['title'])}</h3><table class='dia'>")
    for l in dl["lines"]: A(f"<tr class='{e(l['s'])}'><td class='s'>{e(l['name'])}</td><td class='t'>{e(l['t'])}</td><td class='it'>{e(l['it'])}</td></tr>")
    A("</table><h3>Frasi utili</h3><div class='box'><ul class='exs'>" + "".join(f"<li><span class='t'>{e(x['t'])}</span> <span class='g'>— {e(x['it'])}</span></li>" for x in d["phrases"]) + "</ul></div>")
    A("<h3>Esercizi</h3><ol class='ex'>" + "".join(f"<li>{e(x['q'])}</li>" for x in d["exercises"]) + f"</ol><p class='small'>Soluzioni a pagina {pg('appB')}.</p>" if pg('appB') else "<h3>Esercizi</h3><ol class='ex'>" + "".join(f"<li>{e(x['q'])}</li>" for x in d["exercises"]) + "</ol>")
    A(f"<div class='tip'><b>Lo sapevi?</b> {e(d['tip'])}</div></section>")
# Appendix A
A(f"<section class='chapter' id='appA'><h2 class='ch'>A · Grammatica in tabelle</h2><p>Le tabelle che ti servono più spesso, tutte insieme. Tienile come riferimento mentre studi le lezioni.</p>")
for t, note, head, rows in (appendix.RU if L == "ru" else appendix.ES):
    A(f"<div class='rule'><h3>{e(t)}</h3>" + (f"<p>{e(note)}</p>" if note else "") + "<table class='g'><tr>" + "".join(f"<th>{e(h)}</th>" for h in head) + "</tr>" + "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in rows) + "</table></div>")
A("</section>")
# Appendix B
A("<section class='chapter sol' id='appB'><h2 class='ch'>B · Soluzioni degli esercizi</h2><div class='cols2'>")
for d in lessons[1:]: A(f"<h4>Lezione {d['n']}</h4><ol>" + "".join(f"<li>{e(x['a'])}</li>" for x in d["exercises"]) + "</ol>")
A("</div></section>")
# Appendix C/D dictionaries
def key_t(w):
    s = unicodedata.normalize("NFD", w.lower()).replace("́", "")
    if L == "es": s = re.sub(r"^(el|la|los|las) ", "", s); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    else: s = unicodedata.normalize("NFC", s).replace("ё", "е")
    return re.sub(r"^[¿¡\s]+", "", s)
def key_i(t):
    s = re.sub(r"^(il|lo|la|l'|i|gli|le|un|una|uno)\s*", "", t.lower().strip())
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
entries = [(w, d["n"]) for d in lessons[1:] for w in d["words"]]
def dict_section(sid, title, items, keyf, fmt):
    A(f"<section class='chapter' id='{sid}'><h2 class='ch'>{title}</h2><div class='cols3'>")
    last = None
    for k, html_ in sorted(((keyf(x), fmt(x)) for x in items), key=lambda z: z[0]):
        first = k[:1].upper()
        if first != last and first.strip(): A(f"<div class='letter'>{e(first)}</div>"); last = first
        A(html_)
    A("</div></section>")
tr_ = (lambda w: f" <i style='color:{C['c2']}'>{e(w.get('tr'))}</i>") if L == "ru" else (lambda w: "")
dict_section("appC", f"C · Dizionario {C['adj']}-italiano", entries, lambda x: key_t(x[0]["w"]),
             lambda x: f"<p><b>{e(x[0]['w'])}</b>{tr_(x[0])} {e(x[0]['it'])} <span class='ln'>L{x[1]}</span></p>")
dict_section("appD", f"D · Indice italiano-{C['adj']}", entries, lambda x: key_i(x[0]["it"]),
             lambda x: f"<p>{e(x[0]['it'])} <b>{e(x[0]['w'])}</b> <span class='ln'>L{x[1]}</span></p>")
A("</body></html>")
os.makedirs(f"{S}/out/{L}", exist_ok=True)
open(f"{S}/out/{L}/book.html", "w", encoding="utf-8").write("\n".join(H))
print("html written", sum(len(x) for x in H) // 1024, "KB")

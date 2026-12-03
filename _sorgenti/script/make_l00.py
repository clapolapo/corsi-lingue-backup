import json
S = "/tmp/claude-0/-home-user-jarvis-starter/0c9af1d8-f070-5f00-af7c-645a7d8c7fdb/scratchpad"
ru_alpha = [
 ("А а", "a, come in «casa»", "ма́ма", "màma", "mamma"),
 ("Б б", "b", "брат", "brat", "fratello"),
 ("В в", "v (attenzione: non è una b!)", "вода́", "vadà", "acqua"),
 ("Г г", "g dura, come in «gatto»", "газе́та", "gazèta", "giornale"),
 ("Д д", "d", "дом", "dom", "casa"),
 ("Е е", "ie (dopo consonante: e, e la consonante si ammorbidisce)", "е́сли", "ièsli", "se"),
 ("Ё ё", "io, sempre accentata", "ёлка", "iòlka", "abete"),
 ("Ж ж", "zh, come la j francese di «journal»", "жена́", "zhenà", "moglie"),
 ("З з", "z sonora, come la s di «rosa»", "зал", "zal", "sala"),
 ("И и", "i", "и́мя", "ìmia", "nome"),
 ("Й й", "i breve, come in «noi»", "мой", "moi", "mio"),
 ("К к", "k, come in «casa»", "ко́фе", "kòfe", "caffè"),
 ("Л л", "l (più scura della nostra)", "ла́мпа", "làmpa", "lampada"),
 ("М м", "m", "мир", "mir", "pace, mondo"),
 ("Н н", "n (non è una h!)", "нос", "nos", "naso"),
 ("О о", "o se accentata, quasi a se non accentata", "молоко́", "malakò", "latte"),
 ("П п", "p", "па́па", "pàpa", "papà"),
 ("Р р", "r vibrata, come in italiano (non è una p!)", "ры́ба", "rýba", "pesce"),
 ("С с", "s sorda, come in «sole» (non è una c!)", "сок", "sok", "succo"),
 ("Т т", "t", "торт", "tort", "torta"),
 ("У у", "u (non è una y!)", "у́тро", "ùtra", "mattina"),
 ("Ф ф", "f", "фо́то", "fòta", "foto"),
 ("Х х", "kh, come la ch tedesca di «Bach»", "хлеб", "khlep", "pane"),
 ("Ц ц", "ts, come la z di «pizza»", "цирк", "tsirk", "circo"),
 ("Ч ч", "c dolce, come in «ciao»", "чай", "ciai", "tè"),
 ("Ш ш", "sh, come «sc» in «scena» ma più dura", "шко́ла", "shkòla", "scuola"),
 ("Щ щ", "sc morbida e lunga, come in «pesce»", "борщ", "borsc'", "boršč (zuppa)"),
 ("Ъ ъ", "segno duro: non si pronuncia, separa", "подъе́зд", "padièzd", "ingresso del palazzo"),
 ("Ы ы", "y: una i cupa, con la lingua indietro", "сыр", "syr", "formaggio"),
 ("Ь ь", "segno molle: ammorbidisce la consonante prima", "мать", "mat'", "madre"),
 ("Э э", "e aperta, come «è»", "э́то", "èta", "questo"),
 ("Ю ю", "iu", "юг", "iuk", "sud"),
 ("Я я", "ia", "я", "ia", "io"),
]
ru_extra = [
 ("Accento e vocali", "хорошо́", "kharashò", "bene"),
 ("Accento e vocali", "спаси́бо", "spassìba", "grazie"),
 ("Accento e vocali", "сего́дня", "sivòdnia", "oggi"),
 ("Accento e vocali", "язы́к", "izýk", "lingua"),
 ("Dura o molle", "мат", "mat", "scacco matto"),
 ("Dura o molle", "мать", "mat'", "madre"),
 ("Dura o molle", "брат", "brat", "fratello"),
 ("Dura o molle", "брать", "brat'", "prendere"),
 ("Consonante finale sorda", "год", "got", "anno"),
 ("Consonante finale sorda", "друг", "druk", "amico"),
 ("Consonante finale sorda", "раз", "ras", "volta"),
 ("Frase", "Приве́т! Меня́ зову́т Кла́удио.", "privèt! minià zavùt klàudia", "Ciao! Mi chiamo Claudio."),
 ("Frase", "Я говорю́ по-ру́сски.", "ia gavariù pa-rùsski", "Parlo russo."),
]
ru = {
 "title": "Alfabeto e pronuncia",
 "audio_intro": "Traccia zero. L'alfabeto e i suoni del russo. Ascolta ogni parola due volte e ripetila ad alta voce.",
 "sections": [
  {"h": "L'alfabeto cirillico", "p": [
   "Il russo si scrive in cirillico: 33 lettere. Sembra un muro, ma in due o tre giorni di pratica lo leggi. Molte lettere sono uguali alle nostre (А, К, М, О, Т), altre si leggono come lettere greche che conosci già (Г = gamma, Д = delta, П = pi greco, Ф = fi).",
   "Attenzione alle «false amiche»: sembrano lettere latine ma sono altri suoni. В = v, Н = n, Р = r, С = s, Х = kh, У = u, Е = ie, Я = ia. Sono la prima causa di errori: ripassale finché non le leggi senza pensarci.",
   "Il corsivo scritto a mano è diverso dallo stampato; in questo libro trovi solo lo stampato, che è quello di telefoni, insegne e siti."]},
  {"h": "L'accento tonico: la regola d'oro", "p": [
   "In russo l'accento può cadere su qualsiasi sillaba e non segue regole fisse. Nei testi russi normali non è scritto: i russi lo sanno a memoria. In questo libro è sempre segnato con un apice sulla vocale: молоко́, спаси́бо, хорошо́. Imparalo insieme alla parola, come fosse una lettera in più.",
   "L'accento conta davvero: cambia il suono delle vocali intorno, e a volte il significato. за́мок vuol dire «castello», замо́к vuol dire «lucchetto»."]},
  {"h": "Le vocali non accentate", "p": [
   "La О accentata si legge «o»; non accentata si legge quasi «a». Per questo молоко́ (latte) si dice «malakò» e хорошо́ (bene) si dice «kharashò».",
   "Е e Я non accentate si avvicinano a una «i» breve: сего́дня (oggi) si dice «sivòdnia», язы́к (lingua) «izýk».",
   "Nella pronuncia figurata di questo libro trovi già scritto come suona la parola: leggila come fosse italiano."]},
  {"h": "Consonanti dure e molli", "p": [
   "Quasi ogni consonante russa ha due versioni: dura e molle. La consonante diventa molle se è seguita da Ь (segno molle) o da una delle vocali Я, Ё, Ю, Е, И. Il suono molle si ottiene alzando la lingua verso il palato, come quando diciamo «gn» in «gnocchi» o «gl» in «figli».",
   "Esempio: мат (scacco matto) e мать (madre) differiscono solo per il segno molle. Nella pronuncia figurata la consonante molle in fondo alla parola è segnata con l'apostrofo: mat'."]},
  {"h": "Le consonanti in fondo alla parola", "p": [
   "Alla fine della parola le consonanti sonore diventano sorde: Б→p, В→f, Г→k, Д→t, Ж→sh, З→s. Così хлеб (pane) si dice «khlep», год (anno) «got», друг (amico) «druk». Lo stesso succede davanti a una consonante sorda: в спортза́л si dice «fspartzàl»."]},
  {"h": "Come leggere la pronuncia figurata", "p": [
   "Accanto a ogni parola trovi la pronuncia scritta per un lettore italiano. La vocale con l'accento grave (à, è, ì, ò, ù, ý) è quella accentata.",
   "Leggi: c/ci = c di «ciao» (Ч) · sh = sc di «scena» (Ш) · sc = sc morbida e lunga (Щ) · zh = j francese (Ж) · kh = ch tedesca (Х) · ts = z di «pizza» (Ц) · z = s di «rosa» (З) · s e ss = s di «sole» (С) · gh = g dura davanti a e/i · y = i cupa (Ы) · ' = consonante molle (Ь)."]},
 ],
 "alpha_head": ["Lettera", "Come si legge", "Esempio", "Pronuncia", "Significato"],
 "items": [{"label": a, "desc": b, "t": c, "tr": d, "it": e} for a, b, c, d, e in ru_alpha] +
          [{"label": a, "desc": "", "t": c, "tr": d, "it": e} for a, c, d, e in ru_extra],
}
es_rules = [
 ("Le vocali", "Cinque vocali, sempre chiare e brevi, come in italiano. Non esistono e/o aperte o chiuse.", [("casa", "casa"), ("mesa", "tavolo"), ("libro", "libro"), ("uno", "uno")]),
 ("C e Z", "Ce, ci e z si pronunciano come il «th» inglese di «think», con la lingua tra i denti (in quasi tutta la Spagna). In America Latina e in parte dell'Andalusia suonano come una s.", [("cena", "cena"), ("cinco", "cinque"), ("zapato", "scarpa"), ("gracias", "grazie")]),
 ("C dura e QU", "Ca, co, cu e que, qui suonano come in italiano «casa» e «chi». La u di que/qui non si pronuncia.", [("casa", "casa"), ("queso", "formaggio"), ("aquí", "qui")]),
 ("J e G davanti a e, i", "La j e la g davanti a e/i sono una h aspirata e ruvida, come la ch tedesca di «Bach».", [("jamón", "prosciutto"), ("jugar", "giocare"), ("gente", "gente"), ("gimnasio", "palestra")]),
 ("GU, GÜ", "Gue e gui si leggono «ghe» e «ghi» (la u è muta). Con la dieresi (güe, güi) la u si pronuncia.", [("guerra", "guerra"), ("guitarra", "chitarra"), ("pingüino", "pinguino")]),
 ("H muta", "La h non si pronuncia mai.", [("hola", "ciao"), ("hacer", "fare"), ("hoy", "oggi")]),
 ("LL e Y", "Nella pronuncia più diffusa ll e y suonano come la i di «ieri», un po' più tesa.", [("llamar", "chiamare"), ("calle", "strada"), ("yo", "io")]),
 ("Ñ e CH", "Ñ è il nostro «gn» di «gnocchi». Ch è la c dolce di «ciao».", [("España", "Spagna"), ("mañana", "domani"), ("mucho", "molto"), ("noche", "notte")]),
 ("R e RR", "La r singola tra vocali è breve, come in «caro». La rr, e la r a inizio parola, è vibrata a lungo. Pero (ma) e perro (cane) sono parole diverse.", [("pero", "ma"), ("perro", "cane"), ("rápido", "veloce")]),
 ("B e V", "B e v hanno lo stesso suono: una b morbida, con le labbra appena socchiuse tra due vocali.", [("vino", "vino"), ("bien", "bene"), ("beber", "bere")]),
 ("S sempre sorda", "La s è sempre sorda, come in «sole», anche tra due vocali: casa non si dice «caza».", [("casa", "casa"), ("mesa", "tavolo"), ("rosa", "rosa")]),
 ("L'accento", "Se la parola finisce per vocale, n o s, l'accento cade sulla penultima sillaba; altrimenti sull'ultima. Quando la regola non vale, l'accento si scrive (tilde): café, teléfono, inglés.", [("hablo", "parlo"), ("hablan", "parlano"), ("hablar", "parlare"), ("habló", "parlò"), ("teléfono", "telefono")]),
 ("¿ e ¡", "Domande ed esclamazioni hanno il segno anche all'inizio, capovolto: ¿Qué tal? ¡Hola! Ti avvisa in anticipo dell'intonazione.", [("¿Qué tal?", "Come va?"), ("¡Hola!", "Ciao!")]),
]
es = {
 "title": "Pronuncia",
 "audio_intro": "Traccia zero. I suoni dello spagnolo. Ascolta ogni parola due volte e ripetila ad alta voce.",
 "sections": [
  {"h": "Una buona notizia", "p": [
   "Per un italiano lo spagnolo è la lingua più facile da pronunciare: le vocali sono le nostre, si legge quasi tutto come si scrive e l'accento segue regole precise. Bastano una decina di regole, tutte in questa pagina.",
   "Questo libro usa lo spagnolo di Spagna (la voce degli audio è spagnola). Dove l'America Latina dice una parola diversa, lo trovi nelle note: per esempio coche / carro (auto), zumo / jugo (succo)."]},
  {"h": "Le regole, una per una", "p": []},
 ],
 "rules": [{"h": h, "p": p, "ex": [{"t": t, "it": i} for t, i in ex]} for h, p, ex in es_rules],
 "items": [{"label": h, "desc": "", "t": t, "it": i} for h, p, ex in es_rules for t, i in ex],
}
json.dump(ru, open(f"{S}/content/ru/L00.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(es, open(f"{S}/content/es/L00.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(ru["items"]), len(es["items"]))

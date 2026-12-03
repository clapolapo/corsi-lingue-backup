"""Russian TTS with forced stress: espeak-ng (piper dictionary) -> IPA, stress fixed from U+0301 marks, piper ONNX direct."""
import subprocess, re, json, unicodedata, numpy as np, onnxruntime as ort, os
M = "/tmp/claude-0/-home-user-jarvis-starter/0c9af1d8-f070-5f00-af7c-645a7d8c7fdb/scratchpad/models"
ACC = "́"
VOW_L = "аоуыэяеёюиАОУЫЭЯЕЁЮИ"
VOW_IPA = ['u"', "ɑ", "a", "ʌ", "o", "u", "y", "i", "ɪ", "e", "ɛ", "ɵ", "ə", "ɨ", "æ", "ʊ"]
STRESSED = {"а": "ɑ", "о": "o", "у": "u", "ы": "y", "э": "ɛ", "я": "ɑ", "е": "e", "ё": "ɵ", "ю": 'u"', "и": "i"}
REDUCED = {"а": "ʌ", "о": "ʌ", "я": "ɪ", "е": "ɪ", "э": "ɪ"}
STATS = {"words": 0, "fixed": 0, "skipped": 0}

def espeak_ipa(text, voice_dir):
    out = subprocess.run(["espeak-ng", f"--path={voice_dir}", "-v", "ru", "-q", "--ipa", text], capture_output=True, text=True).stdout
    return " ".join(out.split())

def tok_ipa(word_ipa):
    toks, i = [], 0
    while i < len(word_ipa):
        if word_ipa.startswith('u"', i): toks.append('u"'); i += 2; continue
        toks.append(word_ipa[i]); i += 1
    return toks

def intended_index(word):
    """vowel index (0-based) of intended stress, or None"""
    w = unicodedata.normalize("NFD", word).replace("й", "й").replace("Й", "Й")
    w = w.replace("ё", "ё").replace("Ё", "Ё")
    idx, vi = None, -1
    for ch in w:
        if ch.lower() in VOW_L.lower(): vi += 1
        if ch == ACC and vi >= 0: idx = vi
    nv = vi + 1
    if idx is None:
        if "ё" in w.lower(): idx = [c for c in w.lower() if c in "аоуыэяеёюи"].index("ё")
        elif nv == 1: idx = 0
    return idx, nv

def fix_word(word, ipa):
    STATS["words"] += 1
    idx, nv = intended_index(word)
    toks = tok_ipa(ipa)
    vpos = [k for k, t in enumerate(toks) if t in VOW_IPA]
    if idx is None or nv == 0: return ipa
    if len(vpos) != nv: STATS["skipped"] += 1; return ipa
    # current stressed vowel indices
    cur = []
    for vi, k in enumerate(vpos):
        j = k - 1
        while j >= 0 and toks[j] not in VOW_IPA and toks[j] not in "ˈˌ": j -= 1
        if j >= 0 and toks[j] == "ˈ": cur.append(vi)
    if cur == [idx]: return ipa
    if nv == 1: return ipa
    letters = [c for c in unicodedata.normalize("NFC", word.replace(ACC, "")).lower() if c in "аоуыэяеёюи"]
    for vi in cur:  # reduce wrongly stressed vowels
        l = letters[vi]
        if l in REDUCED: toks[vpos[vi]] = REDUCED[l]
    toks[vpos[idx]] = STRESSED[letters[idx]]
    toks = [t for t in toks if t != "ˈ"]
    k = vpos[idx] - sum(1 for t in tok_ipa(ipa)[:vpos[idx]] if t == "ˈ")
    toks.insert(k, "ˈ")
    STATS["fixed"] += 1
    return "".join(toks)

WORD = r"[А-Яа-яЁё\u0301]+(?:-[А-Яа-яЁё\u0301]+)*"
def phonemize(text, voice_dir):
    """Sentence-level espeak (keeps clitics unstressed), then per-word stress fix; falls back to per-word."""
    text = unicodedata.normalize("NFC", text)
    parts = re.findall(rf"{WORD}(?:\s+{WORD})*|[^\sА-Яа-яЁё\u0301]+", text)
    out = []
    for p in parts:
        if re.match(r"[А-Яа-яЁё]", p):
            words = p.split()
            toks = espeak_ipa(" ".join(w.replace(ACC, "") for w in words), voice_dir).split()
            if len(toks) == len(words):
                out.append(" ".join(fix_word(w.replace("-", ""), t) for w, t in zip(words, toks)))
            else:
                out.append(phonemize_words(p, voice_dir))
        else:
            out.append(p.strip())
    s = ""
    for x in out:
        if x and not re.search(r"[a-zA-Zɐ-ʊˈ]", x): s = s.rstrip() + x + " "
        else: s += x + " "
    return re.sub(r"\s+", " ", s).strip()

def phonemize_words(text, voice_dir):
    """text may contain U+0301 marks. Returns IPA string with punctuation."""
    text = unicodedata.normalize("NFC", text)
    parts = re.findall(r"[А-Яа-яЁё́\-]+|[^\sА-Яа-яЁё́\-]+", text)
    out = []
    for p in parts:
        if re.match(r"[А-Яа-яЁё]", p):
            sub = [s for s in p.split("-") if s]
            ipas = []
            marked = any(ACC in s or "ё" in s.lower() for s in sub)
            for s in sub:
                plain = s.replace(ACC, "")
                ipa = espeak_ipa(plain, voice_dir).replace(" ", "")
                ipa = fix_word(s, ipa)
                if len(sub) > 1 and marked and not (ACC in s or "ё" in s.lower()):
                    ipa = ipa.replace("ˈ", "")
                ipas.append(ipa)
            out.append(("w", "".join(ipas)))
        else:
            out.append(("p", p.strip()))
    s = ""
    for kind, v in out:
        if kind == "w": s += (" " if s and not s.endswith(" ") else "") + v
        else: s += v + " "
    return s.strip()

# merge non-syllabic prepositions (в, с, к) with next word so espeak doesn't spell them
def preprocess(text):
    return re.sub(r"(?<![А-Яа-яЁё])([вскВСК])\s+(?=[А-Яа-яЁё])", r"\1", text)

class Voice:
    def __init__(self, name):
        self.dir = f"{M}/vits-piper-{name}"
        onnx = [f for f in os.listdir(self.dir) if f.endswith(".onnx")][0]
        self.cfg = json.load(open(f"{self.dir}/{onnx}.json"))
        self.idmap = self.cfg["phoneme_id_map"]
        so = ort.SessionOptions(); so.intra_op_num_threads = 1
        self.sess = ort.InferenceSession(f"{self.dir}/{onnx}", so)
        self.sr = self.cfg["audio"]["sample_rate"]
    def ids(self, ipa):
        m = self.idmap; ids = list(m["^"]) + list(m["_"])
        for ch in ipa:
            if ch in m: ids += m[ch] + m["_"]
        return ids + list(m["$"])
    def speak_ipa(self, ipa, length_scale=1.0):
        x = np.array([self.ids(ipa)], dtype=np.int64)
        audio = self.sess.run(None, {"input": x, "input_lengths": np.array([x.shape[1]], dtype=np.int64),
                                     "scales": np.array([0.5, length_scale, 0.6], dtype=np.float32)})[0]
        return audio.squeeze().astype(np.float32)
    def speak(self, text, length_scale=1.0):
        ipa = phonemize(preprocess(text), self.dir)
        return self.speak_ipa(ipa, length_scale), ipa

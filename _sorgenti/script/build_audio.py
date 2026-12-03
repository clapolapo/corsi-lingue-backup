"""python3 build_audio.py ru|es [lessons...]  -> out/<lang>/audio/<PREFIX>_NN.mp3 + out/<lang>/audio/offsets_NN.json"""
import sys, os, json, re, subprocess, numpy as np, unicodedata
from multiprocessing import Pool
S = "/tmp/claude-0/-home-user-jarvis-starter/0c9af1d8-f070-5f00-af7c-645a7d8c7fdb/scratchpad"
sys.path.insert(0, f"{S}/work")
LANG = sys.argv[1]
OUT = f"{S}/out/{LANG}/audio"; os.makedirs(OUT, exist_ok=True)
PREFIX = {"ru": "Russo", "es": "Spagnolo"}[LANG]
SR = 22050
WLS = {"ru": 1.15, "es": 1.33}[LANG]
V = {}
def voices():
    if V: return V
    import tts
    if LANG == "ru":
        import ru_tts
        a, b = ru_tts.Voice("ru_RU-irina-medium"), ru_tts.Voice("ru_RU-dmitri-medium")
        V["A"] = lambda t, ls: a.speak(t, ls)[0]
        V["B"] = lambda t, ls: b.speak(t, ls)[0]
    else:
        e = tts.load("es_ES-sharvard-medium", 1)
        V["A"] = lambda t, ls: tts.say(e, t, speed=1 / ls, sid=1)[0]
        V["B"] = lambda t, ls: tts.say(e, t, speed=1 / ls, sid=0)[0]
    it = tts.load("it_IT-paola-medium", 1)
    V["IT"] = lambda t, ls: tts.say(it, t, speed=1 / ls)[0]
    return V
def it_clean(t):
    t = re.sub(r"\([^)]*\)", "", t); t = re.sub(r"\s*[;/]\s*", ", ", t)
    return re.sub(r"\s+", " ", t).strip(" ,")
def tgt_clean(t):
    return re.sub(r"\s+", " ", t.replace("/", ", ").replace("…", ",").replace("«", "").replace("»", "").replace("—", ",")).strip()
def clip(voice, text, ls=1.0):
    text = it_clean(text) if voice == "IT" else tgt_clean(text)
    x = voices()[voice](text, ls).astype(np.float32)
    if len(x) == 0: return np.zeros(int(0.3 * SR), np.float32)
    env = np.abs(x) > 0.02; idx = np.where(env)[0]
    if len(idx): x = x[max(0, idx[0] - 600): idx[-1] + 1200]
    rms = np.sqrt(np.mean(x ** 2)) + 1e-9; x = x * (0.09 / rms)
    return np.clip(x, -0.97, 0.97)
def sil(s): return np.zeros(int(s * SR), np.float32)
class Track:
    def __init__(self): self.parts, self.t, self.off = [], 0.0, {}
    def add(self, x, key=None):
        if key: self.off[key] = [round(self.t, 3), round(self.t + len(x) / SR, 3)]
        self.parts.append(x); self.t += len(x) / SR
    def pause(self, s): self.add(sil(s))
def write_mp3(x, path):
    p = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                        "-codec:a", "libmp3lame", "-b:a", "32k", "-ar", str(SR), "-ac", "1", path], input=x.tobytes())
    assert p.returncode == 0
def lesson_track(n):
    d = json.load(open(f"{S}/content/{LANG}/L{n:02d}.json", encoding="utf-8"))
    T = Track()
    T.add(clip("IT", f"Lezione {n}. {d['title']}.")); T.pause(0.8)
    T.add(clip("IT", "Le parole.")); T.pause(0.7)
    for i, w in enumerate(d["words"], 1):
        T.add(clip("A", w["w"], WLS), f"w{i}"); T.pause(0.6)
        T.add(clip("IT", w["it"])); T.pause(0.6)
        T.add(clip("A", w["w"], WLS)); T.pause(0.8)
        T.add(clip("A", w["ex"], 1.05), f"x{i}"); T.pause(1.6)
    T.pause(0.5); T.add(clip("IT", "Il dialogo.")); T.pause(0.8)
    for j, l in enumerate(d["dialogue"]["lines"], 1):
        T.add(clip(l["s"], l["t"], 1.05), f"d{j}"); T.pause(0.5)
    T.pause(0.8); T.add(clip("IT", "Frasi utili.")); T.pause(0.7)
    for j, p in enumerate(d["phrases"], 1):
        T.add(clip("A", p["t"], 1.08), f"p{j}"); T.pause(0.6); T.add(clip("IT", p["it"])); T.pause(0.6)
        T.add(clip("A", p["t"], 1.08)); T.pause(1.8)
    T.pause(0.5); T.add(clip("IT", "Grammatica: gli esempi.")); T.pause(0.7)
    for j, e in enumerate(d["grammar"]["examples"], 1):
        T.add(clip("A", e["t"], 1.08), f"g{j}"); T.pause(0.6); T.add(clip("IT", e["it"])); T.pause(1.2)
    T.pause(0.5); T.add(clip("IT", f"Fine della lezione {n}.")); T.pause(1.0)
    x = np.concatenate(T.parts); write_mp3(x, f"{OUT}/{PREFIX}_{n:02d}.mp3")
    json.dump(T.off, open(f"{OUT}/offsets_{n:02d}.json", "w"))
    return n, round(len(x) / SR / 60, 1)
def intro_track():
    d = json.load(open(f"{S}/content/{LANG}/L00.json", encoding="utf-8"))
    T = Track(); T.add(clip("IT", d["audio_intro"])); T.pause(0.8)
    for i, it in enumerate(d["items"], 1):
        if it.get("say_it"): T.add(clip("IT", it["say_it"])); T.pause(0.5)
        T.add(clip("A", it["t"], 1.15), f"i{i}"); T.pause(0.9); T.add(clip("A", it["t"], 1.15)); T.pause(1.5)
    x = np.concatenate(T.parts); write_mp3(x, f"{OUT}/{PREFIX}_00.mp3")
    json.dump(T.off, open(f"{OUT}/offsets_00.json", "w")); return 0, round(len(x) / SR / 60, 1)
def job(n): return intro_track() if n == 0 else lesson_track(n)
if __name__ == "__main__":
    ls = [int(a) for a in sys.argv[2:]] or list(range(0, 41))
    with Pool(4) as p:
        for n, mins in p.imap_unordered(job, ls): print(f"L{n:02d} {mins} min", flush=True)
    if LANG == "ru":
        import ru_tts; print("stress stats (last worker only):", ru_tts.STATS)

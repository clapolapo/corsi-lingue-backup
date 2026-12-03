"""python3 verify_audio.py ru|es N [max_items] -> ASR check of clips cut from the final MP3 using offsets"""
import sys, json, subprocess, numpy as np
S = "/tmp/claude-0/-home-user-jarvis-starter/0c9af1d8-f070-5f00-af7c-645a7d8c7fdb/scratchpad"
sys.path.insert(0, f"{S}/work"); import asr
lang, n = sys.argv[1], int(sys.argv[2]); mx = int(sys.argv[3]) if len(sys.argv) > 3 else 999
pre = {"ru": "Russo", "es": "Spagnolo"}[lang]
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f"{S}/out/{lang}/audio/{pre}_{n:02d}.mp3", "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
x = np.frombuffer(raw, np.float32); off = json.load(open(f"{S}/out/{lang}/audio/offsets_{n:02d}.json"))
d = json.load(open(f"{S}/content/{lang}/L{n:02d}.json", encoding="utf-8"))
def text(k):
    t, i = k[0], int(k[1:]) - 1
    if n == 0: return d["items"][i]["t"]
    return {"w": lambda: d["words"][i]["w"], "x": lambda: d["words"][i]["ex"], "d": lambda: d["dialogue"]["lines"][i]["t"],
            "p": lambda: d["phrases"][i]["t"], "g": lambda: d["grammar"]["examples"][i]["t"]}[t]()
res = []
for k, (a, b) in list(off.items())[:mx]:
    seg = x[int(a * 16000): int(b * 16000)]; hyp = asr.transcribe(seg, 16000, lang); c = asr.cer(text(k), hyp)
    res.append((k, c, text(k), hyp))
cs = np.array([r[1] for r in res])
print(f"L{n:02d} {lang}: {len(res)} clips, mean CER {cs.mean():.3f}, exact {np.mean(cs == 0):.0%}, CER>0.3: {np.sum(cs > 0.3)}")
for r in sorted(res, key=lambda r: -r[1])[:int(sys.argv[4]) if len(sys.argv) > 4 else 5]: print("  ", r)

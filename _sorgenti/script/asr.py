import sherpa_onnx, numpy as np, re, unicodedata
W = "/tmp/claude-0/-home-user-jarvis-starter/0c9af1d8-f070-5f00-af7c-645a7d8c7fdb/scratchpad/models/sherpa-onnx-whisper-small"
_rec = {}
def rec(lang):
    if lang not in _rec:
        _rec[lang] = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f"{W}/small-encoder.int8.onnx", decoder=f"{W}/small-decoder.int8.onnx", tokens=f"{W}/small-tokens.txt", language=lang, task="transcribe", num_threads=4)
    return _rec[lang]
def resample(x, sr, to=16000):
    n = int(len(x) * to / sr); return np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x).astype(np.float32)
def transcribe(x, sr, lang):
    r = rec(lang); s = r.create_stream(); pad = np.zeros(int(0.3 * 16000), np.float32)
    s.accept_waveform(16000, np.concatenate([pad, resample(x, sr), pad])); r.decode_stream(s); return s.result.text.strip()
def norm(t):
    t = unicodedata.normalize("NFD", t.lower()).replace("́", "")
    t = unicodedata.normalize("NFC", t).replace("ё", "е")
    t = "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn") if not re.search("[а-я]", t) else t
    return re.sub(r"[^\w ]", "", t).split()
def cer(ref, hyp):
    a, b = " ".join(norm(ref)), " ".join(norm(hyp))
    d = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        p, d[0] = d[0], i
        for j in range(1, len(b) + 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (a[i - 1] != b[j - 1]))
    return d[len(b)] / max(1, len(a))

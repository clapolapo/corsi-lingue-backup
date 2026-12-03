import sherpa_onnx, soundfile as sf, sys, os, numpy as np
M = "/tmp/claude-0/-home-user-jarvis-starter/0c9af1d8-f070-5f00-af7c-645a7d8c7fdb/scratchpad/models"
def load(voice, threads=1):
    d = f"{M}/vits-piper-{voice}"
    onnx = [f for f in os.listdir(d) if f.endswith(".onnx")][0]
    cfg = sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(
        vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=f"{d}/{onnx}", tokens=f"{d}/tokens.txt", data_dir=f"{d}/espeak-ng-data", noise_scale=0.5, noise_scale_w=0.6, length_scale=1.0),
        num_threads=threads, provider="cpu"), max_num_sentences=1)
    return sherpa_onnx.OfflineTts(cfg)
def say(tts, text, speed=1.0, sid=0):
    a = tts.generate(text, sid=sid, speed=speed)
    return np.array(a.samples, dtype=np.float32), a.sample_rate

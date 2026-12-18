# Piper (rhasspy/piper-voices, vi_VN) — ONNX, fast, CPU-friendly.
import sys, io, wave
import numpy as np
from huggingface_hub import hf_hub_download
from piper import PiperVoice
sys.path.insert(0, '/content/job/colab'); from common import render

for voice, q in [('vais1000', 'medium'), ('25hours_single', 'low'), ('vivos', 'x_low')]:
    base = f'vi/vi_VN/{voice}/{q}/vi_VN-{voice}-{q}.onnx'
    m = hf_hub_download('rhasspy/piper-voices', base)
    hf_hub_download('rhasspy/piper-voices', base + '.json')
    v = PiperVoice.load(m)
    sr = v.config.sample_rate

    def synth(p):
        buf = io.BytesIO()
        with wave.open(buf, 'wb') as w:
            v.synthesize_wav(p, w)
        buf.seek(0)
        with wave.open(buf) as w:
            return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    render(f'piper-{voice.replace("_", "-")}', synth, sr)

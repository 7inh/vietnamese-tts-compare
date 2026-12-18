# F5-TTS Vietnamese: hynt ViVoice (input lowercased, as in its demo) and zalopay/vietnamese-tts (cased).
# Runs with Colab's system python. Text normalized with vinorm, like the F5 demos.
import os, sys, subprocess, types, importlib.util, gc
sys.path.insert(0, '/content/job2/gen'); from common import render, REF_WAV, REF_TXT
REPO = '/content/f5vi'
if not os.path.isdir(REPO):
    subprocess.run(f'GIT_LFS_SKIP_SMUDGE=1 git clone -q https://huggingface.co/spaces/hynt/F5-TTS-Vietnamese-100h {REPO}', shell=True, check=True)
subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'vinorm', 'cached_path', 'vocos', 'x_transformers',
                'ema_pytorch', 'torchdiffeq', 'pydub', 'jieba', 'pypinyin', 'wandb'], check=True)
imp = types.ModuleType('imp')  # vinorm imports the removed `imp` module
imp.find_module = lambda n: (None, os.path.dirname(importlib.util.find_spec(n).origin), None)
sys.modules['imp'] = imp
sys.path.insert(0, REPO)

import torch
from cached_path import cached_path
from vinorm import TTSnorm
from f5_tts.model import DiT
from f5_tts.infer.utils_infer import load_vocoder, load_model, preprocess_ref_audio_text, infer_process
import f5_tts.infer.utils_infer as U


def chunk_text(text, max_chars=135):  # upstream chunk_text loops forever on very short sentences; fixed copy
    sentences = [s.strip() for s in text.split('. ') if s.strip()]
    i = 0
    while i < len(sentences):
        if len(sentences[i].split()) < 4 and len(sentences) > 1:
            if i == 0:
                sentences[1] = sentences[0] + ', ' + sentences[1]; del sentences[0]
            else:
                sentences[i - 1] = sentences[i - 1] + ', ' + sentences[i]; del sentences[i]; i -= 1
        else:
            i += 1
    out = []
    for s in sentences:
        buf = []
        for part in [p.strip() for p in s.split(', ')]:
            buf.append(part)
            if sum(len(p.split()) for p in buf) > 20:
                out.append(', '.join(buf)); buf = []
        if buf:
            out.append(', '.join(buf))
    if not out:
        return [text.strip() or '.']
    if len(out[-1].split()) < 4 and len(out) >= 2:
        out[-2] += ', ' + out[-1]; out = out[:-1]
    return out
U.chunk_text = chunk_text


def clean(t):
    for a, b in [('"', ''), ('“', ''), ('”', '')]:
        t = t.replace(a, b)
    return ' '.join(t.split())


vocoder = load_vocoder()
ref_audio, ref_text = preprocess_ref_audio_text(REF_WAV, REF_TXT)
MODELS = {
    'f5-vivoice': ('hf://hynt/F5-TTS-Vietnamese-ViVoice/model_last_6000h.pt', 'hf://hynt/F5-TTS-Vietnamese-ViVoice/config_6000h.json', True),
    'f5-zalopay': ('hf://zalopay/vietnamese-tts/model_1290000.pt', 'hf://zalopay/vietnamese-tts/vocab.txt', False),
}
for name, (ckpt, vocab, lower) in MODELS.items():
    model = load_model(DiT, dict(dim=1024, depth=22, heads=16, ff_mult=2, text_dim=512, conv_layers=4),
                       ckpt_path=str(cached_path(ckpt)), vocab_file=str(cached_path(vocab)))
    rt = ref_text.lower() if lower else ref_text

    def synth(p):
        t = clean(TTSnorm(p))
        wav, sr, _ = infer_process(ref_audio, rt, t.lower() if lower else t, model, vocoder, nfe_step=32, speed=1.0)
        return wav
    render(name, synth, 24000)
    del model; gc.collect(); torch.cuda.empty_cache()

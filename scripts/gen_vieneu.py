# VieNeu-TTS (pip install vieneu): v3 Turbo (48 kHz) clone + 2 presets, then legacy 0.3B clone (24 kHz).
import sys, traceback
sys.path.insert(0, '/content/job2/gen'); from common import render, REF_WAV, REF_TXT
from vieneu import Vieneu

tts = Vieneu(mode='v3turbo', device='cuda')
print('presets:', tts.list_preset_voices(), flush=True)
import os
if not os.path.exists('/content/job2/out/vieneu3-clone-nucalm.mp3'): render('vieneu3-clone-nucalm', lambda p: tts.infer(p, ref_audio=REF_WAV), 48000)
for name, slug in [('Quỳnh Anh', 'quynhanh'), ('Thiện Minh', 'thienminh')]:
    if os.path.exists(f'/content/job2/out/vieneu3-{slug}.mp3'): continue
    v = tts.get_preset_voice(name)
    render(f'vieneu3-{slug}', lambda p: tts.infer(p, voice=v), 48000)
del tts

try:  # legacy VieNeu-TTS 0.3B (v1 family), voice cloning needs vieneu[legacy]
    old = Vieneu(mode='standard', backbone_repo='pnnbao-ump/VieNeu-TTS-0.3B', backbone_device='cpu', codec_device='cuda', gguf_filename='VieNeu-TTS-0.3B-Q4_K_M.gguf')
    render('vieneu-nu-calm', lambda p: old.infer(p, ref_audio=REF_WAV, ref_text=REF_TXT), 24000)
except Exception:
    traceback.print_exc()

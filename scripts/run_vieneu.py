import time, numpy as np, soundfile as sf
from vieneu import Vieneu
tts = Vieneu()
ref_text = open('nu-calm.txt').read().strip()
paras = [l.strip() for l in open('test.txt', encoding='utf-8') if l.strip()]
t0, pieces, sr = time.time(), [], 24000
for i, p in enumerate(paras, 1):
    a = np.asarray(tts.infer(text=p, ref_audio='nu-calm.wav', ref_text=ref_text), dtype=np.float32).reshape(-1)
    pieces += [a, np.zeros(int(sr * 0.5), dtype=np.float32)]
    print(i, len(a) / sr, flush=True)
tts.save(np.concatenate(pieces), 'out/vieneu-nu-calm.wav')
print('gen', time.time() - t0)
tts.close()

import sys, time, numpy as np
from zerotts import ZeroTTS
tts = ZeroTTS.from_pretrained("zeroweight-ai/ZeroTTS")
paras = [l.strip() for l in open('test.txt', encoding='utf-8') if l.strip()]
for voice in sys.argv[1:]:
    t0, pieces = time.time(), []
    for p in paras:
        a = np.asarray(tts.synthesize(p, voice=voice)).reshape(-1)
        pieces += [a, np.zeros(int(tts.sample_rate * 0.5), dtype=a.dtype)]
    audio = np.concatenate(pieces)
    tts.save_audio(audio, f'out/zerotts-{voice}.wav')
    print(voice, 'audio', len(audio)/tts.sample_rate, 'gen', time.time()-t0, flush=True)

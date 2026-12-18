# ZeroTTS (zeroweight-ai/ZeroTTS, MIT, ONNX, preset voices only).
import sys
sys.path.insert(0, '/content/job2/gen'); from common import render
from zerotts import ZeroTTS

tts = ZeroTTS.from_pretrained('zeroweight-ai/ZeroTTS')
for voice in ['maichi', 'kimoanh']:
    render(f'zerotts-{voice}', lambda p: tts.synthesize(p, voice=voice), tts.sample_rate)

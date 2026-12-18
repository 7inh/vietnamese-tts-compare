# Meta MMS-TTS (facebook/mms-tts-vie), VITS, CC-BY-NC.
import sys, re, torch
from transformers import VitsModel, AutoTokenizer
sys.path.insert(0, '/content/job/colab'); from common import render

tok = AutoTokenizer.from_pretrained('facebook/mms-tts-vie')
model = VitsModel.from_pretrained('facebook/mms-tts-vie').cuda()
torch.manual_seed(0)

def synth(p):
    # model vocab is lowercase letters only; split on sentence punctuation to keep inputs short
    out = []
    for s in re.split(r'(?<=[.!?…])\s+', p):
        s = s.lower()
        x = tok(s, return_tensors='pt').to('cuda')
        if x['input_ids'].shape[1] < 2:
            continue
        with torch.no_grad():
            out.append(model(**x).waveform[0].cpu().numpy())
    return torch.from_numpy(__import__('numpy').concatenate(out)).numpy()

render('mms-tts-vie', synth, model.config.sampling_rate)

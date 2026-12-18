# WER of every out/*.mp3 against test.spoken.txt, with faster-whisper large-v3-turbo on the T4.
# Digits in Whisper's output are spelled out in Vietnamese (num2words) before scoring, so "24" == "hai mươi bốn".
import glob, re, subprocess, unicodedata, os
import numpy as np, jiwer
from faster_whisper import WhisperModel
from num2words import num2words

JOB = '/content/job2'


def norm(s):
    s = unicodedata.normalize('NFC', s.lower())
    s = re.sub(r'(\d)[.,](\d{3})\b', r'\1\2', s)  # thousands separators
    s = re.sub(r'\d+', lambda m: ' ' + num2words(int(m.group()), lang='vi') + ' ', s)
    s = s.replace('%', ' phần trăm ')
    return ' '.join(re.sub(r'[^\w\s]', ' ', s).replace('_', ' ').split())


ref = norm(open(f'{JOB}/test.spoken.txt', encoding='utf-8').read())
m = WhisperModel('large-v3-turbo', device='cuda', compute_type='float16')
os.makedirs(f'{JOB}/asr', exist_ok=True)
with open(f'{JOB}/asr/wer.tsv', 'w') as out:
    for f in sorted(glob.glob(f'{JOB}/out/*.mp3')):
        pcm = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'],
                                           capture_output=True, check=True).stdout, np.int16).astype(np.float32) / 32768
        segs, _ = m.transcribe(pcm, language='vi', beam_size=5, vad_filter=False)
        raw = ' '.join(s.text for s in segs).strip()
        o = jiwer.process_words(ref, norm(raw))
        name = os.path.basename(f)[:-4]
        line = f'{name}\t{o.wer * 100:.1f}\t{o.substitutions}\t{o.deletions}\t{o.insertions}'
        print(line, flush=True); out.write(line + '\n')
        open(f'{JOB}/asr/{name}.txt', 'w').write(raw + '\n')

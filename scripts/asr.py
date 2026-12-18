import subprocess, numpy as np, glob, re, unicodedata, jiwer
from faster_whisper import WhisperModel
m = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=6)
def norm(s):
    s = unicodedata.normalize('NFC', s.lower())
    return ' '.join(re.sub(r'[^\w\s]', ' ', s).split())
# reference: text as a listener should hear it (numbers spelled like vinorm does)
ref = open('test.txt', encoding='utf-8').read().replace(
    'Ngày 23 tháng 11 năm 2026, hắn đã đi được 1.250 dặm, tốn mất 3,5 vạn linh thạch.',
    'ngày hai mươi ba tháng mười một năm hai nghìn không trăm hai mươi sáu hắn đã đi được một nghìn hai trăm năm mươi dặm tốn mất ba phẩy năm vạn linh thạch')
ref = norm(ref)
for f in sorted(glob.glob('out/*.mp3')):
    pcm = np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True,check=True).stdout, np.int16).astype(np.float32)/32768
    segs, _ = m.transcribe(pcm, language='vi', beam_size=5, vad_filter=False)
    hyp = norm(' '.join(s.text for s in segs))
    o = jiwer.process_words(ref, hyp)
    print(f'{f}\tWER={o.wer*100:.1f}%\tsub={o.substitutions} del={o.deletions} ins={o.insertions}', flush=True)
    open(f + '.asr.txt', 'w').write(hyp + '\n')

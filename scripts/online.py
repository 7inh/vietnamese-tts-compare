import asyncio, subprocess, tempfile, os, edge_tts
try:
    from gtts import gTTS
except ImportError: pass
paras = [l.strip() for l in open('test.txt', encoding='utf-8') if l.strip()]
d = tempfile.mkdtemp()
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','lavfi','-i','anullsrc=r=24000:cl=mono','-t','0.5',f'{d}/sil.wav'],check=True)
def build(name, gen):
    parts = []
    for i, p in enumerate(paras):
        f = f'{d}/{name}{i}.mp3'; gen(p, f)
        w = f'{d}/{name}{i}.wav'; subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f,'-ar','24000','-ac','1',w],check=True)
        parts += [w, f'{d}/sil.wav']
    open(f'{d}/l.txt','w').write(''.join(f"file '{x}'\n" for x in parts))
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{d}/l.txt','-b:a','128k',f'out/{name}.mp3'],check=True)
    print('done', name)
os.makedirs('out', exist_ok=True)
build('gtts-vi', lambda p, f: gTTS(p, lang='vi').save(f))
import time
VOICE='vi-VN-NamMinhNeural'
def edge(p, f):
    for k in range(6):
        try: return asyncio.run(edge_tts.Communicate(p if k < 3 else p.strip('“”"'), VOICE).save(f))
        except Exception as e: print('retry', k, repr(p[:30]), e.__class__.__name__); time.sleep(3)
    # service refuses this text: try clause by clause, replace refused clauses with silence
    import re
    subs = []
    for j, c in enumerate(x for x in re.split(r'(?<=,)\s*', p) if x):
        g = f'{f}.{j}.mp3'
        try: asyncio.run(edge_tts.Communicate(c, VOICE).save(g)); subs.append(g)
        except Exception: print('REFUSED:', c)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i','concat:' + '|'.join(subs),'-c','copy',f],check=True)
build('edge-namminh', edge)
VOICE='vi-VN-HoaiMyNeural'
build('edge-hoaimy', edge)

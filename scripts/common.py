# Shared helper: read paragraphs, join synthesized pieces with 0.5 s silence, save MP3 128k.
import os, subprocess, time
import numpy as np, soundfile as sf

JOB = '/content/job2'
PARAS = [l.strip() for l in open(f'{JOB}/test.txt', encoding='utf-8') if l.strip()]
REF_WAV = f'{JOB}/nu-calm.wav'
REF_TXT = open(f'{JOB}/nu-calm.txt', encoding='utf-8').read().strip()


def render(name, synth, sr):
    """synth(paragraph) -> float32 mono array at sample rate sr."""
    t0, pieces = time.time(), []
    for p in PARAS:
        a = np.asarray(synth(p), dtype=np.float32).reshape(-1)
        pieces += [a, np.zeros(int(sr * 0.5), dtype=np.float32)]
    audio = np.concatenate(pieces)
    gen = time.time() - t0
    wav = f'{JOB}/out/{name}.wav'
    sf.write(wav, audio, sr)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', wav, '-b:a', '128k', f'{JOB}/out/{name}.mp3'], check=True)
    os.remove(wav)
    dur = len(audio) / sr
    line = f'{name}\taudio={dur:.1f}s\tgen={gen:.1f}s\trtf={gen / dur:.2f}\tsr={sr}'
    print(line, flush=True)
    open(f'{JOB}/out/timings.tsv', 'a').write(line + '\n')

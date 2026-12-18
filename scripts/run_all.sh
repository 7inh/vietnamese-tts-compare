#!/usr/bin/env bash
# Runs on the Colab VM (started in background by start.py). Each engine gets its own uv venv; log -> /content/job2/run.log
cd /content/job2
mkdir -p out
pip install -q uv
step() { echo "=== $1 $(date +%T)"; }
venv() { [ -x /content/venv-$1/bin/python ] || { uv venv -q --python ${2:-3.12} /content/venv-$1; uv pip install -q -p /content/venv-$1/bin/python ${@:3}; }; }

step piper;  venv piper 3.12 piper-tts huggingface_hub soundfile numpy && /content/venv-piper/bin/python gen/gen_piper.py
step mms;    python gen/gen_mms.py
step zero;   venv zero 3.12 zerotts soundfile numpy && /content/venv-zero/bin/python gen/gen_zero.py
step vieneu; venv vieneu 3.12 'vieneu[legacy]' torch soundfile && /content/venv-vieneu/bin/python gen/gen_vieneu.py
step f5;     python gen/gen_f5.py
step done

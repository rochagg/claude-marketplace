#!/bin/zsh
# Roda um script Python da skill num ambiente próprio com numpy (criado na primeira vez, em ~/.cache/video-motion/venv).
# Uso: py.sh mixar.py mix.json saida.wav
V="$HOME/.cache/video-motion/venv"
if [ ! -x "$V/bin/python" ]; then
  python3 -m venv "$V" && "$V/bin/pip" install -q numpy || { echo "não consegui preparar o Python com numpy"; exit 1; }
fi
D="${0:A:h}"; F="$1"; shift
[ -f "$F" ] || F="$D/$F"
exec "$V/bin/python" "$F" "$@"

#!/bin/zsh
# Trata voz gravada no celular: tira grave de manuseio, reduz ruído, dá presença, comprime e normaliza.
# Uso: tratar_voz.sh entrada.(m4a|wav|mp3) saida.wav
ffmpeg -v error -y -i "$1" -ac 1 -ar 48000 -af \
"highpass=f=80,afftdn=nf=-28:tn=1,equalizer=f=220:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.0:g=2.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=7" \
"$2" && echo "ok $2"

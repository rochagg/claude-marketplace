#!/bin/zsh
# Versão leve para subir em Reels/Stories/TikTok/Shorts: H.264 high, 30 fps, AAC 48 kHz, -14 LUFS, faststart.
# Uso: exportar_redes.sh master.mp4 [saida.mp4] [crf=24]
IN="$1"; OUT="${2:-${1%.*}-upload.mp4}"; CRF="${3:-24}"
ffmpeg -v error -y -i "$IN" -r 30 -c:v libx264 -profile:v high -preset slow -crf "$CRF" -pix_fmt yuv420p \
  -af "loudnorm=I=-14:TP=-1:LRA=9" -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$OUT" \
  && ls -lh "$OUT" | awk '{print "ok", $NF, $5}'

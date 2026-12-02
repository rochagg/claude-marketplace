#!/bin/zsh
# Uma imagem com 1 quadro por segundo do vídeo (para revisar ritmo, quadros vazios e zonas seguras).
# Lê-se da esquerda para a direita, de cima para baixo: cada quadrinho é 1 segundo.
# Uso: contact_sheet.sh video.mp4 [saida.jpg] [colunas=8]
IN="$1"; OUT="${2:-${1%.*}-sheet.jpg}"; COLS="${3:-8}"
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN"); N=${DUR%.*}; N=$((N+1)); ROWS=$(( (N + COLS - 1) / COLS ))
VF="fps=1,scale=216:-1"
# carimbo do tempo só se o ffmpeg tiver o filtro drawtext
ffmpeg -hide_banner -filters 2>/dev/null | grep -q " drawtext " && VF="$VF,drawtext=text='%{pts\:hms}':x=6:y=6:fontsize=16:fontcolor=white:box=1:boxcolor=black@0.6"
ffmpeg -v error -y -i "$IN" -vf "$VF,tile=${COLS}x${ROWS}:padding=4:color=gray" -frames:v 1 "$OUT" && echo "ok $OUT"

"""Masterização final com prioridade da voz.

Aplica ganho por trecho: onde não há narração, música e efeitos voltam ao nível aprovado;
onde há narração, a voz fica acima dos efeitos. Transições suaves (150 ms) e limitador no fim.

Uso: python3 master_voz.py video.mp4 narracao.wav saida.mp4 [ganho_sem_voz_dB] [ganho_com_voz_dB]
"""
import os
import subprocess
import sys
import wave

import numpy as np

SR = 48000
if len(sys.argv) < 4:
    sys.exit(__doc__)
video, voz_wav, saida = sys.argv[1:4]
g_sem = float(sys.argv[4]) if len(sys.argv) > 4 else 12.0
g_com = float(sys.argv[5]) if len(sys.argv) > 5 else 2.5


def ler(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


x = ler(video)
voz = ler(voz_wav)
voz = np.pad(voz, (0, max(0, len(x) - len(voz))))[: len(x)]

# onde há voz (janelas de 20 ms), com folga de 120 ms antes e depois
w = int(0.02 * SR)
n = len(x) // w
rms = np.sqrt(np.mean(voz[: n * w].reshape(n, w) ** 2, axis=1))
ativo = (rms > 0.01).astype(float)
folga = 6
ativo = np.convolve(ativo, np.ones(2 * folga + 1), "same") > 0
# suavização ~150 ms
k = np.hanning(15)
k /= k.sum()
env = np.convolve(ativo.astype(float), k, "same")
env = np.pad(np.repeat(env, w), (0, len(x) - n * w), mode="edge")
ganho_db = g_sem + (g_com - g_sem) * env
y = x * 10 ** (ganho_db / 20)

tmp = saida + ".wav"
with wave.open(tmp, "wb") as f:
    f.setnchannels(1)
    f.setsampwidth(2)
    f.setframerate(SR)
    f.writeframes((np.clip(y / 4, -1, 1) * 32767).astype(np.int16).tobytes())  # -12 dB de folga até o limitador

subprocess.run(
    ["ffmpeg", "-v", "error", "-y", "-i", video, "-i", tmp, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
     "-af", "volume=12dB,alimiter=limit=0.84:attack=2:release=60:level=disabled", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", saida],
    check=True,
)
os.remove(tmp)

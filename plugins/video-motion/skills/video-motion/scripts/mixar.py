"""Mixagem: narração + música com ducking + efeitos sonoros, a partir de um arquivo de tempos.

Uso: python3 mixar.py mix.json saida.wav

mix.json:
{
  "total": 32.0,
  "atempo": 1.04,                                   # opcional, aplicado às falas
  "falas": [{"arquivo": "voz/hook-a.mp3", "em": 0.1}, ...],
  "musicas": [{"arquivo": "musica/tensa.mp3", "offset": 12.0, "em": 0, "ate": 9.8, "ganho": 0.5, "fade_ini": 0.3, "fade_fim": 0.2},
              {"arquivo": "musica/animada.mp3", "em": 9.8, "ganho": 0.45, "fade_fim": 1.4}],
  "efeitos": [{"arquivo": "sfx/whoosh.mp3", "em": 9.6, "ganho": 0.6}, ...],
  "ducking_db": -10
}
Os caminhos são relativos à pasta do mix.json. Precisa de ffmpeg e numpy.
"""
import json, os, subprocess, sys, wave
import numpy as np

SR = 48000


def decode(path, offset=0.0, dur=None, af=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(offset), "-i", path]
    if dur:
        cmd += ["-t", str(dur)]
    if af:
        cmd += ["-af", af]
    cmd += ["-f", "f32le", "-ac", "1", "-ar", str(SR), "-"]
    return np.frombuffer(subprocess.run(cmd, check=True, capture_output=True).stdout, np.float32).astype(np.float64)


def add(buf, sig, at):
    i = int(at * SR); j = min(len(buf), i + len(sig))
    if 0 <= i < len(buf):
        buf[i:j] += sig[: j - i]


def fade(sig, a=0.0, b=0.0):
    sig = sig.copy(); na, nb = int(a * SR), int(b * SR)
    if na: sig[:na] *= np.linspace(0, 1, na)
    if nb: sig[-nb:] *= np.linspace(1, 0, nb)
    return sig


def trim(x, thresh_db=-42):
    win = int(0.01 * SR); n = len(x) // win
    if n == 0: return x
    rms = np.sqrt(np.mean(x[: n * win].reshape(n, win) ** 2, axis=1) + 1e-12)
    loud = np.where(20 * np.log10(rms) > thresh_db)[0]
    if not len(loud): return x
    return x[max(0, loud[0] * win - int(0.02 * SR)): min(len(x), (loud[-1] + 1) * win + int(0.06 * SR))]


def norm(x, peak=0.9):
    return x / (np.max(np.abs(x)) + 1e-9) * peak


def duck(voice, depth_db):
    win = int(0.02 * SR); n = len(voice) // win
    rms = np.sqrt(np.mean(voice[: n * win].reshape(n, win) ** 2, axis=1))
    active = (rms > 0.01).astype(float); env = np.zeros_like(active)
    for k in range(len(active)):
        prev = env[k - 1] if k else 0
        env[k] = prev + (active[k] - prev) * (0.45 if active[k] > prev else 0.07)
    env = np.pad(np.repeat(env, win), (0, len(voice) - n * win), mode="edge")
    return 1 - env * (1 - 10 ** (depth_db / 20))


def main(cfg_path, saida):
    base = os.path.dirname(os.path.abspath(cfg_path)); c = json.load(open(cfg_path))
    N = int(c["total"] * SR); P = lambda f: os.path.join(base, f)
    voz = np.zeros(N)
    af = f'atempo={c["atempo"]}' if c.get("atempo") else None
    for f in c.get("falas", []):
        add(voz, trim(decode(P(f["arquivo"]), af=af)), f["em"])
    voz = norm(voz, 0.9) if np.any(voz) else voz
    mus = np.zeros(N)
    for m in c.get("musicas", []):
        dur = (m.get("ate", c["total"]) - m.get("em", 0))
        s = norm(decode(P(m["arquivo"]), m.get("offset", 0), dur), 0.85)
        add(mus, fade(s, m.get("fade_ini", 0.3), m.get("fade_fim", 0.2)) * m.get("ganho", 0.5), m.get("em", 0))
    sfx = np.zeros(N)
    for e in c.get("efeitos", []):
        add(sfx, norm(decode(P(e["arquivo"])), 0.9) * e.get("ganho", 0.5), e["em"])
    mix = voz + mus * duck(voz, c.get("ducking_db", -10)) + sfx
    mix = np.clip(mix / max(1.0, np.max(np.abs(mix)) / 0.95), -1, 1)
    with wave.open(saida, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    print("ok", saida, round(N / SR, 2), "s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

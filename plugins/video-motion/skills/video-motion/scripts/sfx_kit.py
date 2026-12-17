"""Kit de efeitos sonoros variados (ver references/efeitos-sonoros.md).

A chave da ElevenLabs vem de ELEVENLABS_API_KEY ou de ~/.config/elevenlabs.key (nunca é impressa).

Uso (rode com scripts/py.sh):
  sfx_kit.py buscar <categoria> [n]
      lista efeitos da Mixkit da categoria (id e título). Ex.: paper, click, whoosh, typewriter, coin, bell.
  sfx_kit.py baixar <id> <pasta> [nome]
      baixa o efeito da Mixkit pelo id (mp3) para <pasta>/<nome>.mp3
  sfx_kit.py gerar <prompts.json> <pasta>
      gera efeitos na ElevenLabs (POST /v1/sound-generation).
      prompts.json = [{"nome": "papel/deslize", "texto": "single soft paper card sliding on a desk, close mic, dry",
                       "duracao": 0.8, "variacoes": 3, "influencia": 0.5}, ...]
  sfx_kit.py variar <arquivo> [n]
      cria n variantes (tom ±1 a 3 semitons, brilho e volume diferentes) ao lado do original: nome-v1.mp3...
  sfx_kit.py catalogo <pasta>
      mede cada arquivo (duração, pico em segundos, nível) e grava <pasta>/sfx-mapa.json agrupado por categoria
      (a categoria é a subpasta). Use o "pico" para alinhar o ápice do som ao quadro do evento.
"""
import html
import json
import os
import re
import subprocess
import sys
import urllib.request

import numpy as np

UA = {"User-Agent": "Mozilla/5.0"}


def chave():
    k = os.environ.get("ELEVENLABS_API_KEY")
    if not k:
        p = os.path.expanduser("~/.config/elevenlabs.key")
        if not os.path.exists(p):
            sys.exit("Sem chave: defina ELEVENLABS_API_KEY ou crie ~/.config/elevenlabs.key")
        k = open(p).read().strip()
    return k


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read()


def buscar(cat, n=20):
    for url in (f"https://mixkit.co/free-sound-effects/{cat}/", f"https://mixkit.co/free-sound-effects/discover/{cat}/"):
        try:
            s = get(url).decode("utf8", "ignore")
        except Exception:
            continue
        titulos = [html.unescape(t.strip()) for t in re.findall(r"item-grid-card__title[^>]*>\s*([^<]+)<", s)]
        ids = list(dict.fromkeys(re.findall(r"assets\.mixkit\.co/active_storage/sfx/(\d+)/", s)))
        if titulos:
            for t, i in list(zip(titulos, ids))[: int(n)]:
                print(f"{i:>6}  {t}")
            print(f"\n(fonte: {url} · licença livre Mixkit, uso comercial)")
            return
    sys.exit(f"A Mixkit não tem resultados para '{cat}'. Tente um termo vizinho (ex.: paper, click, bell) ou gere o som com 'gerar' (ElevenLabs).")


def baixar(i, pasta, nome=None):
    os.makedirs(pasta, exist_ok=True)
    destino = os.path.join(pasta, f"{nome or i}.mp3")
    open(destino, "wb").write(get(f"https://assets.mixkit.co/active_storage/sfx/{i}/{i}-preview.mp3"))
    print("ok", destino)


def gerar(arq, pasta):
    k = chave()
    for p in json.load(open(arq)):
        for v in range(int(p.get("variacoes", 3))):
            corpo = {"text": p["texto"], "duration_seconds": p.get("duracao", 1.0), "prompt_influence": p.get("influencia", 0.5)}
            req = urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation", data=json.dumps(corpo).encode(),
                                         headers={"xi-api-key": k, "Content-Type": "application/json"})
            destino = os.path.join(pasta, f"{p['nome']}-{v + 1}.mp3")
            os.makedirs(os.path.dirname(destino), exist_ok=True)
            open(destino, "wb").write(urllib.request.urlopen(req, timeout=120).read())
            print("ok", destino)
    print("Anote os prompts em creditos.txt (ElevenLabs Sound Effects, plano com licença comercial).")


def variar(arq, n=3):
    base, _ = os.path.splitext(arq)
    # (semitons, brilho em dB acima de 4 kHz, volume em dB): variações pequenas e diferentes entre si
    receitas = [(1.5, 2, -1), (-2, -3, 0), (3, 1, -2), (-1, 3, 1), (2.5, -2, -1)]
    sr = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate",
                             "-of", "csv=p=0", arq], capture_output=True, text=True).stdout.strip().split(",")[0] or 44100)
    for k in range(int(n)):
        st, brilho, vol = receitas[k % len(receitas)]
        f = 2 ** (st / 12)
        af = f"asetrate={int(sr * f)},aresample={sr},atempo={1 / f:.5f},highshelf=f=4000:g={brilho},volume={vol}dB,alimiter=limit=0.95:level=disabled"
        destino = f"{base}-v{k + 1}.mp3"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", arq, "-af", af, "-ar", str(sr), destino], check=True)
        print("ok", destino, f"({st:+} st, brilho {brilho:+} dB, {vol:+} dB)")


def medir(arq):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", arq, "-ac", "1", "-ar", "22050", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32)
    if not len(x):
        return 0, 0, -99
    j = 220  # janelas de 10 ms
    n = max(1, len(x) // j)
    rms = np.sqrt(np.mean(x[: n * j].reshape(n, j) ** 2, axis=1)) if len(x) >= j else np.array([np.sqrt(np.mean(x ** 2))])
    pico = int(np.argmax(rms)) * 0.01
    nivel = 20 * np.log10(np.max(np.abs(x)) + 1e-9)
    return round(len(x) / 22050, 3), round(pico, 3), round(float(nivel), 1)


def catalogo(pasta):
    cats = {}
    for raiz, _, arquivos in os.walk(pasta):
        for a in sorted(arquivos):
            if not a.lower().endswith((".mp3", ".wav", ".ogg", ".m4a")):
                continue
            caminho = os.path.join(raiz, a)
            cat = os.path.relpath(raiz, pasta)
            cat = "geral" if cat == "." else cat.replace(os.sep, "/")
            dur, pico, nivel = medir(caminho)
            cats.setdefault(cat, []).append({"arquivo": os.path.relpath(caminho, os.path.dirname(os.path.abspath(pasta))), "duracao": dur, "pico": pico, "nivel_dbfs": nivel})
    destino = os.path.join(pasta, "sfx-mapa.json")
    json.dump({"categorias": cats}, open(destino, "w"), ensure_ascii=False, indent=1)
    for c, itens in cats.items():
        print(f"{c}: {len(itens)} arquivo(s)" + ("  ⚠ menos de 3 variantes" if len(itens) < 3 else ""))
    print("ok", destino)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    cmd, args = sys.argv[1], sys.argv[2:]
    {"buscar": buscar, "baixar": baixar, "gerar": gerar, "variar": variar, "catalogo": catalogo}.get(cmd, lambda *a: sys.exit(__doc__))(*args)

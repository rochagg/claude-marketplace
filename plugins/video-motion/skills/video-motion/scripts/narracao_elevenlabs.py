"""Narração com a ElevenLabs, uma fala por arquivo.

A chave vem de ELEVENLABS_API_KEY ou de ~/.config/elevenlabs.key (nunca é impressa).

Uso:
  python3 narracao_elevenlabs.py vozes
      lista as vozes da conta (id, nome, rótulos)
  python3 narracao_elevenlabs.py gerar falas.json pasta_saida [--versoes 2] [--modelo eleven_v3]
      falas.json = {"voz": "<voice_id>", "falas": [{"id": "hook", "tag": "[excited]", "texto": "..."}, ...]}
      gera pasta_saida/<id>-a.mp3, <id>-b.mp3 ... (tags de emoção só no modelo eleven_v3)
"""
import json, os, sys, urllib.request

API = "https://api.elevenlabs.io"


def chave():
    k = os.environ.get("ELEVENLABS_API_KEY")
    if not k:
        p = os.path.expanduser("~/.config/elevenlabs.key")
        if not os.path.exists(p):
            sys.exit("Sem chave: defina ELEVENLABS_API_KEY ou crie ~/.config/elevenlabs.key")
        k = open(p).read().strip()
    return k


def req(path, body=None, accept="application/json"):
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(API + path, data=data, method="POST" if data else "GET",
                               headers={"xi-api-key": chave(), "Content-Type": "application/json", "Accept": accept})
    with urllib.request.urlopen(r, timeout=300) as resp:
        return resp.read()


def vozes():
    for v in json.loads(req("/v1/voices"))["voices"]:
        rot = ", ".join(f"{k}={x}" for k, x in (v.get("labels") or {}).items())
        print(v["voice_id"], "|", v["name"], "|", rot)


def gerar(arq, saida, versoes=2, modelo="eleven_v3"):
    cfg = json.load(open(arq))
    os.makedirs(saida, exist_ok=True)
    for f in cfg["falas"]:
        texto = f["texto"] if modelo != "eleven_v3" or not f.get("tag") else f'{f["tag"]} {f["texto"]}'
        for i in range(versoes):
            destino = os.path.join(saida, f'{f["id"]}-{"abcdefgh"[i]}.mp3')
            corpo = {"text": texto, "model_id": modelo,
                     "voice_settings": {"stability": 0.4 if modelo == "eleven_v3" else 0.45, "similarity_boost": 0.8}}
            open(destino, "wb").write(req(f'/v1/text-to-speech/{cfg["voz"]}?output_format=mp3_44100_192', corpo, "audio/mpeg"))
            print("ok", destino)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "vozes":
        vozes()
    elif a[0] == "gerar":
        v = int(a[a.index("--versoes") + 1]) if "--versoes" in a else 2
        m = a[a.index("--modelo") + 1] if "--modelo" in a else "eleven_v3"
        gerar(a[1], a[2], v, m)

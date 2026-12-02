"""Tempo de cada palavra da narração (ElevenLabs forced alignment), para legendas palavra a palavra.

Uso: python3 alinhar_palavras.py narracao.wav texto.txt palavras.json
Saída: [{"w": "palavra", "s": inicio_seg, "e": fim_seg}, ...]
A chave vem de ELEVENLABS_API_KEY ou de ~/.config/elevenlabs.key.
"""
import json, os, sys, uuid, urllib.request

if len(sys.argv) < 4:
    sys.exit(__doc__)
audio, texto_arq, saida = sys.argv[1:4]
k = os.environ.get("ELEVENLABS_API_KEY") or open(os.path.expanduser("~/.config/elevenlabs.key")).read().strip()
texto = open(texto_arq, encoding="utf-8").read().strip()
b = uuid.uuid4().hex
corpo = (f"--{b}\r\nContent-Disposition: form-data; name=\"text\"\r\n\r\n{texto}\r\n"
         f"--{b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"n.wav\"\r\nContent-Type: audio/wav\r\n\r\n").encode()
corpo += open(audio, "rb").read() + f"\r\n--{b}--\r\n".encode()
r = urllib.request.Request("https://api.elevenlabs.io/v1/forced-alignment", data=corpo, method="POST",
                           headers={"xi-api-key": k, "Content-Type": f"multipart/form-data; boundary={b}"})
words = json.loads(urllib.request.urlopen(r, timeout=300).read())["words"]
out = [{"w": w["text"].strip(), "s": round(w["start"], 3), "e": round(w["end"], 3)} for w in words if w["text"].strip()]
json.dump(out, open(saida, "w"), ensure_ascii=False)
print(len(out), "palavras;", " ".join(f'{x["w"]}@{x["s"]}' for x in out[:4]), "…")

# Scripts da skill video-motion

Os scripts em Python rodam pelo `py.sh`, que cria sozinho (na primeira vez) um Python com numpy em `~/.cache/video-motion/venv`.

| Script | Para quê | Uso |
|---|---|---|
| `narracao_elevenlabs.py` | listar vozes / gerar falas (2 versões cada) | `py.sh narracao_elevenlabs.py vozes` · `py.sh narracao_elevenlabs.py gerar falas.json voz/` |
| `alinhar_palavras.py` | tempo de cada palavra para legendas | `py.sh alinhar_palavras.py narracao.wav texto.txt palavras.json` |
| `tratar_voz.sh` | limpar voz gravada no celular | `tratar_voz.sh gravacao.m4a voz.wav` |
| `sfx_kit.py` | kit de efeitos variados: buscar/baixar na Mixkit, gerar na ElevenLabs, criar variantes, catalogar com o pico | `py.sh sfx_kit.py buscar paper` · `baixar <id> <pasta>` · `gerar prompts.json <pasta>` · `variar arq.mp3 3` · `catalogo <pasta>` |
| `mixar.py` | voz + música com ducking + efeitos | `py.sh mixar.py mix.json mix.wav` (formato no topo do arquivo) |
| `master_voz.py` | ganho por trecho (voz na frente) e limitador no vídeo final | `py.sh master_voz.py video.mp4 voz.wav final.mp4 [dB_sem_voz] [dB_com_voz]` |
| `exportar_redes.sh` | versão leve para Reels/TikTok (-14 LUFS, faststart) | `exportar_redes.sh master.mp4 [saida.mp4] [crf]` |
| `contact_sheet.sh` | 1 quadro por segundo numa imagem, para revisar | `contact_sheet.sh video.mp4 [saida.jpg] [colunas]` |
| `check_hyperframes.sh` | resumo dos avisos do `hyperframes check` | `check_hyperframes.sh <pasta-do-projeto>` |

Chave da ElevenLabs: `ELEVENLABS_API_KEY` ou `~/.config/elevenlabs.key`. Nunca imprima nem versione a chave.
Precisa de: ffmpeg/ffprobe, Python 3, Node (HyperFrames/Remotion).

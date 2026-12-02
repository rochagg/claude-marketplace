# Motores de animação

## Qual usar

| | HyperFrames (padrão) | Remotion |
|---|---|---|
| Linguagem | HTML + CSS + GSAP | React (TSX) |
| Melhor para | anúncios de cartões, letreiros, mockups 2D, iteração rápida | projeto que já usa Remotion, 3D (`@remotion/three`), interface de app recriada em componentes |
| Checagem | `npx hyperframes check --json`, `snapshot`, `render` | `npx remotion studio`, `npx remotion still`, `npx remotion render` |
| Skills | `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use` | `remotion:remotion-best-practices` (e as filhas: captions, multimedia, render, studio) |

Use o motor que o projeto já usa. Projeto novo sem preferência: HyperFrames.

## Organização (vale para os dois)

```
<projeto>/criativos/
  _build/                 geradores e scripts reaproveitáveis da marca
    lib.py / brand.ts     tokens da marca, fontes, cena-base e efeitos reutilizados
    narracao.py           falas por vídeo e geração de voz/trilha
  _assets/                logo, fontes, prints, capas (uma cópia só)
  <AAAA-MM-DD>-video-<tema>/
    roteiro.md  tempos.json  palavras.json  creditos.txt  REVIEW.md
    (projeto HyperFrames: index.html + compositions/ + assets/)
  exports/                mp4 final e versão leve
```

- **Uma cena por composição**, com id curto (`v9-hook`, `v9-carros`, `v9-cta`).
- **Gerador em Python** quando a série tem muitos vídeos parecidos: uma `lib.py` com a cena-base (fundo, grade, barra da marca), efeitos prontos (`words_in`, `slam`, `out`) e uma função por vídeo que só descreve o conteúdo. Mudou a marca? Muda num lugar só.
- **Tempos vêm do `tempos.json`** gerado pela voz. Nunca digite tempo solto na cena.
- Copy, cores e mídias trocáveis como variáveis, para o usuário editar sem mexer no código.

## HyperFrames: pontos que mais dão erro

- Todo elemento com tempo precisa de `class="clip"`, `data-start` e `data-duration`.
- Cada composição monta uma linha do tempo pausada e registra: `window.__timelines["<id>"] = tl`.
- Não ponha `transform` em CSS num elemento que o GSAP anima: coloque a rotação fixa num filho (`<i>`).
- Fontes fora das embutidas precisam de `@font-face` apontando para `assets/fonts/`.
- Caminhos de arquivo sempre a partir da raiz do projeto (`assets/...`).
- O quadro 0 não pode ficar vazio: o gancho já aparece no tempo 0.
- Rode `scripts/check_hyperframes.sh <pasta>` para um resumo dos avisos, sem repetição.

## Remotion: pontos que mais dão erro

- Animação só com `useCurrentFrame()` + `interpolate()`/`spring()`; nada de CSS animation ou `setTimeout`.
- Arquivo de marca único (`brand.ts`) com cores `C`, fontes `F`, curvas `EASE_*` e ajudantes (`p()` de progresso, `shake()` determinístico).
- Áudio por `<Audio>` com `startFrom`; o mix final pronto (`mix.wav`) entra como faixa única quando a mixagem foi feita fora.
- Componentes reaproveitáveis: `Phone`, `Screen`, `Headline`, `LegendaCinetica`, `TracoLuz`, `FilmGrain`, `Vignette`, `Tag`.
- Render: `npx remotion render <Composicao> out/<nome>.mp4 --codec h264 --crf 18`.

## Material de origem

- Páginas de PDF: `pdftoppm -r 150 -png arquivo.pdf pagina`.
- Gravação de tela do celular: converter para 30 fps, tirar o botão flutuante e borrar dados sensíveis (QR, PIX, nomes) antes de usar.
- Vídeo do iPhone em HDR: converter para SDR (`zscale`/`tonemap` no ffmpeg) para não ficar lavado nas redes.
- Imagem desfocada (antispoiler): gere com `ffmpeg -vf gblur=sigma=30` em vez de blur ao vivo.

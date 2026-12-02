# Motion: ritmo, movimento e acabamento

Para os princípios gerais (timing, easing, coreografia, princípios da Disney), carregue também a skill `motion-design`.

## Ritmo

- Algo muda na tela a cada **1,5 a 2,5 s** (entra texto, troca o plano, zoom, selo). Mais que 3 s parado, o dedo rola.
- Corte no tempo da voz e da música: a entrada de cada elemento cai na palavra que ele representa (use o alinhamento palavra a palavra).
- Música com BPM conhecido: 120 BPM a 30 fps = 1 batida a cada 15 quadros. Coloque cortes e "pops" na batida.
- A virada (problema → solução) merece um respiro: 4 a 8 quadros de tela escura ou um flash, com impacto sonoro.

## Curvas de movimento (easing)

| Uso | Curva |
|---|---|
| Entrada de texto e cartões | saída suave: `power3.out` / `cubic-bezier(0.16, 1, 0.3, 1)` |
| Transição entre cenas, câmera | `power2.inOut` / `cubic-bezier(0.65, 0, 0.35, 1)` |
| Saída de elemento | `power2.in`, rápida (0,15 a 0,2 s) |
| Carimbo, preço, selo | queda rápida e seca (`power4.in`) + tremida leve da câmera |
| Pop de confirmação | `back.out(1.7)` curtinho |

Durações: entrada 0,25 a 0,5 s; saída 0,15 a 0,25 s; movimento de câmera 0,6 a 1,2 s.

## Repertório de efeitos que funcionaram

- **Palavra a palavra com desfoque** (opacidade 0→1, blur 10→0 px, y 18→0, intervalo de 0,07 s entre palavras).
- **Carimbo (slam)**: entra em escala 2,6 → 1 com leve rotação, tremida de câmera de 12 quadros decaindo.
- **Pilha de cartões** com etiqueta e cadeado ("local só no guia"); etiquetas trocam de lado quando a imagem tem o objeto à esquerda.
- **Contador** de números (0 → 242) e **conta montando** (multiplicação que vira o prejuízo do mês).
- **Mapa/página desfocado** com pinos "?" e carimbo "SÓ NO GUIA" (antispoiler).
- **Varredura** (linha de luz passando sobre agenda/lista e marcando itens) + blocos que mudam de cor um a um.
- **Mockup 3D** de celular/notebook com a tela real, leve rotação e sombra; toque simulado com círculo que pulsa.
- **Notificação estilo iOS** descendo no topo do celular.
- **Punch-in** (zoom de 110 a 120% em 0,2 s) nas palavras-chave; no máximo um a cada 2 a 3 s.
- **Whip/giro** com whoosh para trocar de ambiente.
- **Traço de luz** na cor da marca que "liga" o próximo elemento.
- **Grade em perspectiva** rolando no chão, grão de filme, vinheta e pontinhos para dar profundidade ao fundo.
- **CTA**: botão grande na cor de acento, sombra sólida, seta ou dedo tocando, preço e garantia abaixo, logo animado no fim.

## Cuidados técnicos

- Tudo é função do tempo da linha do tempo (nada de `Math.random()` sem semente, relógio ou animação infinita): o render precisa sair igual toda vez.
- Não anime `left/top/width/height`; anime `x/y/scale/rotation/opacity`.
- Tremida de câmera determinística (seno/cosseno com decaimento), nunca aleatória.
- Filtros pesados (blur grande em tela cheia) deixam o render lento: aplique em elemento pequeno ou pré-renderize a imagem já desfocada com ffmpeg (`gblur`).
- Nas bibliotecas prontas: procure antes em `hyperframes-registry` (transições, títulos, legendas, gráficos, grão, glitch) em vez de fazer à mão.

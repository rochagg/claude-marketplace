# Direção de arte

## 1. Identidade visual (sempre a do cliente)

Procure nesta ordem e pare na primeira que responder:
1. `<projeto>/marca/` (tokens já salvos), manual de marca em PDF, `brand.md`, `design.md`, `DESIGN.md`.
2. Código do site ou da página de vendas: `tailwind.config.*`, variáveis CSS (`:root{--...}`), `theme.*`, arquivos de marca em TS (ex.: `brand.ts` com `C` e `F`).
3. Site publicado: leia o CSS e extraia cores e fontes reais.
4. Logo, capa do produto e posts publicados: leia a imagem e identifique as cores dominantes.
5. Pergunte ao usuário. Sem identidade nenhuma, proponha 2 direções (com 1 quadro de exemplo cada) e espere a escolha.

Monte um arquivo único de tokens e reutilize em todos os vídeos da marca:

```
fundo / fundo-2      (o escuro ou claro principal)
texto / texto-suave
acento-1             (a cor que mais identifica a marca: CTA, preço, destaque)
acento-2, acento-3   (apoio: selos, ícones, gradientes)
sucesso / alerta     (verde do "confirmado", vermelho do "perdido")
fonte-display        (títulos de impacto)
fonte-ui             (legenda, números, interface)
fonte-mono           (etiquetas, contadores; opcional)
```

Fontes: use os arquivos da marca (`@font-face` para `assets/fonts/`). Se a marca não tiver arquivo, escolha uma Google Font parecida e diga qual.

Contraste: texto grande ≥ 3:1, legenda ≥ 4,5:1 sobre o fundo real (inclusive sobre vídeo). Se a cor da marca não passar, use-a como fundo de selo, não como cor de texto.

## 2. Estilo (uma frase-conceito)

Defina o estilo em uma frase e siga em todas as cenas. Exemplos que funcionaram:
- **"Neon retrô de mapa de jogo"**: fundo roxo-noite, gradientes rosa/laranja/amarelo, grade em perspectiva rolando no chão, pontinhos, letreiro condensado com sombra sólida, carimbos.
- **"Estúdio escuro premium"**: palco preto com vinheta e grão de filme, traço de luz na cor da marca, mockups 3D de celular e notebook, tipografia larga em itálico.
- **"Pergaminho quadriculado"**: fundo claro com grade fina, interface do app em 3D, títulos técnicos, legenda limpa.
- **"Mundo de brinquedo 3D"**: salas isométricas, objetos com cara de miniatura, câmera passeando.

Combine o estilo com o posicionamento: premium pede menos elementos, mais respiro e movimento lento; popular e varejo pedem cor, preço grande e ritmo rápido; serviço profissional pede sobriedade, rosto e prova.

## 3. Zonas seguras (9:16, 1080×1920)

- **Topo:** 0 a 220 px ficam sob o nome do perfil e a barra de progresso. Nada importante.
- **Base:** 1420 a 1920 px ficam sob a legenda do anúncio e o botão. Só fundo.
- **Direita:** 900 a 1080 px ficam sob os ícones de curtir/comentar/compartilhar.
- **Área de conteúdo:** x 90–900, y 220–1420. Textos-chave e CTA no centro dessa área.
- Para 4:5 (1080×1350) e 1:1, margem mínima de 60 px; para 16:9, área de título de 80%.

## 4. Layout das cenas

- Cada cena é uma **pilha vertical centralizada**: bloco de texto + bloco visual, separados por ~40 px.
- **Texto nunca em cima do mockup** ou da tela do produto. Se precisar apontar algo, use seta, círculo de toque ou zoom.
- Mockups (celular, notebook, tablet, página) ocupam de 55% a 75% da largura.
- Uma ideia por cena. No máximo 2 cartões de texto ao mesmo tempo.
- Selos e etiquetas: "SEM RASTREADOR", "NOVO", "PLANO PRO", "SÓ NO GUIA". Curtos, em caixa alta, na cor de acento.

## 5. Legendas

- Palavra por palavra, sincronizadas com o alinhamento da voz (`audio.md`). Grupos de 2 a 4 palavras.
- Fonte grossa da marca, 64 a 90 px, com contorno ou sombra para ler sobre qualquer fundo. Nunca menor que 28 px nada que precise ser lido.
- Posição: terço do meio. A palavra em destaque (preço, número, benefício) muda para a cor de acento e ganha um "pop" de escala.
- Sempre legenda, mesmo com narração: a maioria assiste sem som.

## 6. Capas, selos fixos e avisos

- O quadro 0 é a capa: gancho legível + imagem forte.
- Produto não oficial ligado a marca de terceiros (jogo, time, celebridade): selo pequeno e fixo "Guia independente · sem vínculo com <marca>" e nenhum logo oficial de terceiros.
- Barra de progresso fina no topo (dentro da área segura) ajuda a segurar até o fim.

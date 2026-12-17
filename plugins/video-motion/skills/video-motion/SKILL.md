---
name: video-motion
description: Cria vídeos em motion design de nível profissional para anúncios e redes sociais (Reels, Stories, TikTok, Shorts, YouTube, feed) de qualquer negócio, digital ou físico (infoproduto, app/SaaS, loja, restaurante, clínica, escritório, evento). Conduz um briefing aprofundado, respeita a paleta, o design, o estilo e o posicionamento da marca, escreve roteiro de resposta direta, gera narração e trilha, anima em HyperFrames ou Remotion, mixa o áudio, revisa quadro a quadro e exporta pronto para subir. Use quando pedirem "vídeo em motion", "vídeo animado", "criativo em vídeo", "anúncio em vídeo", "reels animado", "vídeo de divulgação/lançamento/novidades", "VSL curta" ou um vídeo para Meta Ads, TikTok Ads ou YouTube.
---

# Vídeo em Motion (método de produção profissional)

Entrega um vídeo pronto para anunciar ou postar: briefing, roteiro aprovado, identidade visual aplicada, narração e trilha, animação, mixagem, revisão e arquivos finais.

O método foi destilado de duas séries de anúncios que deram certo: uma de infoproduto (guia digital de um game, 9 vídeos em HyperFrames) e outra de SaaS B2B (app de reservas para arenas esportivas, 9 vídeos em Remotion). Ele vale para qualquer nicho. **A marca é sempre a do cliente**: cores, fontes, tom e posicionamento saem do projeto dele, nunca de uma referência ou de um vídeo anterior.

Leia conforme a etapa:

| Etapa | Arquivo |
|---|---|
| Perguntas do briefing (obrigatório) | `references/briefing.md` |
| Roteiro, ganchos e formatos que convertem | `references/roteiro.md` |
| VSL de página em tipografia cinética (texto = voz, palavra por palavra) | `references/vsl-tipografia-cinetica.md` |
| Identidade visual, layout, zonas seguras, legendas | `references/direcao-de-arte.md` |
| Motion: ritmo, easing, transições, efeitos | `references/motion.md` |
| Voz, trilha e mixagem | `references/audio.md` |
| Efeitos sonoros variados, por ação e por nicho (paleta sonora) | `references/efeitos-sonoros.md` |
| Montagem em HyperFrames ou Remotion | `references/motores.md` |
| Revisão, políticas de anúncio e exportação | `references/revisao-e-entrega.md` |
| Outras skills que esta skill usa | `references/skills-integradas.md` |

## Regras que nunca mudam

1. **Briefing antes de tudo.** Não escreva roteiro sem as respostas obrigatórias de `briefing.md`. Pergunte em blocos curtos (no máximo 4 perguntas por vez, com opções sugeridas) e só o que o projeto não responder sozinho. Leia antes os arquivos do projeto: site, página de vendas, manual de marca, `marca/`, roteiros e vídeos anteriores.
2. **Identidade do cliente.** Paleta, fontes, logo, tom de voz e posicionamento vêm do projeto (ordem de busca em `direcao-de-arte.md`). Se não existir identidade, proponha 2 direções e espere a escolha. Grave os tokens em `<projeto>/marca/` para reutilizar.
3. **Coisas reais.** Mostre o produto de verdade: telas reais do app ou site, páginas reais do PDF, fotos reais do lugar e do produto, logo oficial. Recrie em motion só o que não existe; nesse caso, seja fiel à tela real e não invente função, preço, resultado ou depoimento.
4. **Nada vazio.** Toda imagem de apoio é real e licenciada (`imagens-gratis` ou material do cliente). Registre a fonte e a licença.
5. **Roteiro aprovado antes de animar**, a não ser que o usuário peça "faz tudo direto". Mostre a tabela Tempo | Visual | Narração | Texto na tela | Som.
6. **Prova e promessa sustentáveis.** Número, prazo, depoimento e "resultado" só com fonte do cliente. Sem afirmações que o Meta reprova (seção de políticas em `revisao-e-entrega.md`).
7. **Som variado e do nicho.** Cada tipo de ação (clique, cartão, transição, sucesso, logo) tem de 3 a 5 variantes em rodízio, todas escolhidas pelo mundo sonoro do nicho. Nenhum arquivo de efeito passa de 25% dos eventos (`references/efeitos-sonoros.md`).
8. **Revise vendo.** Antes de entregar, gere snapshots e contact sheet, assista ao vídeo inteiro e corrija: texto cortado, texto sobre mockup, zona segura, sincronia com a voz, áudio estourado.
9. **Salve no projeto do cliente**: `<projeto>/criativos/<AAAA-MM-DD>-video-<tema>/` com a fonte do vídeo, `roteiro.md`, áudio, `creditos.txt` e `exports/`. Nunca solto na Área de Trabalho nem só no scratchpad.
10. **Chaves e senhas** (ElevenLabs, Pexels etc.) vêm de arquivo local (`~/.config/...` ou `.env`). Nunca imprima, nunca coloque no código versionado.
11. **Explique como para leigo.** O usuário pode não ser programador: diga o que fez e o que precisa dele em linguagem simples, com analogias do dia a dia.

## Fluxo de produção

### 1. Diagnóstico (antes de perguntar)
Procure no projeto: identidade visual, oferta e preço, público, provas, roteiros e vídeos anteriores, e o que já funcionou. Diga ao usuário em 3 a 5 linhas o que encontrou.

### 2. Briefing
Siga `references/briefing.md`. Bloco 1 (obrigatório): objetivo, oferta, público e nível de consciência, plataforma e formato, CTA. Os demais blocos você pergunta só se faltar algo. Termine com um **resumo do briefing** de uma tela para o usuário confirmar.

### 3. Estratégia e roteiro
Com `references/roteiro.md`:
- Proponha **3 ângulos diferentes** (por exemplo: dor, curiosidade e prova), cada um com gancho dos 3 primeiros segundos, e recomende um.
- Escreva o roteiro do escolhido: tabela por cena com tempo, visual, narração, texto na tela e som. Leia a narração em voz alta de cabeça: cerca de 2,5 a 3 palavras por segundo.
- Escreva também o texto do anúncio (texto principal, título, descrição e botão) quando for para tráfego pago.

### 4. Direção de arte
Com `references/direcao-de-arte.md`: tokens da marca, fontes, estilo visual (uma frase-conceito, como "neon retrô de mapa de jogo" ou "estúdio escuro premium com vermelho da marca"), zonas seguras da plataforma e o sistema de legendas. Se houver dúvida de estilo, mostre 2 quadros-chave (snapshot da cena 1) antes de animar o resto.

### 5. Material
- Capturas reais: gravação de tela (Mac: QuickTime; iPhone: gravação de tela), páginas de PDF (`pdftoppm -r 150`), telas do site (`playwright-cli`/`agent-browser`).
- Apoio: `imagens-gratis` (foto e vídeo com licença comercial).
- Limpeza: borrar dados sensíveis (QR, PIX, nome de cliente), tirar botão flutuante do iPhone, converter HDR para SDR, normalizar para 30 fps.

### 6. Voz e trilha
Com `references/audio.md`: narração (voz real do cliente, voz clonada ou voz de IA com tags de emoção), alinhamento palavra a palavra para as legendas, trilha (biblioteca livre ou gerada) e efeitos sonoros em cada ação visível. Gere a voz **antes** de animar: os tempos da cena saem da voz.

**Efeitos sonoros:** siga `references/efeitos-sonoros.md`. Monte uma **paleta sonora do nicho** com 3 a 5 variantes por tipo de ação (`scripts/sfx_kit.py`) e faça rodízio. Nunca use o mesmo arquivo em todos os cliques, cartões ou transições.

### 7. Animação
Com `references/motores.md` e `references/motion.md`. Escolha:
- **HyperFrames** (padrão): HTML + GSAP, rápido de iterar, `check` e `snapshot` automáticos. Carregue as skills `hyperframes`, `hyperframes-cli` e `hyperframes-registry`.
- **Remotion** (React): quando o projeto já usa Remotion, quando há muito 3D (`@remotion/three`) ou componentes de interface reaproveitados. Carregue `remotion:remotion-best-practices`.

Uma cena por arquivo/composição, tempos lidos de um `tempos.json` gerado pela voz, e paleta/fontes num arquivo único de marca.

### 8. Mixagem
Voz na frente; música 8 a 12 dB abaixo quando há fala (ducking); efeitos alinhados ao quadro; masterização final em torno de -14 LUFS e pico de -1 dBTP. Scripts prontos em `scripts/` (veja `scripts/LEIA-ME.md`; os de Python rodam com `scripts/py.sh`, que prepara o numpy sozinho).

### 9. Revisão
Com `references/revisao-e-entrega.md`: checagem automática, snapshots das cenas, contact sheet, conferência das zonas seguras e escuta do áudio. Escreva `REVIEW.md` com o que foi corrigido.

### 10. Entrega
Render 1080×1920 a 30 fps (ou o formato pedido), versão leve para upload (`scripts/exportar_redes.sh`), capa/thumbnail, texto do anúncio e créditos. Mostre a prévia ao usuário. Publicar ou subir em gerenciador de anúncios **só com o OK explícito dele**.

## Entregáveis

- `exports/<nome>.mp4` (master) e `exports/<nome>-upload.mp4` (leve, para redes)
- Variações quando fizer sentido: 9:16 (Reels/Stories/TikTok), 4:5 (feed), 1:1, 16:9 (YouTube)
- `roteiro.md` com o roteiro final, a narração e o texto do anúncio
- `creditos.txt` com imagens, músicas e efeitos usados e suas licenças
- `REVIEW.md` com a revisão
- Um resumo em linguagem simples: o que o vídeo faz, por que deve funcionar e o que testar depois (outro gancho, outra voz, outro CTA)

# VSL em tipografia cinética (o texto na tela é a voz)

Formato de VSL curta (45 a 90 s) para dentro da página de vendas, e versão de 30 a 45 s para anúncio. Funciona muito bem para app, mapa, guia, curso, SaaS e qualquer produto que dê para mostrar em tela. Parece produção cara, mas é feito com uma cena-base e muitas camadas.

## Espinha da narração (cerca de 2,8 palavras/s, frases curtas, pausa de 0,3 a 0,5 s)

| % do vídeo | Bloco | Função |
|---|---|---|
| 0–13% | Imagina… | Desejo concreto + lista rápida do que a pessoa quer + a dor (tempo, dinheiro, frustração) |
| 13–23% | Apresento | Nome do produto + o que é em uma frase + o número principal |
| 23–34% | Inventário | Lista rápida do que tem dentro (cada item com um ícone) |
| 34–51% | É simples | Pergunta retórica → "é simples" → 2 mini-demos em pergunta/resposta |
| 51–64% | Bônus | Área exclusiva, extra, atualização |
| 64–72% | Contraste | "Enquanto os outros…, você…" |
| 72–81% | Emoção | "Pensa comigo…" + horas × segundos (ou antes × depois) |
| 81–89% | Resumo | 3 benefícios em checklist |
| 89–100% | CTA + slogan | Preço, garantia, gesto ("clica no botão aqui embaixo") e frase curta de fechamento |

Erros comuns nesse formato, que você deve corrigir: VSL sem **prova**, sem **preço**, sem **garantia** e com promessa vaga ("milhares de…"). Sempre inclua número real, prova do cliente, preço e garantia.

## Edição

1. **Legenda palavra por palavra = a narração.** Use `palavras.json` (de `scripts/alinhar_palavras.py`). A linha fica pequena (cerca de 3% da altura) e na cor neutra; a **palavra-chave** de cada frase sai 2 a 3× maior, na cor de acento da marca, numa linha própria. Entrada de cada palavra: opacidade 0→1 + blur 8→0 px + y 10→0 em 0,18 s, no `s` da palavra.
2. **Uma cena-base contínua** com a identidade (luzes, gradiente, grão, padrão da marca) em movimento lento o vídeo inteiro. Troque o conteúdo por cima com blur/fade, quase sem corte seco (no máximo 4 a 6 cortes em 90 s).
3. **Cor com significado:** uma cor para dor/perda (normalmente vermelho), a cor da marca para solução, neutro para o resto. Não misture.
4. **Produto real em mockup** (navegador ou celular) com **cursor animado**: clica, liga filtro, digita na busca, mostra o resultado. Cartões de notificação flutuando ao lado ("Item encontrado · agora").
5. **Barra de ícones que acendem em fila** quando a voz lista categorias/itens.
6. **Contador** correndo (tempo perdido, dinheiro perdido) na cor da dor; depois um **comparativo lado a lado** ("os outros" com cronômetro × o produto resolvendo).
7. **Checklist** que se marca item a item no resumo.
8. **Botão de CTA desenhado + cursor clicando + seta para baixo**, apontando para o botão real da página.
9. **Logo que se escreve/acende** na abertura do nome e no fechamento.
10. Imagem de ambiente (gameplay, local, produto) só escurecida e por trás do texto, nos trechos de desejo e emoção. Use só material licenciado ou do cliente.

## Áudio

- Voz única, tom calmo-animado (sem gritar). Uma fala por bloco.
- **Trilha 16 a 20 dB abaixo da voz** neste formato (a voz conduz tudo); efeitos sonoros discretos, só em clique, pin, contador e logo.
- Master −14 LUFS, pico −1 dBTP; faixa dinâmica curta (3 a 5 LU).

## Página

- Para VSL na página: player que começa mudo com "Clique para ouvir"; o botão de compra logo abaixo do vídeo.
- Ideia forte: mostrar uma **prévia do produto trancada** (itens com cadeado e quantidade) ao redor do vídeo.
- Exporte 16:9 para a página e recorte 9:16 (30 a 45 s: Imagina → Apresento → É simples → CTA) para anúncio.

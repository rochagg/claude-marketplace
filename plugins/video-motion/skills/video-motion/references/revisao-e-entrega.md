# Revisão, políticas e entrega

## Revisão (antes de mostrar ao cliente)

1. **Checagem automática** (HyperFrames: `scripts/check_hyperframes.sh`; Remotion: sem erros no studio). Corrija todos os erros e avalie cada aviso.
2. **Snapshots** de cada cena no meio e no fim (`npx hyperframes snapshot` ou `npx remotion still`). Olhe cada um.
3. **Contact sheet** do vídeo inteiro (`scripts/contact_sheet.sh video.mp4`): uma imagem com 1 quadro a cada segundo, para ver o ritmo e achar quadros vazios.
4. **Assista ao vídeo inteiro com som**, uma vez como cliente e uma como revisor.
5. Escreva `REVIEW.md` com o que foi encontrado e corrigido.

### Checklist

- [ ] Quadro 0 tem gancho legível (é a capa).
- [ ] Nada importante fora da área segura (y 220–1420, x 90–900 no 9:16).
- [ ] Nenhum texto em cima do mockup ou da tela do produto; nada cortado na borda.
- [ ] Legenda sincronizada com a voz (no máximo 2 quadros de diferença).
- [ ] Toda mudança visual tem som; nenhum som sem motivo.
- [ ] Efeitos variados: de 3 a 5 variantes por tipo de ação, nenhum arquivo acima de 25% dos eventos, nenhuma repetição seguida, sons que combinam com o nicho e com a trilha (`efeitos-sonoros.md`, seção 7).
- [ ] Voz entendível no alto-falante do celular; sem estouro (pico ≤ -1 dBTP).
- [ ] Cores, fontes e logo exatamente da marca. Preço, nome do produto e CTA corretos.
- [ ] Nenhum dado sensível (cliente, telefone, QR, PIX, e-mail) visível.
- [ ] Nenhuma imagem/música sem licença registrada em `creditos.txt`.
- [ ] Spoilers escondidos quando o produto é a informação.
- [ ] Último quadro: CTA + marca, segurando ao menos 1,5 s.

## Políticas de anúncio (Meta, TikTok, YouTube)

- **Violência**, armas apontadas para pessoas, sangue, drogas: corte, mesmo sendo jogo ou ficção. "Matar alguém" na narração reprova.
- **Marcas de terceiros**: produto não oficial não usa logo oficial e mostra o aviso "independente / sem vínculo".
- **Atributos pessoais**: não diga "Você está acima do peso?", "Você tem dívidas?". Fale da situação, não da pessoa.
- **Promessas**: nada de resultado garantido (renda, cura, emagrecimento, causa ganha). Saúde, finanças e serviços regulados (OAB, CFM, CRO, CRECI) seguem também as regras do conselho.
- **Antes e depois** de corpo/saúde: em geral é proibido.
- **Escassez e preço**: só verdadeiros e válidos na data.
- **Botões falsos** (play, fechar, notificação do sistema fingindo ser real) podem reprovar; notificação recriada deve ser claramente parte da história.
- **Música** sem licença: o anúncio fica mudo ou é removido.

## Exportação

| Destino | Formato | Observações |
|---|---|---|
| Reels / Stories / TikTok / Shorts | 1080×1920, 30 fps, H.264, AAC 48 kHz | 15 a 60 s; versão leve com `scripts/exportar_redes.sh` (cerca de 8 a 15 MB) |
| Feed (Meta) | 1080×1350 (4:5) | reposicione, não estique |
| Quadrado | 1080×1080 | catálogo e algumas posições |
| YouTube | 1920×1080 (16:9) | área de título 80% |

- Master em alta (CRF 16 a 18) + versão de upload (CRF 23 a 26, `faststart`).
- Capa/thumbnail: PNG do quadro do gancho ou de um quadro forte.
- Nome do arquivo com versão e variação: `v9-novidades-gancho-a-9x16.mp4`.

## Entrega ao cliente

- Mostre a prévia (Studio do HyperFrames ou player do Remotion) e o link/arquivo final.
- Explique em linguagem simples o ângulo, o porquê do gancho e o que testar a seguir.
- **Publicar, agendar ou subir em gerenciador de anúncios só com o OK explícito** do cliente. Se ele pedir para postar pelo navegador, use a skill de navegador; a senha e os códigos ficam com ele.
- Ao subir em rede social pelo navegador, o arquivo precisa estar numa pasta que o navegador possa ler e caber no limite de upload (use a versão leve).

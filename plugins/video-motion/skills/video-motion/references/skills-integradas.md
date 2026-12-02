# Skills que esta skill usa

Carregue cada uma só quando a etapa chegar (economiza contexto). Se uma não estiver instalada, siga com as instruções desta skill e avise o usuário qual faltou.

| Etapa | Skill | Para quê |
|---|---|---|
| Briefing e estratégia | `anthropic-skills:sales-funnel-meta-ads` | ângulo, hooks, estrutura de VSL, nível de consciência, oferta |
| Briefing e estratégia | `marketing-skills:ad-creative`, `marketing-skills:video`, `marketing-skills:offers` | variações de criativo, roteiro de vídeo, montagem da oferta |
| Briefing e estratégia | `marketing-skills:marketing-psychology` | gatilhos e vieses aplicados ao gancho e à oferta |
| Texto | `marketing-skills:copywriting`, `humanizer:humanizer` | copy do vídeo e do anúncio sem cara de IA |
| Identidade visual | `ui-ux-pro-max:brand`, `awesome-design-md:awesome-design-md` | extrair/organizar a marca; referências de design system |
| Identidade visual | `frontend-design-kit:frontend-design`, `taste-skill:taste-skill` | direção estética que não parece modelo pronto |
| Imagens de apoio | `imagens-gratis:imagens-gratis` | fotos e vídeos com licença comercial, com créditos |
| Captura de telas | `playwright-cli:playwright-cli` ou `agent-browser` | prints e gravações do site/app do cliente |
| Motion (princípios) | `motion-design` | timing, easing, coreografia |
| Animação | `hyperframes`, `hyperframes-cli`, `hyperframes-registry` | motor padrão, CLI e blocos prontos (transições, títulos, legendas, grão) |
| Mídia | `media-use` | voz, música, efeitos, cortes, tratamento de cor de vídeo |
| Animação (alternativa) | `remotion:remotion-best-practices` + `remotion:remotion-captions`, `remotion:remotion-multimedia`, `remotion:remotion-render` | projetos em Remotion, 3D e legendas |
| Postagem | `anthropic-skills:chrome-browser` (Claude in Chrome) | publicar com o OK do cliente |
| Anúncio | `kiwify`/outros conectores | conferir preço, link de checkout e oferta reais |

Também:
- `carrossel-viral` e `carrossel-juridico`: quando o mesmo tema vira carrossel de apoio ao vídeo.
- `marketing:brand-review`: revisão de tom e marca antes da entrega.

## Ferramentas locais

- `ffmpeg`/`ffprobe` (corte, cor, desfoque, contact sheet, exportação), `pdftoppm` (páginas de PDF), Python 3 com `numpy` (mixagem), Node (Remotion/HyperFrames).
- Sem PIL nem ImageMagick? Faça montagens com `ffmpeg` (`tile`, `hstack`, `vstack`, `crop`, `gblur`).

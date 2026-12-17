# Efeitos sonoros: desenho de som variado e de acordo com o nicho

Usar o mesmo "pop" em todo cartão, o mesmo "whoosh" em toda transição e o mesmo "clique" em todo botão denuncia vídeo feito em série e cansa o ouvido. Em dezembro de 2026 o cliente apontou exatamente isso: três arquivos repetidos em dezenas de eventos.

O som de um vídeo profissional se comporta como uma orquestra pequena:
- cada tipo de ação tem seus instrumentos;
- os instrumentos combinam com o material do que aparece na tela;
- todos pertencem ao mundo sonoro do nicho.

## 1. Regras

1. **Monte uma paleta sonora por vídeo antes de animar.** Escolha os sons pelo nicho (seção 3) e pela música. Na coluna "Som" do roteiro, escreva a categoria e a variante, por exemplo "papel-deslize-2" ou "clique-ui-3". "Pop" sozinho não basta.
2. **Tenha de 3 a 5 variantes por tipo de ação e faça um rodízio entre elas:**
   - nunca use o mesmo arquivo duas vezes seguidas na mesma categoria;
   - nenhum arquivo pode passar de 25% dos efeitos do vídeo;
   - exceção: texturas contínuas, como digitação, tique de contador e pulso de relógio.
3. **O som conta qual é o material do objeto.**
   - Um cartão de papel desliza com "fffp".
   - Vidro ou ícone de app tilinta.
   - Um botão de interface dá um clique seco.
   - Um carimbo dá um baque abafado.
   - Uma transição grande ganha um whoosh grave e longo; uma pequena, um swish agudo e curto.
4. **Respeite três níveis de volume, com a voz sempre acima de todos:**
   - **Micro**, de −26 a −22 dBFS: clique, tique, tecla, caixa marcada.
   - **Médio**, de −20 a −16 dBFS: cartão, chip, troca de tela, papel.
   - **Macro**, de −14 a −10 dBFS, com cauda: virada de cena, logo, revelação de número, sucesso.
5. **Varie dentro da mesma família.**
   - Mude o tom em ±1 a 3 semitons e o volume em ±2 dB.
   - Em séries (3 ou 4 cartões, checks ou passos), faça uma "escada": o tom sobe a cada item, ou as notas formam um acorde.
   - No último item da série, use um som de fechamento, com mais corpo ou uma nota de resolução.
6. **Alinhe o pico do som, não o começo do arquivo.**
   - Whoosh: começa de 4 a 8 quadros antes do movimento.
   - Riser: termina exatamente no corte.
   - Clique: no quadro exato do toque.
   - Impacto: 0 ou 1 quadro antes.
   - O `sfx_kit.py catalogo` informa o `pico` de cada arquivo, em segundos.
7. **Use o silêncio como ferramenta.**
   - Deixe de 1 em cada 4 a 1 em cada 5 eventos sem som.
   - Em listas longas, ponha som no primeiro e no último item, ou em todos com volume decrescente.
   - Nunca coloque som em elemento que só some (fade de saída).
8. **Monte em camadas os momentos-chave.**
   - Logo: sub-impacto + brilho (shimmer) + cauda de reverb.
   - Sucesso: clique + acorde curto.
   - Número grande: tiques acelerando + "ding" no valor final.
9. **Combine os efeitos com a música.**
   - Com lo-fi ou acústico: sons orgânicos e quentes (papel, madeira, teclado), com passa-baixa leve (cerca de 8 kHz).
   - Com trilha eletrônica: sons digitais (blip, glitch, sintetizador).
   - Com piano ou orquestra: sons suaves (sinos, cordas pinçadas, ar).
   - Se a música estiver em tom conhecido, o "ding" de sucesso fica melhor na tônica ou na quinta.

## 2. Vocabulário por ação (escolha de 3 a 5 por categoria)

| Ação na tela | Opções de som |
|---|---|
| Clique em botão / cursor | clique seco de mouse, toque de trackpad, clique de interface com cauda curta, "tock" de plástico |
| Caixa marcada / check | tique agudo, "pip" de interface, traço de caneta curto, sino pequeno |
| Digitação de campo | teclado de notebook (macio), teclado mecânico (marcado), teclado de celular (taps), máquina de escrever (vintage) |
| Cartão entrando | deslize de papel, "swish" curto, "thup" de cartão sobre a mesa, brilho suave |
| Cartão saindo / carrossel | swish invertido, deslize de papel no sentido oposto, whoosh curto com passa-alta |
| Troca de tela / página | virar de página, whoosh médio, "slide" de interface, porta de vidro deslizando |
| Virada de cena grande | whoosh grave longo, "swell" (reverso de prato), sub-drop, ar passando |
| Chip / etiqueta / tag | pop de bolha suave, toque de madeira, clique de caneta, gota |
| Contador / número subindo | tiques de relógio acelerando, rolo de caça-níquel (só em nicho lúdico), teclas de calculadora |
| Valor final / destaque | "ding" de sino, moeda, caixa registradora, impacto com brilho |
| Sucesso / confirmação | acorde curto ascendente, notificação positiva, carimbo + sino |
| Erro / alerta | "buzz" grave curto, duas notas descendentes, batida seca |
| Logo / fechamento | sub-impacto + shimmer, assinatura sonora da marca, nota de piano com reverb |
| Riser antes da virada | riser de ruído, riser tonal, respiração invertida, rufar de tambor |

## 3. Paletas por nicho (o "mundo sonoro")

| Nicho | Assinatura | Sons que combinam | Evitar |
|---|---|---|---|
| Contabilidade, advocacia, consultoria | sóbrio, papel e precisão | deslize de papel, virar de página, carimbo abafado, caneta riscando, teclado macio, clique de mouse, sino pequeno, calculadora | 8-bit, impacto de cinema, explosão, swoosh exagerado |
| App / SaaS / tecnologia | limpo, digital, vidro | cliques de interface, blips, notificações, toques de vidro, glitch sutil, sintetizador curto | papel, sons de desenho animado |
| Finanças / investimentos / banco | confiança, dinheiro | moeda, caixa registradora discreta, tiques de cotação, teclado, sino de mercado | sons de cassino, caça-níquel |
| Esportes / academia / arena | energia, impacto | bola quicando, raquete, apito, rede, tênis no piso, torcida curta, batida grave | sinos delicados, papel |
| Infoproduto / game / entretenimento | lúdico, recompensa | 8-bit, power-up, moedas, "level up", whoosh colorido, tambor | sons corporativos secos |
| Restaurante / delivery / food | sensorial | chiado de chapa, copo com gelo, talher, embalagem, campainha de balcão, lata abrindo | sons digitais frios |
| Saúde / clínica / estética | calma, cuidado | sinos suaves, ar, gota d'água, bipe médico leve, harpa | impacto agressivo, alarme |
| Moda / beleza | brilho, elegância | shimmer, obturador de câmera, spray, tecido, salto no piso | 8-bit, buzina |
| Imobiliária / construção | solidez, conquista | chave, porta abrindo, campainha, passos, régua, martelo leve | glitch digital |
| Educação / curso | foco, descoberta | lápis, giz, página, sino de escola discreto, "plim" de ideia | sons agressivos |
| Varejo / e-commerce | ação, compra | sacola, caixa registradora, código de barras, notificação de pedido, carrinho | silêncio total |
| Eventos / shows | expectativa | multidão curta, flash de câmera, riser, impacto de palco | sons de escritório |

Misture de 70% a 80% de sons do nicho com 20% a 30% de sons neutros de interface (clique, swish). A paleta precisa soar como o lugar onde o cliente trabalha.

## 4. Onde buscar (sempre com licença comercial e registro em `creditos.txt`)

- **Mixkit** (licença livre Mixkit, uso comercial, sem crédito obrigatório):
  - Categorias: `https://mixkit.co/free-sound-effects/<categoria>/`, com categorias como `click`, `whoosh`, `transition`, `swoosh`, `paper`, `typewriter`, `keyboard`, `pop`, `notification`, `coin`, `interface`, `game`, `camera` e `bell`.
  - Termos sem categoria própria (como `stamp` e `cash-register`) podem não ter resultados. Nesse caso, use um termo vizinho ou gere o som na ElevenLabs.
  - O arquivo fica em `https://assets.mixkit.co/active_storage/sfx/<id>/<id>-preview.mp3`.
- **Pixabay Sound Effects** (licença Pixabay) e **Freesound** (só CC0, ou CC BY com crédito).
- **ElevenLabs Sound Effects** (`POST /v1/sound-generation`, plano pago): gera o efeito pela descrição. É ótimo para o som exato de um nicho.
  - Escreva o prompt em inglês, com material, ação, distância e ambiente, por exemplo: *"single soft paper card sliding on a wooden desk, close mic, dry, no reverb"*.
  - Use `duration_seconds` de 0,5 a 2 s e `prompt_influence` de 0,4 a 0,7.
  - Gere 3 variações do mesmo prompt para ter variantes.

## 5. Como montar o kit (`scripts/sfx_kit.py`)

```bash
S=<skill>/scripts
$S/py.sh $S/sfx_kit.py buscar paper 15                      # lista efeitos da Mixkit (id, título)
$S/py.sh $S/sfx_kit.py baixar 1530 public/sfx/papel deslize   # baixa pelo id
$S/py.sh $S/sfx_kit.py gerar prompts-sfx.json public/sfx       # ElevenLabs: [{"nome","texto","duracao","variacoes"}]
$S/py.sh $S/sfx_kit.py variar public/sfx/papel/deslize.mp3 3   # 3 variantes de tom e timbre
$S/py.sh $S/sfx_kit.py catalogo public/sfx                     # sfx-mapa.json com duração, pico e nível
```

Organização: `public/sfx/<categoria>/<nome>-<n>.mp3`, mais `public/sfx/sfx-mapa.json` (no HyperFrames, use a pasta de assets do projeto). Os caminhos do mapa ficam relativos à pasta-mãe, como `sfx/papel/deslize-1.mp3`, prontos para o `staticFile`. O mapa lista cada arquivo com a categoria, a duração, o `pico` (segundo em que o som atinge o máximo) e o nível. O código do vídeo lê esse mapa.

## 6. No motor de animação

Remotion: faça o rodízio das variantes pela ordem do evento. Ele precisa ser determinístico, então nada de `Math.random`.

```tsx
import mapa from "../../public/sfx/sfx-mapa.json";
const porCat: Record<string, { arquivo: string; pico: number }[]> = mapa.categorias;
/** i = índice do evento naquela categoria (0, 1, 2...). Desloca pelo pico para o ápice cair no quadro do evento. */
export const Som: React.FC<{ cat: string; i: number; at: number; vol?: number; tom?: number }> = ({ cat, i, at, vol = 0.3, tom = 1 }) => {
  const v = porCat[cat][i % porCat[cat].length];
  return (
    <Sequence from={Math.max(0, at - Math.round(v.pico * 30))} durationInFrames={120} layout="none">
      <Audio src={staticFile(v.arquivo)} volume={vol} playbackRate={tom} />
    </Sequence>
  );
};
// escada numa série de 4 cartões: tom 1, 1.06, 1.12, 1.19 (≈ 1 semitom = 1.0595)
```

HyperFrames: um `<audio>` por evento, com `data-start` igual ao tempo do evento menos o `pico`. O arquivo vem do mesmo rodízio, montado no roteiro.

## 7. Checagem antes de entregar

- Faça a contagem de uso por arquivo e por categoria:
  - nenhum arquivo acima de 25% dos efeitos;
  - nenhuma repetição seguida na mesma categoria;
  - pelo menos 3 categorias diferentes em vídeos acima de 30 s.
- Os efeitos pertencem ao nicho (seção 3) e combinam com a trilha.
- Os níveis respeitam micro, médio e macro, sempre abaixo da voz. Ouça no alto-falante do celular: o efeito não pode mascarar uma sílaba da narração.
- O pico de cada efeito cai no quadro da ação. Confira em 3 eventos escolhidos ao acaso, em câmera lenta.
- `creditos.txt` lista a origem e a licença de cada efeito, ou o prompt, quando o efeito foi gerado na ElevenLabs.

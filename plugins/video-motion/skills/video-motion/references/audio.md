# Áudio: voz, trilha, efeitos e mixagem

Áudio ruim derruba vídeo bonito. Ordem de produção: **voz → tempos → animação → trilha e efeitos → mixagem → master**.

## 1. Voz (escolha com o cliente)

| Opção | Quando | Como |
|---|---|---|
| Voz real do dono/especialista | confiança, serviço local, autoridade | Guia de gravação abaixo; trate com `scripts/tratar_voz.sh` |
| Voz clonada do dono | muitos vídeos sem regravar | ElevenLabs Instant Voice Clone (2 a 3 min de áudio limpo; plano pago com licença comercial) |
| Voz de IA | rapidez, testes de gancho | ElevenLabs. Modelo `eleven_v3` aceita tags de emoção: `[excited]`, `[direct, serious]`, `[frustrated]`, `[intrigued]`, `[warm, inviting]`, `[confident]` |
| Sem voz | público que assiste sem som, vídeo de 10 a 15 s | Letreiros fortes + música + efeitos |

Gerar com IA: `scripts/narracao_elevenlabs.py` (uma fala por cena, várias versões por fala para escolher a melhor). A chave fica em `~/.config/elevenlabs.key` ou na variável `ELEVENLABS_API_KEY`; nunca imprima nem salve a chave em arquivo versionado. Antes de usar, liste as vozes da conta (`python3 narracao_elevenlabs.py vozes`) e escolha pelo perfil do público: gênero, idade, energia, sotaque.

Dicas:
- Gere 2 versões por fala e escolha ouvindo (anote em `tempos.json` → `versoes`).
- Ajuste fino de velocidade: `atempo` 1,03 a 1,08 no máximo.
- Corte silêncios do começo e do fim de cada fala antes de posicionar.
- Pronúncia de marca/sigla: escreva como se fala (nome estrangeiro escrito como se pronuncia; "R$ 19,90" → "dezenove e noventa").

### Guia rápido para o cliente gravar a própria voz
1. Cômodo pequeno com tecido (closet, quarto com cortina, carro parado). Evite banheiro e sala vazia.
2. Celular no app de gravador, modo avião, ar-condicionado e ventilador desligados.
3. Celular a um palmo da boca, um pouco de lado.
4. Falar como numa conversa, olho no olho. Pode sorrir e ter sotaque.
5. Gravar cada fala 3 vezes com 2 s de silêncio entre elas, variando a intenção.
6. Mandar o arquivo original (AirDrop, e-mail ou "salvar em Arquivos"), não por áudio comprimido de WhatsApp.

## 2. Tempos a partir da voz

- Posicione cada fala e grave o início em `tempos.json` (`narracao: [0.1, 4.2, ...]`, `total`, e marcos como `virada`, `ctaIni`). A animação lê esse arquivo.
- Alinhamento palavra a palavra para as legendas: `scripts/alinhar_palavras.py` (ElevenLabs forced alignment) → `palavras.json` com `{w, s, e}` por palavra.

## 3. Trilha

- Fontes livres para uso comercial: Mixkit, Pixabay Music, YouTube Audio Library (confira a licença de cada faixa e registre em `creditos.txt`), ou música gerada pela ElevenLabs Music com prompt (gênero, BPM, energia, "no vocals", "strong from the first second, clean ending").
- Nunca use música famosa ou de artista sem licença: o anúncio é silenciado ou reprovado.
- Estrutura que funcionou: tensão grave no problema (drone, relógio, batida de coração) → riser que termina **exatamente** na virada → música animada da solução até o fim.
- A música começa forte no primeiro segundo e termina num fim limpo (fade de 0,4 s no início, 1 a 1,6 s no fim).

## 4. Efeitos sonoros (em toda ação visível)

**O guia completo está em `efeitos-sonoros.md`:** paleta por nicho, 3 a 5 variantes por ação com rodízio, níveis micro, médio e macro, alinhamento pelo pico e o script `sfx_kit.py`. O resumo abaixo é só o vocabulário básico.


whoosh (transição, whip), impacto/boom (carimbo, logo, virada), pop/clique (cartão, toque, confirmação), tique (contador, relógio), scan eletrônico (varredura), notificação (celular), caixa registradora/moeda (preço, dinheiro), riser (antes da virada). Fontes: Mixkit, Pixabay, Freesound (só CC0 ou CC BY com crédito). Volume dos efeitos 6 a 10 dB abaixo da voz.

## 5. Mixagem e master

- **Voz:** passa-alta 80 Hz, redução de ruído leve, presença em 2,8 a 3,2 kHz, compressão 2,5:1 a 4:1, de-esser leve.
- **Ducking:** música 8 a 12 dB abaixo quando há voz, com ataque rápido e retorno lento (`scripts/mixar.py`). Em VSL de página guiada pela voz (tipografia cinética), deixe a trilha 16 a 20 dB abaixo.
- **Master:** -14 LUFS integrado, pico máximo -1 dBTP, AAC 192 kbps 48 kHz (`scripts/master_voz.py` para ganho por trecho com e sem voz, depois `scripts/exportar_redes.sh`).
- **Conferir ouvindo** no fone e no alto-falante do celular: a voz precisa ser entendida no alto-falante do celular com a música por baixo.

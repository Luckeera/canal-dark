# Canal Dark: Shorts reflexivos feitos com código

Laboratório para um canal de vídeos curtos verticais (Shorts, Reels, TikTok) **sem rosto**: um trecho de filosofia, poesia ou da Bíblia, lido em voz, com uma imagem animada que **interpreta** a ideia. Ritmo lento, contemplativo, nada de clickbait.

> **Quer ver como um roteiro vira vídeo?** O guia [`docs/Do-roteiro-ao-video.md`](docs/Do-roteiro-ao-video.md) explica a organização do Obsidian, as skills de roteiro, a animação e os prompts, com um vídeo horizontal de 2min25 como exemplo.

O laboratório de Shorts foi feito em um dia (18/12/2026) e o fluxo de roteiros entrou em 22/12/2026, com o Claude como parceiro de pesquisa e de código, e documentado no Obsidian. Este repositório é a cópia pública dessas notas, das ferramentas e dos testes.

> Estado: **experimental**. Nada foi publicado ainda. Os textos usados nos testes não foram verificados contra uma edição de referência.

## A ideia
- **Formato:** 15–45 s, 9:16. Um trecho curto e auto-contido + uma metáfora visual (ex.: tempo = um sol que desce até o horizonte).
- **Primeiros autores:** Dostoiévski, depois trechos bíblicos.
- **Direitos:** o texto antigo costuma ser de domínio público, mas a **tradução pode ter dono**. Usar tradução livre ou paráfrase própria, sempre com autor, obra e trecho. Detalhes em [`docs/Conceito-reflexivo.md`](docs/Conceito-reflexivo.md).

## O fluxo
Cada etapa lê e escreve arquivos com formato fixo, então dá para trocar uma etapa sem quebrar as outras. Entre as etapas há **portões** onde uma pessoa aprova.

```
1a descoberta ─ 1b verificação no texto ─▶ [portão 1: escolher trechos]
2 roteiro + plano de animação ─▶ [portão 2: quadro-chave aprovado]
3 narração (CapCut, manual) ─▶ 4 vídeo (HTML → MP4) ─▶ [portão 3: vídeo final]
```
Fluxo completo e decisões: [`docs/Fluxo-de-producao.md`](docs/Fluxo-de-producao.md).

## Como fizemos
1. **Pesquisa** ([`docs/pesquisa/`](docs/pesquisa)): guias de canais faceless e regras de monetização do YouTube, o workflow promocional da Higgsfield e suas 4 skills (analisadas, não copiadas), o plugin Edit Labs AI, e uma comparação de ~35 repositórios do GitHub frente a este contexto ([`Repositorios-GitHub.md`](docs/pesquisa/Repositorios-GitHub.md)).
2. **Skill própria `animador-9x16`** ([`skills/animador-9x16/`](skills/animador-9x16)): uma cena em HTML Canvas onde cada quadro é função pura do tempo, renderizada em MP4 1080×1920 só com node, Chromium e ffmpeg, sem pacotes npm. Resultado em [`experimentos/01-eclesiastes-canvas/`](experimentos/01-eclesiastes-canvas).
3. **Teste com HyperFrames** ([`experimentos/02-eclesiastes-hyperframes/`](experimentos/02-eclesiastes-hyperframes)): a mesma cena com voz pt-BR local (Kokoro), legenda palavra por palavra e QA automático. Renderizou ~4× mais rápido.
4. **Sincronia com a narração do CapCut:** gravar com pausas claras entre as frases e medir com `ffmpeg silencedetect` ([`sincronizar.py`](skills/animador-9x16/sincronizar.py)). O Whisper `small` errou os tempos e foi descartado para isso.

O dia a dia está em [`docs/diario/2026-12-18.md`](docs/diario/2026-12-18.md).

## Estrutura
| Pasta | Conteúdo |
|---|---|
| `docs/` | conceito, fluxo de produção, pesquisa, diário (notas do Obsidian; os `[[links]]` apontam para outras notas) |
| `skills/animador-9x16/` | skill do Claude para a etapa 4 + `sincronizar.py` |
| `skills/` (`roteiro-copiloto`, `pesquisa-obsidian`, `fact-check`, `humanizer`) | skills de escrita e revisão de roteiros |
| `experimentos/` | um teste por pasta (o 03 vem sem o MP4) |
| `prototipos/` | rascunhos de cena (ex.: Sísifo, abrir no navegador com `?t=12`) |

## Requisitos
Node 22+, ffmpeg, Chrome ou Chromium, Python 3. Os experimentos 02 e 03 também usam `kokoro-onnx` e o CLI `hyperframes` (via `npx`).

## Créditos e licenças
- Código e notas deste repositório: MIT (ver `LICENSE`).
- `experimentos/02-.../tools/qa.sh`: adaptado de [beriki770-ship-it/code-animations](https://github.com/beriki770-ship-it/code-animations) (MIT).
- [HyperFrames](https://github.com/heygen-com/hyperframes) (Apache 2.0), [GSAP](https://gsap.com) (instalado via npm, não incluído), voz [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) (Apache 2.0). As vozes são sintéticas: marque como IA o que publicar com elas.
- As skills da Higgsfield e o plugin Edit Labs foram **lidos e resumidos**; nenhum arquivo deles está aqui.
- O que ficou de fora do repositório, e por quê: [`docs/O-que-ficou-de-fora.md`](docs/O-que-ficou-de-fora.md).
- Citação no protótipo de Sísifo: Albert Camus, *O Mito de Sísifo* (trecho curto, com crédito).

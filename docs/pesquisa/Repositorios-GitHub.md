---
tipo: pesquisa
criado: 2026-12-18
fonte: GitHub (clonados e lidos em 18/12/2026; nada instalado nem executado)
tags: [dark, pesquisa, ferramentas, github]
---
# Repositórios do GitHub que servem ao canal

Filtro usado: o [[Conceito-reflexivo]] (Shorts contemplativos, 9:16, PT-BR), o [[Fluxo-de-producao]] (etapas com portões) e a skill `animador-9x16` que já existe. Preferência: local, gratuito, licença clara.
Li README e partes do código de ~35 repositórios. Estrelas e datas são de 18/12/2026. **Nada foi testado na sua máquina ainda.**

## Escolha principal
**[HyperFrames](https://github.com/heygen-com/hyperframes)** · Apache 2.0 · último commit 18/12/2026 · Node 22.19+ e ffmpeg · Linux ok
- Mesma regra da `animador-9x16`: cada quadro é função do tempo, sem `Date.now`/`Math.random` sem semente. Canvas desenha a partir do evento `hf-seek`, então a cena atual migra com poucas linhas.
- Traz voz local **pt-BR** (Kokoro, `hyperframes tts`, prefixo de voz `p`), transcrição local (`hyperframes transcribe`, whisper/Parakeet), legendas, preview no navegador e render.
- Cuidado: empurra login e créditos da HeyGen (música, imagens, vozes premium) e envia dados de uso. Não precisa de nada disso: `HYPERFRAMES_NO_TELEMETRY=1` e recusar a "usage note".

## Por etapa do fluxo

### Etapa 2: roteiro + plano de animação
| Repo | ★ | Licença | Por que serve | Adaptar |
|---|---|---|---|---|
| [feicaiclub/video-spec-builder](https://github.com/feicaiclub/video-spec-builder) | 1,1k | MIT | Skill "diretor": faz perguntas até a ideia virar `video-spec.md` com cada plano cronometrado, pronto para o HyperFrames. Recusa adjetivos vagos ("premium") e exige o visível, igual à regra "escreva o visível" do [[_Analise]]. | Pensado para promo/produto; trocar o tom para contemplativo e encaixar no formato `02-roteiro/<id>.md`. |
| [AgriciDaniel/claude-youtube](https://github.com/AgriciDaniel/claude-youtube) | 1,1k | MIT | Sub-skills de gancho, roteiro de retenção, metadados, concorrentes e um `shorts-playbook.md`. Serve para a **embalagem** e para a pendência "pesquisar concorrência". | Scripts de dados pedem chave da YouTube API (opcional). Foco em retenção agressiva: usar só o que não briga com o ritmo lento. |

### Etapa 3: voz
| Repo | ★ | Licença | Por que serve |
|---|---|---|---|
| [peterwkdev-creator/tts-ptbr](https://github.com/peterwkdev-creator/tts-ptbr) | 0 | MIT | Voz pt-BR local (Kokoro-82M) com **normalizador** que reescreve o texto "do jeito que se fala", narração frase a frase, volume final em -16 LUFS e medição com Whisper. CPU, Linux. Projeto novo, de uma pessoa. Alternativa ao CapCut; o `hyperframes tts` faz o básico sem o normalizador. |

### Sincronia áudio ↔ animação (pendência do [[2026-12-18]])
Como você **já tem o texto exato**, o certo é *alinhamento forçado* (casar o texto conhecido com o áudio), não transcrição (que erra palavras).
| Repo | ★ | Licença | Por que serve |
|---|---|---|---|
| [boryspimpek/kinetic-lyrics](https://github.com/boryspimpek/kinetic-lyrics) | 1 | MIT (arquivo LICENSE) | mp3 + texto → tempo de cada palavra (~20 ms) por alinhamento forçado (wav2vec2 MMS_FA, multilíngue), **editor no navegador para corrigir de ouvido**, motor de tipografia cinética 9:16 e render 1080×1920. Feito para música, mas serve para narração. Em desenvolvimento; parte dos comentários em polonês. |
| [jianfch/stable-ts](https://github.com/jianfch/stable-ts) | 2,3k | MIT | Biblioteca Python estável para alinhar texto conhecido com Whisper (`align`). Peça para uma skill própria, se o kinetic-lyrics não servir. |

### Etapa 4: vídeo
| Repo | ★ | Licença | Por que serve |
|---|---|---|---|
| HyperFrames (acima) | | Apache 2.0 | Motor principal. |
| [beriki770-ship-it/code-animations](https://github.com/beriki770-ship-it/code-animations) | 8 | MIT | **O mesmo modelo da sua skill**: 1 HTML com canvas + trilha em Web Audio, renderizado quadro a quadro. Traz o que falta na `animador-9x16`: checagem de determinismo e um `qa.sh` com ffmpeg (tela preta, quadro congelado, loudness). Copiar a parte de QA. |
| [vincentsch/explainroo](https://github.com/vincentsch/explainroo) | 1,7k | MIT | `script.md` + `scenes.js`, cada desenho entra **numa palavra da narração**; Kokoro pt-BR + Whisper; Linux; sem telemetria. O visual é de explicador (ícones, traço à mão), não contemplativo, mas o mecanismo de "cue por palavra" é o que a etapa 4 precisa. Pt-BR exige `espeak-ng`. |
| [p5-paint-animation](https://github.com/heygen-com/hyperframes-community-skills/tree/main/skills/p5-paint-animation) | n/d | Apache 2.0 | Skill da comunidade HyperFrames: **frase escrita à mão se escrevendo** e **foto repintada em pinceladas** se pintando. Combina com citação + obra de arte em domínio público. Só código, sem gerador de imagem. |

### Estudo de estilo e polimento
- [nexu-io/html-video](https://github.com/nexu-io/html-video) (Apache 2.0): modelos `frame-light-leak-cinema`, `frame-warm-grain`, `frame-takram-organic` têm o clima certo. Roda por cima do HyperFrames.
- [Tejashmakwana/motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) (2,3k★, Apache 2.0): skill de acabamento de motion (curvas de easing medidas, checagens G0–G5). Bom para tirar cara de "feito por IA".
- [inematds/hyperframes-student-kit](https://github.com/inematds/hyperframes-student-kit) (MIT): kit HyperFrames **em português**, com guia e método. Feito para gravação com apresentador, mas o guia ajuda a aprender a ferramenta.
- [fkimmel25/claude-video-editing-kit](https://github.com/fkimmel25/claude-video-editing-kit) (MIT): 12 projetos HyperFrames prontos + `RENDERING.md` com armadilhas de render.
- Inspiração apenas (sem licença declarada): estilo #88 "Vibe Knowledge Film / Nocturne" do [86-styles-in-motion](https://github.com/GODGOD126/opus-5-5-86-styles-in-motion).

### Mapa para achar mais
[zhuyansen/awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills) (4k★, CC0, atualizada diariamente): ~180 repositórios de vídeo para agentes, por categoria.

## Vistos e descartados
| Repo | Motivo |
|---|---|
| claude-shorts-skills, roblox/cartoon/stickman shorts | Desenho 3D, Minecraft, personagens: outro nicho |
| pixel2motion, brandreel, bang-motion, motion-graphics-skills | Logos, marca, lançamento de produto |
| paper-reel, vox-editorial | Só macOS; colagem de explicador |
| script-to-video, explainer skills em geral | Parecidos com o explainroo, menos maduros |
| AI-Content-Studio, video-factory | Apps enormes que postam sozinhos; vão contra os portões |
| ViralForge, popost, shadowcast | Replicam vídeos/canais alheios: vai contra "estrutura sim, cópia não" |
| remotion-video-skill, AIEV | Dependem do Remotion (licença paga acima de certo porte) |
| subtle | Legendas para vídeo com apresentador |
| fountain-screenwriter | Roteiro de cinema; não serve para 30 s de narração |
| Geradores de "quote video" e versículos | Quase sem estrelas, sem licença ou parados desde 2022–2024 |

## Próximos passos sugeridos
- [ ] Refazer o teste Eclesiastes 3 no HyperFrames, com voz pt-BR e legenda sincronizada, e comparar com `teste/eclesiastes-3.mp4`.
- [ ] Testar o alinhamento do kinetic-lyrics com uma narração sua do CapCut.
- [ ] Trazer o `qa.sh` do code-animations para a `animador-9x16`.
- [ ] Testar a escrita à mão do p5-paint-animation numa frase de Dostoiévski.

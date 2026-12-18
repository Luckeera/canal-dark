---
tipo: pesquisa
criado: 2026-12-18
fonte: https://github.com/paullabs/edit-labs-ai
tags: [dark, pesquisa, plugin, edicao-de-video]
---
# Edit Labs AI (plugin do Claude Code para vídeo vertical)

Lido via API do GitHub, **sem clonar nem instalar**. Revisei o README, REGRAS, a skill de entrada, os scripts `editlabs-setup/baixar/assets` e os requirements. Não li os ~40 arquivos de referência/estilo nem o código do motor linha a linha.

## O que é
Plugin (v2.2.0, ~110 estrelas, Python, criado 24/09/2026, último push 08/11/2026, **sem licença declarada**) que transforma o Claude Code em "editor": você pede o vídeo, ele pergunta ≤3 coisas de múltipla escolha, escolhe o estilo e conduz até a entrega, parando em **portões** onde você aprova.

**Estilos (9 skills + 11 agentes):**
| Skill | Faz |
|---|---|
| `edit-labs-ai` | Porta de entrada: perguntas, escolha do estilo |
| `corte-viral` + `motion-vox` | Cortes verticais de podcast/live: baixa, acha momentos, corta, enquadra no rosto, motion, B-roll, legenda |
| `colagem-camadas` | Explicador "por dentro" em colagem de camadas (anatomia, objetos), com 3D opcional |
| `colagem-historia` | Curiosidade histórica em colagem de papel |
| `explicador-vox` | Explicador curto com voz, estilo Vox |
| `motion-arquivo` | Documentário de arquivo em papel |
| `decupagem-inteligente` | Do bruto ao master em fases |
| `time-motion` | 4 agentes em paralelo preparam o plano |

## Como funciona (ideias boas)
- **Poucas perguntas, portões curtos** e **1 quadro aprovado antes do vídeo inteiro**; **legenda sempre por último** (depende do corte final).
- Gancho: oferece 5 opções de 1 linha; caso real e absurdo na 1ª frase (~14 palavras); depois "pergunta que martela"; todo número com fonte.
- Scripts de apoio (`bin/`): ffmpeg, yt-dlp, Whisper local (faster-whisper), OpenCV, motor de colagem em Python, som sintetizado.
- Funciona **sem gerador pago**: usa foto licenciada (Commons, NASA, Smithsonian, Pexels), suas imagens, recorte local (rembg) e cenas em código. Se houver conector (Higgsfield, OpenArt), usa só para o que faltar, **mostrando custo e esperando "pode"**.
- Regras de ética úteis: rosto real nunca gerado por IA; pessoa real = só foto licenciada; selo de "conteúdo de IA"; créditos CC BY-SA no `CREDITOS.md`.

## Segurança (o que conferi)
- Sem hooks, sem MCP embutido. Scripts pedem confirmação do usuário antes de baixar pacotes pesados.
- `editlabs-setup`: cria venvs em `~/.local/share/edit-labs-ai/`, instala pacotes pinados via pip (numpy, opencv, Pillow; `rembg` opcional; `faster-whisper` sem versão fixa).
- `editlabs-assets`: baixa zips da release `assets-v2` do próprio repo (`curl`) e descompacta — **sem checksum**.
- Skills são instruções que o Claude executa com seus comandos: tratar como código de terceiros. Ler antes de instalar.

## Pontos de atenção
- **Inconsistência:** a descrição do repo no GitHub diz "Exige Higgsfield"; o README diz que **não exige**. O README funciona sem, mas tem link de indicação da Higgsfield (promocional).
- Baixa vídeos do YouTube com `yt-dlp` para cortar: risco de direitos autorais e de violar termos de uso se o vídeo não for seu/autorizado. A regra do plugin diz "risco não é critério para cortar; publicar é decisão sua" — responsabilidade é sua.
- Sem licença: por padrão, "todos os direitos reservados" (uso/redistribuição incerto).
- Cobre cortes e colagem; **não cobre** roteiro de canal dark em escala nem narrativa longa de ficção.
- Repo recente e de um autor só; sem testes visíveis.

## Para o nosso caso (canal dark)
Mais útil: `REGRAS.md` (processo, portões, legenda por último, gancho) e o conceito de estilo "colagem/Vox" para vídeos sem rosto. Menos útil: cortes de podcast.

Ver também [[_Analise]] (skills Higgsfield) e [[Higgsfield-workflow]].

---
name: animador-9x16
description: Use quando o usuário pedir para animar um roteiro ou áudio narrado em vídeo vertical 9:16 (Shorts/Reels/TikTok) e exportar MP4. Gera uma cena HTML5 Canvas determinística e renderiza em MP4 1080x1920 com ffmpeg. Foco em vídeos contemplativos (poesia/filosofia), não em clickbait.
---

# Animador 9:16 (HTML Canvas → MP4)

Etapa 4 do fluxo ([[Fluxo-de-producao]]). Entra: `02-roteiro/<id>.md` (+ áudio `03-audio/<id>.mp3` quando existir). Sai: `04-video/<id>.mp4`.

## Arquivos
- `cena-template.html`: cena de exemplo. A config `CENA` no topo e a função `motivo(t)` são o que muda por vídeo.
- `render.mjs`: renderiza a cena em MP4. Só precisa de **node, chromium e ffmpeg** (sem pacotes npm).

## Contrato da cena (o que o renderizador exige)
- `window.DURATION` = duração em segundos.
- `window.renderFrame(t)` = desenha o quadro do instante `t`. **Tem de ser função pura de `t`** (sem `Date.now`, `requestAnimationFrame` nem `Math.random`; usar semente fixa). Assim o vídeo sai igual toda vez e dá para refazer um trecho.
- Canvas 1080×1920.

## Passos
1. Ler o roteiro: texto da narração, metáfora visual, estilo, cenas.
2. Copiar `cena-template.html` para a pasta do vídeo e editar `CENA` (linhas, cores, crédito) e `motivo(t)` (a imagem que interpreta a ideia).
3. **Quadro-chave primeiro:** renderizar só um quadro (abrir o HTML no navegador, ou `renderFrame(t)` + captura) e mostrar ao usuário. Só seguir com o aprovado.
4. Com áudio real: medir as pausas (`ffmpeg -i narracao.mp3 -af silencedetect=noise=-40dB:d=0.3 -f null -`), preencher `t0/t1` de cada linha com o início e o fim de cada frase e conferir se o número de trechos bate com o de frases. Não usar tempos do Whisper `small` (imprecisos). Sem áudio, os tempos são estimativa.
5. Renderizar: `node render.mjs cena.html saida.mp4 --audio narracao.mp3 --fps 30`.
6. Conferir com `ffprobe` (1080×1920, duração) e olhar quadros do começo, meio e fim.

## Regras de direção (contemplativo)
- **Primeiro quadro forte e silencioso:** 1 elemento dominante, bom contraste, 1 cor de acento. Sem rosto exagerado.
- Texto entra **depois** da imagem; no máximo 2 blocos por vez; corpo ≥ 56 px.
- Zona segura: texto entre ~70–85% da altura; nada importante no rodapé (interface das plataformas) nem nas bordas.
- Crédito da fonte (autor, obra, capítulo/versículo) sempre, nos últimos segundos.
- Ritmo lento: fade de 0,7–1 s, pausas respeitando a voz.
- Legenda sincronizada por último, depois de motivo e áudio fechados.

## Limites conhecidos
- Velocidade: ~10 s de renderização por segundo de vídeo em 1080×1920 a 24 fps (teste de 18 s levou ~3 min). `shortcut:` 1 aba por vez; paralelizar por trechos se virar gargalo.
- Chromium em `/usr/bin/chromium` por padrão (`--chromium` para outro caminho).
- Áudio mais curto/longo que `DURATION`: o vídeo é cortado em `DURATION`; ajustar `CENA.duracao` à duração do áudio.
- Animação de rosto/personagem expressivo não faz parte desta skill (formas, luz, textura e tipografia sim).
- Fontes: usa as do sistema (Liberation Serif/Noto Serif). Fonte própria: embutir via `@font-face` local.

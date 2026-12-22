# Experimento 03: "Especialista em IA é uma profissão temporária"

Vídeo horizontal (1920×1080, 30 fps, 2min25) feito a partir de um roteiro do Obsidian, com voz local e 12 cenas em HTML. O processo completo está em [`docs/Do-roteiro-ao-video.md`](../../docs/Do-roteiro-ao-video.md).

## Arquivos
| Arquivo | O que é |
|---|---|
| `roteiro.md` | o roteiro final, como está no Obsidian |
| `tools/narrar.py` | roteiro → `assets/narracao.wav` + `tempos.json` |
| `tools/cenas.py` | as 12 cenas (CSS, HTML e animação de cada uma) → `compositions/` |
| `tools/montar.py` | tempos + cenas + efeitos sonoros → `index.html` |
| `assets/base.css`, `assets/cena.js` | cores, crachá e funções de tempo usadas por todas as cenas |
| `tempos.json` | o segundo em que cada frase e palavra é dita |

O MP4, a narração, o GSAP e os efeitos sonoros não estão no repositório. Os comandos abaixo baixam ou geram tudo.

## Rodar
Requisitos: Node 22.19+, ffmpeg, Chrome/Chromium, Python 3.12 e [uv](https://docs.astral.sh/uv/).
```bash
npm install                     # GSAP, HyperFrames e efeitos sonoros
uv venv --python 3.12 .venv && uv pip install --python .venv/bin/python kokoro-onnx soundfile numpy
export HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_PYTHON=$PWD/.venv/bin/python
npx hyperframes tts "teste" --voice pm_alex --lang pt-br -o /tmp/x.wav   # baixa o modelo de voz (1ª vez)
npm run voz && npm run montar
npm run check && npm run render
```
No fim, o volume foi ajustado para o YouTube sem recodificar a imagem:
```bash
ffmpeg -i renders/especialista-ia.mp4 -c:v copy -af "acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 192k -movflags +faststart renders/final.mp4
```

## Ressalvas
- A frase do Síndrome (*Os Incríveis*, 2004) foi citada de memória. Falta conferir com a dublagem.
- Os posts, as fórmulas e o gráfico que aparecem na tela foram inventados para ilustrar.
- A voz é sintética. Marque isso ao publicar.

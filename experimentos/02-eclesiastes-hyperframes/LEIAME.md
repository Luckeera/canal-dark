# Experimento 02: Eclesiastes 3:1–2 no HyperFrames

> Texto bíblico não verificado (tradução/edição não conferida). Não publicar como está.

Mesma cena do experimento 01 (sol que desce = o tempo que passa), agora no [HyperFrames](https://github.com/heygen-com/hyperframes), com:
- **voz pt-BR local** (Kokoro, voz `pm_alex`, velocidade 0.82), uma frase por vez, com as pausas definidas no `roteiro.json`;
- **legenda palavra por palavra** (GSAP), no tempo da voz;
- **QA automático** (`tools/qa.sh`).

## Arquivos
| Arquivo | O que é |
|---|---|
| `roteiro.json` | frases, voz, velocidade, pausas |
| `tools/narrar.py` | roteiro → `narracao.wav` + `tempos.json` (frase medida; palavra estimada por sílabas) |
| `tools/gerar_cena.py` + `tools/cena.tpl.html` | `tempos.json` → `index.html` |
| `tools/qa.sh` | tela preta, quadro congelado, loudness, folhas de contato |
| `voz_*.wav` | as 3 vozes pt-BR do Kokoro para comparar |
| `eclesiastes-3-hyperframes.mp4` | resultado |

## Rodar
Requisitos: Node 22.19+, ffmpeg, Chrome/Chromium, Python 3.
```bash
npm install                                   # baixa o GSAP para lib/
python3 -m venv venv && ./venv/bin/pip install kokoro-onnx soundfile numpy
export HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_PYTHON=$PWD/venv/bin/python
npx hyperframes tts "teste" --voice pm_alex --lang pt-br -o /tmp/x.wav   # baixa o modelo Kokoro (1ª vez)
./venv/bin/python tools/narrar.py roteiro.json .
python3 tools/gerar_cena.py tools/cena.tpl.html tempos.json index.html
npm run check && npm run render
bash tools/qa.sh renders/ecl3.mp4 2
```
Com narração gravada no CapCut, troque o `narrar.py` por `../../skills/animador-9x16/sincronizar.py narracao.mp3 roteiro.json tempos.json`.

## Resultados (18/12/2026)
- Voz: ~4 s para gerar as 4 frases (CPU).
- Render: 19 s de vídeo, 1080×1920, 30 fps, em **43 s** (o renderizador próprio levava ~3 min para 18 s a 24 fps).
- `hyperframes check`: 0 erros; contraste WCAG AA em 40/40 checagens.
- QA: sem tela preta fora do fade final, sem quadro congelado, −17,3 LUFS, áudio e vídeo com 19,2 s.
- Whisper `small` acertou as palavras, mas errou os tempos em até 1,6 s; as pausas medidas com `ffmpeg silencedetect` bateram com os tempos conhecidos (±0,03 s). Ver `docs/Fluxo-de-producao.md`.

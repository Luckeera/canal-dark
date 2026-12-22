"""tempos.json -> assets/tempos.js + index.html (12 cenas, uma por parágrafo, voz e efeitos)."""
import json
d = json.load(open("tempos.json")); P = d["paragrafos"]; D = d["duracao"]
ini = [0 if i == 0 else round(p[0]["t0"] - .35, 2) for i, p in enumerate(P)]
open("assets/tempos.js", "w").write("window.TEMPOS=" + json.dumps(P, ensure_ascii=False) + ";")
W = lambda p, f, w=0: P[p-1][f-1]["palavras"][w][1]
# arquivo: (silêncio inicial a cortar, duração útil, volume)
S = {"whoosh": (.076, .45, .22), "pop": (.116, .5, .6), "key-press": (.075, .3, 1), "click-soft": (.048, .3, .5),
     "typing": (.455, 1.0, .5), "impact-bass-1": (.049, 1.9, .16)}
fx = [("impact-bass-1", W(1,1,9)), ("pop", W(1,2,3)), ("whoosh", ini[1]), ("pop", W(2,2,11)), ("pop", W(2,2,13)), ("pop", W(2,2,15)),
      ("typing", W(2,3,6)), ("whoosh", ini[2]), ("typing", W(3,2,2)), ("typing", W(3,3,2)), ("click-soft", W(3,4,8)), ("whoosh", ini[3]),
      ("impact-bass-1", W(4,2,7)+.5), ("typing", W(5,1,9)), ("typing", W(5,1,9)+1.05), ("click-soft", W(5,3,2)), ("typing", W(5,4,3)),
      ("whoosh", ini[5]), ("whoosh", ini[6]), ("impact-bass-1", W(7,3)), ("typing", W(8,1,4)), ("typing", W(8,2,3)), ("typing", W(8,3,4)),
      ("pop", W(9,1,3)), ("pop", W(9,1,7)), ("pop", W(9,4,6)), ("pop", W(9,4,8)), ("pop", W(9,4,10)), ("click-soft", W(9,5,1)),
      ("impact-bass-1", W(10,2)), ("click-soft", W(10,4,5)), ("whoosh", ini[10]), ("impact-bass-1", W(11,2,6)), ("whoosh", W(12,2,1))]
fx.sort(key=lambda x: x[1]); lanes = [0, 0]; som = []
for i, (n, t) in enumerate(fx):
    m, du, v = S[n]; t = round(t + .033, 2); l = 0 if lanes[0] <= t else 1; lanes[l] = t + du
    som.append(f'<audio id="fx{i+1}" src="assets/sfx/{n}.mp3" data-start="{t}" data-duration="{du}" data-media-start="{m}" data-volume="{v}" data-track-index="{11+l}"></audio>')
# cada cena fica 0,5 s a mais por baixo da seguinte, que se abre por cima dela
cenas = []
for i, t in enumerate(ini):
    fim = D if i == 11 else ini[i+1] + .5
    cenas.append(f'<div id="c{i+1}" data-composition-id="c{i+1}" data-composition-src="compositions/c{i+1}.html" data-start="{t}" data-duration="{fim-t:.2f}" data-track-index="{i%2}" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:{i+1}"></div>')
nl = "\n  "
open("index.html", "w").write(f'''<!doctype html>
<html lang="pt-BR" data-resolution="landscape">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<title>Especialista em IA é uma profissão temporária</title>
<link rel="stylesheet" href="assets/base.css" />
<script src="assets/gsap.min.js"></script>
<script src="assets/tempos.js"></script>
<script src="assets/cena.js"></script>
</head>
<body>
<!-- gerado por tools/montar.py -->
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1920" data-height="1080">
  {nl.join(cenas)}
  <audio id="narracao" src="assets/narracao.wav" data-start="0" data-duration="{D}" data-volume="1" data-track-index="10"></audio>
  {nl.join(som)}
</div>
<script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = gsap.timeline({{ paused: true }});</script>
</body>
</html>
''')

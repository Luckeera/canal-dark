"""tempos.json + cena.tpl.html -> index.html (HyperFrames).
Versos em pares (posição y do roteiro); cada palavra vira um <span data-t>."""
import json, sys, html
tpl, tempos, saida = sys.argv[1:4]
T = json.load(open(tempos)); fr = T['frases']
pares = [fr[i:i + 2] for i in range(0, len(fr), 2)]
blocos = []
for par in pares:
    sai = (par[-1]['t1'] + 1.0)
    for j, f in enumerate(par):
        spans = ' '.join(f'<span data-t="{p["t0"]:.3f}">{html.escape(p["w"])}</span>' for p in f['palavras'])
        top = 1360 + j * 190
        blocos.append(f'<div class="verso" style="top:{top}px" data-sai="{sai:.3f}">{spans}</div>')
s = open(tpl).read().replace('__DUR__', str(T['duracao'])).replace('__VERSOS__', '\n  '.join(blocos))
s = s.replace('__CREDITO__', 'Eclesiastes 3:1–2').replace('__TEMPOS__', json.dumps({'duracao': T['duracao']}))
open(saida, 'w').write(s); print('ok', saida)

"""Áudio do CapCut + roteiro -> tempos.json (mesmo formato do narrar.py).
Mede as pausas com ffmpeg silencedetect; cada trecho de voz = 1 frase do roteiro.
Palavras dentro da frase: estimadas por sílabas.
uso: python3 sincronizar.py narracao.mp3 roteiro.json tempos.json [--ruido -40] [--pausa 0.3]
"""
import json, re, subprocess, sys
aud, rot_p, out = sys.argv[1:4]
args = dict(zip(sys.argv[4::2], sys.argv[5::2]))
ruido, pausa = args.get('--ruido', '-40'), args.get('--pausa', '0.3')
rot = json.load(open(rot_p)); frases = rot['frases']
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', aud],
                           capture_output=True, text=True).stdout)
log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', aud, '-af',
                      f'silencedetect=noise={ruido}dB:d={pausa}', '-f', 'null', '-'], capture_output=True, text=True).stderr
ini = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]
fim = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
# trechos de voz = entre o fim de um silêncio e o início do próximo
cortes = sorted([(0.0, 'fim')] + [(t, 'ini') for t in ini] + [(t, 'fim') for t in fim] + [(dur, 'ini')])
voz, aberto = [], None
for t, k in cortes:
    if k == 'fim': aberto = t
    elif aberto is not None and t - aberto > 0.15: voz.append((aberto, t)); aberto = None
if len(voz) != len(frases):
    print(f'ERRO: {len(voz)} trechos de voz, {len(frases)} frases no roteiro.')
    for a, b in voz: print(f'  voz {a:6.2f}–{b:6.2f}')
    print('Ajuste --ruido (ex. -35 ou -45) ou --pausa, ou as pausas no CapCut.'); sys.exit(1)
def silabas(w): return max(1, len(re.findall(r'[aeiouáéíóúâêôãõàü]+', w.lower())))
res = []
for f, (a, b) in zip(frases, voz):
    ws = f['texto'].split(); p = [silabas(w) for w in ws]; tot = sum(p); t = a; pal = []
    for w, s in zip(ws, p):
        dt = (b - a) * s / tot; pal.append({'w': w, 't0': round(t, 3), 't1': round(t + dt, 3)}); t += dt
    res.append({'id': f['id'], 'texto': f['texto'], 't0': round(a, 3), 't1': round(b, 3), 'palavras': pal})
json.dump({'duracao': round(dur, 3), 'fonte': aud, 'frases': res,
           'nota': 'tempo de frase medido por silencedetect; palavra estimada por sílabas'},
          open(out, 'w'), ensure_ascii=False, indent=1)
for r in res: print(f"{r['id']}: {r['t0']:6.2f}–{r['t1']:6.2f}  {r['texto']}")
print(f'ok -> {out} ({dur:.2f}s)')

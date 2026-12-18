"""Narração por frase com Kokoro (local) -> narracao.wav + tempos.json.
Cada frase é sintetizada sozinha; o tempo de cada frase é exato (medido no áudio),
o de cada palavra é estimado por sílabas dentro da frase. Pausas são escolhidas no roteiro.
uso: python narrar.py roteiro.json saida_dir
"""
import json, re, sys, os
import numpy as np, soundfile as sf, kokoro_onnx

C = os.path.expanduser('~/.cache/hyperframes/tts')
rot = json.load(open(sys.argv[1])); out = sys.argv[2]
k = kokoro_onnx.Kokoro(f'{C}/models/kokoro-v1.0.onnx', f'{C}/voices/voices-v1.0.bin')
SR = 24000
def silabas(w):  # aproximação: grupos de vogais
    return max(1, len(re.findall(r'[aeiouáéíóúâêôãõàü]+', w.lower())))
def aparar(x, lim=0.01):  # tira silêncio das pontas, medindo onde a voz começa/acaba
    env = np.convolve(np.abs(x), np.ones(240) / 240, 'same')
    idx = np.where(env > lim * env.max())[0]
    return x[idx[0]:idx[-1] + 1] if len(idx) else x
pos = rot.get('respiro_inicial', 1.0)
audio = [np.zeros(int(pos * SR), np.float32)]
frases = []
for f in rot['frases']:
    s, sr = k.create(f['texto'], voice=rot['voz'], speed=rot.get('velocidade', 0.85), lang='pt-br')
    assert sr == SR
    s = aparar(np.asarray(s, np.float32)); d = len(s) / SR
    ws = f['texto'].split(); pes = [silabas(w) for w in ws]; tot = sum(pes); t = pos; pal = []
    for w, p in zip(ws, pes):
        dt = d * p / tot; pal.append({'w': w, 't0': round(t, 3), 't1': round(t + dt, 3)}); t += dt
    frases.append({'id': f['id'], 'texto': f['texto'], 't0': round(pos, 3), 't1': round(pos + d, 3), 'palavras': pal})
    pausa = f.get('pausa_depois', 0.6)
    audio += [s, np.zeros(int(pausa * SR), np.float32)]; pos += d + pausa
audio.append(np.zeros(int(rot.get('respiro_final', 2.5) * SR), np.float32))
a = np.concatenate(audio); a = 0.89 * a / np.abs(a).max()
sf.write(f'{out}/narracao.wav', a, SR)
json.dump({'duracao': round(len(a) / SR, 3), 'voz': rot['voz'], 'frases': frases,
           'nota': 'tempo de frase medido; tempo de palavra estimado por sílabas'},
          open(f'{out}/tempos.json', 'w'), ensure_ascii=False, indent=1)
print(f'{len(a)/SR:.2f}s ->', out)

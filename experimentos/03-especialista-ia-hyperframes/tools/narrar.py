"""Roteiro do Obsidian -> assets/narracao.wav + tempos.json (tempo de frase medido; de palavra, estimado por sílabas).
uso: .venv/bin/python tools/narrar.py "<Roteiro.md>"
"""
import hashlib, json, os, re, sys
import numpy as np, soundfile as sf, kokoro_onnx

FALA = [("Claude Code", "Clôd Côud"), ("Claude", "Clôd"), ("GitHub", "guít râb"), ("Git", "guít"), ("OpenAI", "ôpen êi ái"),
        ("Anthropic", "antrópic"), ("Google", "gúgou"), ("GPT", "gê pê tê"), ("SEO", "éssiêó"), ("IA", "iá"),
        ("prompt", "prômpt"), ("skill", "isquíl"), ("Skill", "Isquíl"), ("marketing", "márquetim"), ("Instagram", "Ínstagram")]
C = os.path.expanduser("~/.cache/hyperframes/tts")
SR = 24000

def fala(t):
    for a, b in FALA:
        t = re.sub(rf"\b{a}\b", b, t)
    return t.replace('"', "")

def silabas(w):
    return max(1, len(re.findall(r"[aeiouáéíóúâêôãõàü]+", w.lower())))

def aparar(x):
    env = np.convolve(np.abs(x), np.ones(240) / 240, "same")
    i = np.where(env > 0.01 * env.max())[0]
    return x[i[0]:i[-1] + 1]

corpo = open(sys.argv[1], encoding="utf-8").read().split("---", 2)[2].strip()
pars = [re.findall(r'.+?[.?!:]"?(?=\s|$)', p) for p in corpo.split("\n\n")]
assert " ".join(" ".join(p) for p in pars).split() == corpo.split(), "o corte em frases perdeu texto"
k = kokoro_onnx.Kokoro(f"{C}/models/kokoro-v1.0.onnx", f"{C}/voices/voices-v1.0.bin")
os.makedirs(".cache-voz", exist_ok=True)
pos, audio, out = 0.5, [np.zeros(int(0.5 * SR), np.float32)], []
for p in pars:
    fs = []
    for i, f in enumerate(p):
        c = f".cache-voz/{hashlib.md5(fala(f.strip()).encode()).hexdigest()}.npy"  # só regera frase que mudou
        if not os.path.exists(c):
            np.save(c, k.create(fala(f.strip()), voice="pm_alex", speed=1.0, lang="pt-br")[0])
        s = np.load(c)
        s = aparar(np.asarray(s, np.float32)); d = len(s) / SR
        ws = f.split(); pes = [silabas(fala(w)) for w in ws]; t = pos; pal = []
        for w, q in zip(ws, pes):
            pal.append([w, round(t, 2)]); t += d * q / sum(pes)
        fs.append({"texto": f.strip(), "t0": round(pos, 2), "t1": round(pos + d, 2), "palavras": pal})
        pausa = 0.75 if i == len(p) - 1 else 0.3
        audio += [s, np.zeros(int(pausa * SR), np.float32)]; pos += d + pausa
    out.append(fs)
audio.append(np.zeros(int(3 * SR), np.float32))
a = np.concatenate(audio); sf.write("assets/narracao.wav", 0.89 * a / np.abs(a).max(), SR)
json.dump({"duracao": round(len(a) / SR, 2), "paragrafos": out}, open("tempos.json", "w"), ensure_ascii=False, indent=1)
print(round(len(a) / SR, 2), "s")

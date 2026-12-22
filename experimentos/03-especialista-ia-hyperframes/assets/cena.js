// Tempos vindos da voz. cue(p,f,w): palavra w (0 = primeira) da frase f do parágrafo p, em segundos da cena.
window.cenaIni = p => (p === 1 ? 0 : window.TEMPOS[p - 1][0].t0 - 0.35);
window.cue = (p, f, w = 0) => window.TEMPOS[p - 1][f - 1].palavras[w][1] - window.cenaIni(p);
window.digitar = (tl, sel, t, dur) => {
  const el = document.querySelector(sel), txt = el.textContent;
  el.setAttribute("aria-label", txt);
  el.innerHTML = [...txt].map(c => `<span>${c === "<" ? "&lt;" : c}</span>`).join("");
  const n = el.children.length;
  tl.fromTo(el.children, { opacity: 0 }, { opacity: 1, duration: 0.01, stagger: dur / n }, t);
};
// Revela a cena crescendo de um retângulo (top right bottom left, px) até o quadro inteiro.
window.abrir = (tl, sel, de, dur = 0.45, ease = "power3.inOut") =>
  tl.fromTo(sel, { clipPath: `inset(${de})` }, { clipPath: "inset(0px 0px 0px 0px round 0px)", duration: dur, ease }, 0);

"""Escreve compositions/cN.html: cada cena é (css, html, js); o invólucro é igual em todas."""
def cena(n, fundo, css, html, js):
    open(f"compositions/c{n}.html", "w").write(f'''<template>
<style>
#root{{position:absolute;inset:0}}
{css.strip()}
</style>
<div id="root" data-composition-id="c{n}" data-width="1920" data-height="1080">
<div id="c{n}-palco" class="stage {fundo}">
{html.strip()}
</div>
</div>
<script>
(() => {{
const tl = gsap.timeline({{ paused: true }}), T = (f, w) => cue({n}, f, w);
{js.strip()}
window.__timelines["c{n}"] = tl;
}})();
</script>
</template>
''')
def cracha(cargo, extra=""):
    return f'<div class="furo"></div><div class="foto"></div><div class="cargo">{"".join(f"<b>{l}</b>" for l in cargo)}</div><div class="barras"></div>{extra}'

cena(1, "yel", '''
#c1-fita{left:1319px;top:-420px;width:44px;height:560px;background:var(--ink)}
#c1-cracha{left:1068px;top:118px;font-size:21px}
#c1-pend{left:0;top:0;width:1920px;height:1080px;transform-origin:1341px -420px}
#c1-val{position:absolute;left:1.6em;right:1.6em;top:26em;height:4.2em;border:.22em solid var(--r);color:var(--r);background:#fff;text-align:center;font:700 1em/3.7em "Space Mono",monospace}
#c1-val span{font-size:1.75em;letter-spacing:-.02em}
#c1-t1,#c1-t2{left:150px;width:860px}
#c1-t1{top:330px;font-size:132px}
#c1-t2{top:340px;font-size:112px}
#c1-t2 div{position:relative;width:max-content}
#c1-risco{left:-10px;top:62px;width:520px;height:16px;background:var(--r);transform-origin:0 50%}
''', f'''
<div id="c1-t1" class="abs disp">Engenharia<br>de prompt</div>
<div id="c1-t2" class="abs disp"><div id="c1-p">percepção<br>minha</div><div id="c1-v" style="margin-top:56px;opacity:.99">verdade<i id="c1-risco" class="abs"></i></div></div>
<div id="c1-pend" class="abs"><div id="c1-fita" class="abs"></div><div id="c1-cracha" class="abs cracha">{cracha(["ENGENHEIRO","DE PROMPT"],'<div id="c1-val"><span>VAL.: EM BREVE</span></div>')}</div></div>
''', '''
tl.fromTo("#c1-pend", { rotation: 9 }, { keyframes: { rotation: [9, -6, 4, -2.4, 1.2, 0], easeEach: "sine.inOut" }, duration: 4.6 }, 0);
tl.fromTo("#c1-t1", { opacity: 0.25, filter: "blur(8px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.35, ease: "power4.out" }, 0.1);
tl.fromTo("#c1-val", { opacity: 0, scale: 2.4, rotation: -14 }, { opacity: 1, scale: 1, rotation: -5, duration: 0.22, ease: "power4.in" }, T(1, 9) - 0.18);
tl.to("#c1-t1", { opacity: 0, filter: "blur(8px)", duration: 0.2 }, T(2, 0) + 0.1);
tl.fromTo("#c1-p", { opacity: 0, filter: "blur(8px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.2 }, T(2, 3));
tl.fromTo("#c1-v", { opacity: 0 }, { opacity: 1, duration: 0.15 }, T(2, 5));
tl.fromTo("#c1-risco", { scaleX: 0 }, { scaleX: 1, duration: 0.3, ease: "power3.out" }, T(2, 6) + 0.25);
tl.fromTo("#c1-pend", { scale: 1, x: 0, y: 0 }, { scale: 1.35, x: -30, y: -190, duration: 1.4, ease: "power2.inOut" }, T(2, 12));
''')

posts = ["7 prompts que vão mudar a sua vida", "O prompt secreto que ninguém te conta", "Comenta PROMPT que eu te mando", "Você está usando o ChatGPT errado", "Engenharia de prompt: do zero ao avançado", "Copie e cole este prompt agora"]
cena(2, "wht", '''
#c2-feed{left:150px;top:90px;width:820px}
.c2-post{height:300px;margin-bottom:36px;background:#fff;border:3px solid var(--ink);border-radius:20px;padding:34px 40px}
.c2-post i{display:inline-block;width:56px;height:56px;border-radius:50%;background:var(--ink);vertical-align:middle;margin-right:20px}
.c2-post em{font:400 28px "Space Mono",monospace;font-style:normal;color:#4d4c45}
.c2-post p{font:700 50px/1.12 "Inter",sans-serif;margin-top:26px}
.c2-post:nth-child(2n+1){background:var(--y)}
#c2-asp{left:1060px;top:420px;font-size:86px}
#c2-nao{left:150px;top:180px;font-size:64px;font-weight:700}
.c2-lab{top:400px;width:500px;height:300px;border:4px solid var(--ink);border-radius:20px;background:#fff;text-align:center;font-size:72px;line-height:290px}
#c2-caixa{left:460px;top:450px;width:1000px;height:170px;border-radius:34px;background:#fff;border:4px solid var(--ink);font-size:48px;line-height:160px;padding-left:50px}
#c2-usar{left:460px;top:372px;font-size:40px;font-weight:700}
.c2-f{font:400 42px/1.2 "Space Mono",monospace;color:var(--b);white-space:nowrap}
''', f'''
<div id="c2-feed" class="abs">{"".join(f'<div class="c2-post"><i></i><em>especialista em IA</em><p>{p}</p></div>' for p in posts)}</div>
<div id="c2-asp" class="abs disp">“especialistas”</div>
<div id="c2-g2"><div id="c2-nao" class="abs">Não é de quem constrói a IA</div>
<div id="c2-l1" class="abs c2-lab disp" style="left:150px">Google</div><div id="c2-l2" class="abs c2-lab disp" style="left:710px">Anthropic</div><div id="c2-l3" class="abs c2-lab disp" style="left:1270px">OpenAI</div></div>
<div id="c2-g3"><div id="c2-usar" class="abs">Usar a ferramenta</div><div id="c2-caixa" class="abs"><span id="c2-dig">resume esse texto pra mim</span></div>
<div class="abs c2-f" style="left:170px;top:150px">P(resposta | prompt) = Σ contexto · e^(−λ·dúvida)</div>
<div class="abs c2-f" style="left:1230px;top:270px">∂clareza / ∂prompt ≥ θ</div>
<div class="abs c2-f" style="left:170px;top:700px">lim persona→∞ qualidade(persona)</div>
<div class="abs c2-f" style="left:1150px;top:750px">∫ instrução · dt ≈ mágica</div>
<div class="abs c2-f" style="left:330px;top:880px">prompt* = argmax [ tom ⊗ formato ⊗ “por favor” ]</div></div>
''', '''
abrir(tl, "#c2-palco", "290px 490px 520px 1180px round 20px");
tl.fromTo("#c2-feed", { y: 500 }, { y: -40, duration: 1.1, ease: "expo.out" }, 0);
tl.to("#c2-feed", { y: -700, duration: 0.9, ease: "power3.inOut" }, T(1, 8));
tl.to("#c2-feed", { y: -1036, duration: 0.9, ease: "power3.inOut" }, T(1, 12) + 0.1);
tl.fromTo("#c2-asp", { opacity: 0, filter: "blur(8px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.2 }, T(1, 13));
tl.to("#c2-feed", { x: -1100, duration: 0.45, ease: "power3.in" }, T(2, 0) - 0.1);
tl.to("#c2-asp", { x: 1000, duration: 0.45, ease: "power3.in" }, T(2, 0) - 0.1);
tl.fromTo("#c2-nao", { opacity: 0 }, { opacity: 1, duration: 0.2 }, T(2, 3));
[["#c2-l1", 11], ["#c2-l2", 13], ["#c2-l3", 15]].forEach(([s, w]) => tl.fromTo(s, { opacity: 0, scale: 0.8 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.4)" }, T(2, w)));
tl.to(["#c2-l1", "#c2-l2", "#c2-l3"], { y: 800, duration: 0.45, stagger: 0.06, ease: "power3.in" }, T(3, 0) - 0.1);
tl.to("#c2-nao", { opacity: 0, duration: 0.2 }, T(3, 0));
tl.fromTo("#c2-caixa", { opacity: 0, scaleX: 0.3 }, { opacity: 1, scaleX: 1, duration: 0.5, ease: "expo.out" }, T(3, 4));
tl.fromTo("#c2-usar", { opacity: 0 }, { opacity: 1, duration: 0.2 }, T(3, 7));
digitar(tl, "#c2-dig", T(3, 6), 1.1);
document.querySelectorAll(".c2-f").forEach((f, i) => tl.fromTo(f, { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: 0.9, ease: "power2.out" }, T(3, [15, 17, 19, 21, 22][i])));
''')

cena(3, "drk", '''
#c3-a{position:absolute;inset:0}
#c3-prof{position:absolute;inset:0;background:#10245F}
.c3-pal{left:0;width:1920px;text-align:center;top:360px;font-size:214px}
#c3-agua{left:0;top:425px;width:1920px;height:6px;background:var(--y)}
#c3-sup{left:192px;top:250px;font-size:46px;font-weight:700;color:var(--y)}
#c3-term{left:260px;top:220px;width:1400px;height:640px}
#c3-term p{position:absolute;left:44px;font-size:42px;white-space:pre}
#c3-l3,#c3-l6{color:var(--y)}
#c3-pronto{left:1130px;top:610px;font-size:92px;color:var(--ink);background:var(--y);padding:24px 40px}
#c3-skill{left:560px;top:130px;width:800px;height:780px;background:#fff;border-radius:20px;color:var(--ink)}
#c3-magia{position:absolute;inset:0;border-radius:20px;background:var(--b);color:#fff;text-align:center}
#c3-magia b{display:block;font:400 230px/1 "Archivo Black",sans-serif;color:var(--y);margin-top:180px}
#c3-magia span{display:block;font-size:92px;margin-top:20px}
#c3-txt{position:absolute;left:64px;top:60px;font:400 42px/1.62 "Space Mono",monospace;white-space:pre}
''', '''
<div id="c3-a"><div id="c3-prof" style="clip-path:inset(428px 0 0 0)"></div>
<div class="abs c3-pal disp" style="color:var(--y);clip-path:inset(-20px 0 147px 0)" data-layout-allow-overlap>programação</div>
<div class="abs c3-pal disp" style="color:#3D5BB8;clip-path:inset(68px 0 -60px 0)" aria-hidden="true" data-layout-ignore>programação</div>
<div id="c3-agua" class="abs"></div><div id="c3-sup" class="abs">só o superficial</div></div>
<div id="c3-term" class="abs janela"><div class="barra">terminal</div>
<p id="c3-l1" style="top:100px">$ git push origin main</p><p id="c3-l2" style="top:170px;color:#C9C8BE">To github.com/eu/meu-projeto</p><p id="c3-l3" style="top:235px">   main -> main</p>
<p id="c3-l4" style="top:350px">$ npm run dev</p><p id="c3-l5" style="top:420px;color:#C9C8BE">servidor em localhost:3000</p><p id="c3-l6" style="top:485px">na minha máquina: ok</p></div>
<div id="c3-pronto" class="abs disp">pronto!</div>
<div id="c3-skill" class="abs"><div id="c3-txt" data-layout-allow-overlap data-layout-allow-occlusion><b>SKILL.md</b>

Quando pedirem um resumo:

1. Leia o texto inteiro.
2. Resuma em 3 frases.
3. Não invente nada.</div><div id="c3-magia"><b>✦</b><span class="disp">skill</span></div></div>
''', '''
abrir(tl, "#c3-palco", "1080px 0px 0px 0px", 0.5);
tl.fromTo("#c3-sup", { opacity: 0 }, { opacity: 1, duration: 0.2 }, T(1, 6));
tl.fromTo("#c3-agua", { scaleX: 0 }, { scaleX: 1, duration: 0.8, ease: "expo.out" }, T(1, 3));
tl.fromTo("#c3-a", { y: 0 }, { y: -1080, duration: 0.6, ease: "power3.inOut" }, T(2, 0) - 0.3);
tl.fromTo("#c3-term", { y: 1000 }, { y: 0, duration: 0.6, ease: "power3.inOut" }, T(2, 0) - 0.3);
digitar(tl, "#c3-l1", T(2, 2), 1.0);
tl.fromTo("#c3-l2", { opacity: 0 }, { opacity: 1, duration: 0.05 }, T(2, 6));
tl.fromTo("#c3-l3", { opacity: 0 }, { opacity: 1, duration: 0.05 }, T(2, 9));
digitar(tl, "#c3-l4", T(3, 0), 0.7);
tl.fromTo("#c3-l5", { opacity: 0 }, { opacity: 1, duration: 0.05 }, T(3, 3));
tl.fromTo("#c3-l6", { opacity: 0 }, { opacity: 1, duration: 0.05 }, T(3, 5));
tl.fromTo("#c3-pronto", { opacity: 0, scale: 1.8, rotation: -12 }, { opacity: 1, scale: 1, rotation: -6, duration: 0.2, ease: "power4.in" }, T(3, 8) - 0.15);
tl.to(["#c3-term", "#c3-pronto"], { x: -1900, duration: 0.4, ease: "power3.in" }, T(4, 0) - 0.25);
tl.fromTo("#c3-skill", { x: 1700 }, { x: 0, duration: 0.6, ease: "expo.out" }, T(4, 0) + 0.1);
tl.fromTo("#c3-magia b", { scale: 0.3, rotation: -90 }, { scale: 1, rotation: 0, duration: 0.7, ease: "back.out(1.6)" }, T(4, 3));
tl.fromTo("#c3-magia", { clipPath: "inset(0% 0% 0% 0%)" }, { clipPath: "inset(0% 0% 100% 0%)", duration: 0.5, ease: "power3.inOut" }, T(4, 7));
''')

cena(4, "yel", '''
#c4-bloco{left:210px;top:330px;width:1500px;height:750px;background:var(--ink);transform-origin:50% 100%}
#c4-dif{left:210px;top:370px;width:1500px;text-align:center;font-size:150px;color:var(--y)}
#c4-a,#c4-b{left:0;width:1920px;text-align:center;font-size:104px}
#c4-a{top:150px}#c4-b{top:330px;font-size:150px}
''', '''
<div id="c4-bloco" class="abs"></div>
<div id="c4-dif" class="abs disp">dificuldade</div>
<div id="c4-a" class="abs disp">O problema é outro</div>
<div id="c4-b" class="abs disp">A ferramenta<br>ficou fácil</div>
''', '''
abrir(tl, "#c4-palco", "130px 560px 170px 560px round 20px");
tl.fromTo("#c4-a", { opacity: 0, filter: "blur(8px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.2 }, T(1, 3));
tl.to("#c4-a", { opacity: 0, duration: 0.2 }, T(2, 4));
tl.fromTo("#c4-bloco", { scaleY: 1 }, { scaleY: 0.24, duration: 0.6, ease: "power4.in" }, T(2, 7) - 0.1);
tl.fromTo("#c4-dif", { y: 0, scale: 1 }, { y: 542, scale: 0.6, duration: 0.6, ease: "power4.in" }, T(2, 7) - 0.1);
tl.fromTo("#c4-b", { opacity: 0, filter: "blur(8px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.2 }, T(2, 7) + 0.3);
''')

cena(5, "wht", '''
#c5-ano{left:210px;top:150px;font-size:88px}
#c5-chat{left:210px;top:330px;width:1500px;height:430px;background:#fff;border:4px solid var(--ink);border-radius:40px}
#c5-chat p{position:absolute;left:60px;width:1380px;font-size:58px;line-height:1.35}
#c5-per{top:50px}#c5-ped{top:300px;font-weight:700}
#c5-tec{left:1130px;top:690px;font-size:76px;background:var(--y);padding:22px 40px}
#c5-term{left:110px;top:200px;width:780px;height:680px}
#c5-term p{position:absolute;left:40px;top:100px;width:700px;font-size:42px;line-height:1.5}
#c5-ok{top:330px!important;color:var(--y)}
#c5-nav{left:940px;top:200px;width:870px;height:680px;background:#fff;border:4px solid var(--ink);border-radius:18px;overflow:hidden}
#c5-nav>div{position:absolute}
.c5-pao{top:400px;width:240px;height:220px;border-radius:14px;background:#F0E3C4;overflow:hidden}
.c5-pao i{position:absolute;left:40px;top:50px;width:160px;height:92px;border-radius:80px 80px 24px 24px;background:#B8742A}
.c5-pao u{position:absolute;left:40px;top:172px;width:160px;height:16px;background:var(--ink)}
''', '''
<div id="c5-a"><div id="c5-ano" class="abs disp">Início do GPT</div><div id="c5-hoje" class="abs disp" style="left:210px;top:150px;font-size:88px">Hoje</div>
<div id="c5-chat" class="abs"><p id="c5-per">Finja que você é um redator sênior, com 20 anos de experiência e vários prêmios.</p><p id="c5-ped">Resuma este texto.</p></div>
<div id="c5-tec" class="abs disp">“técnica”</div></div>
<div id="c5-b"><div id="c5-term" class="abs janela"><div class="barra">Claude Code</div><p id="c5-cmd">&gt; faz um site pra minha padaria</p><p id="c5-ok">Pronto. O site está em index.html</p></div>
<div id="c5-nav" class="abs"><div class="c5-x" style="left:0;top:0;width:870px;height:90px;background:var(--ink)"></div><div class="c5-x disp" style="left:50px;top:140px;font-size:72px">Padaria do bairro</div><div class="c5-x" style="left:50px;top:250px;width:330px;height:90px;border-radius:45px;background:var(--y);font-weight:700;font-size:36px;line-height:90px;text-align:center">Fazer pedido</div>
<div class="c5-x c5-pao" style="left:50px"><i></i><u></u></div><div class="c5-x c5-pao" style="left:315px"><i style="border-radius:50%"></i><u></u></div><div class="c5-x c5-pao" style="left:580px"><i style="border-radius:20px"></i><u></u></div></div></div>
''', '''
abrir(tl, "#c5-palco", "900px 210px 0px 210px");
tl.fromTo("#c5-ano", { opacity: 0 }, { opacity: 1, duration: 0.2 }, T(1, 2));
digitar(tl, "#c5-per", T(1, 9), 2.2);
digitar(tl, "#c5-ped", T(1, 17), 0.6);
tl.fromTo("#c5-tec", { opacity: 0, scale: 1.7, rotation: 8 }, { opacity: 1, scale: 1, rotation: -4, duration: 0.2, ease: "power4.in" }, T(2, 2) - 0.15);
tl.to("#c5-ano", { opacity: 0, duration: 0.12 }, T(3, 0));
tl.fromTo("#c5-hoje", { opacity: 0 }, { opacity: 1, duration: 0.12 }, T(3, 0) + 0.12);
tl.to(["#c5-per", "#c5-tec"], { opacity: 0, filter: "blur(8px)", duration: 0.25 }, T(3, 1));
tl.to("#c5-ped", { y: -165, scale: 1.35, transformOrigin: "0% 50%", duration: 0.6, ease: "power3.inOut" }, T(3, 1) + 0.1);
tl.fromTo("#c5-a", { x: 0 }, { x: -1920, duration: 0.6, ease: "power3.inOut" }, T(4, 0) - 0.2);
tl.fromTo("#c5-b", { x: 1920 }, { x: 0, duration: 0.6, ease: "power3.inOut" }, T(4, 0) - 0.2);
digitar(tl, "#c5-cmd", T(4, 3), 1.3);
tl.fromTo("#c5-b .c5-x", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.35, stagger: 0.18, ease: "power4.out" }, T(4, 10));
tl.fromTo("#c5-ok", { opacity: 0 }, { opacity: 1, duration: 0.1 }, T(4, 11));
''')

cena(6, "drk", '''
#c6-tudo{left:0;top:300px;width:1920px;text-align:center;font-size:420px;color:var(--y)}
.c6-p{top:0;width:480px;height:1080px;overflow:hidden}
.c6-p span{position:absolute;left:0;width:480px;top:830px;text-align:center;font-size:58px}
.c6-p svg{position:absolute;left:40px;top:260px;width:400px;height:480px;overflow:visible}
''', '''
<div id="c6-tudo" class="abs disp">tudo</div>
<div id="c6-p1" class="abs c6-p" style="left:0;background:var(--b);color:#fff"><svg viewBox="0 0 400 480"><path d="M20 20V440H390" stroke="#fff" stroke-width="6" fill="none"/><path id="c6-cur" d="M20 400C110 400 120 90 200 90S290 330 385 60" stroke="#FFD21F" stroke-width="12" fill="none" pathLength="100" stroke-dasharray="100 120" stroke-dashoffset="110"/></svg><span class="disp">matemática</span></div>
<div id="c6-p2" class="abs c6-p" style="left:480px;background:var(--w);color:var(--ink)"><svg viewBox="0 0 400 480"><rect x="30" y="0" width="340" height="460" fill="#fff" stroke="#16150F" stroke-width="6"/><g id="c6-lin" fill="#16150F"><rect x="75" y="50" width="160" height="22"/><rect x="75" y="110" width="250" height="12"/><rect x="75" y="150" width="235" height="12"/><rect x="75" y="190" width="250" height="12"/><rect x="75" y="230" width="210" height="12"/><rect x="75" y="270" width="250" height="12"/><rect x="75" y="310" width="240" height="12"/><rect x="75" y="350" width="130" height="12"/></g></svg><span class="disp">livros</span></div>
<div id="c6-p3" class="abs c6-p" style="left:960px;background:var(--y);color:var(--ink)"><svg viewBox="0 0 400 480"><defs><clipPath id="c6-m"><rect width="400" height="460"/></clipPath></defs><g clip-path="url(#c6-m)"><rect width="400" height="460" fill="#BFD3F5"/><circle id="c6-sol" cx="280" cy="130" r="58" fill="#D92B16"/><path id="c6-m1" d="M-40 460L130 190L300 460Z" fill="#2347D9"/><path id="c6-m2" d="M130 460L290 270L460 460Z" fill="#16150F"/></g></svg><span class="disp">imagens</span></div>
<div id="c6-p4" class="abs c6-p" style="left:1440px;background:var(--r);color:#fff"><svg viewBox="0 0 400 480"><rect x="0" y="446" width="400" height="10" fill="#fff"/><g fill="none" stroke="#fff" stroke-width="4" opacity=".55"><circle cx="70" cy="110" r="50"/><circle cx="130" cy="230" r="50"/></g><circle id="c6-bola" cx="200" cy="394" r="50" fill="#FFD21F"/></svg><span class="disp">animações</span></div>
''', '''
abrir(tl, "#c6-palco", "204px 114px 204px 944px round 18px");
tl.fromTo("#c6-tudo", { opacity: 0, filter: "blur(8px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.18 }, T(1, 9) - 0.05);
[["#c6-p1", 6], ["#c6-p2", 8], ["#c6-p3", 12], ["#c6-p4", 14]].forEach(([s, w], i) =>
  tl.fromTo(s, { y: i % 2 ? -1080 : 1080 }, { y: 0, duration: 0.55, ease: "expo.out" }, T(2, w) - 0.2));
tl.to("#c6-cur", { strokeDashoffset: 0, autoRound: false, duration: 1.0, ease: "power1.inOut" }, T(2, 6) + 0.2);
tl.fromTo("#c6-lin rect", { scaleX: 0 }, { scaleX: 1, duration: 0.22, stagger: 0.13, ease: "none" }, T(2, 8) + 0.1);
tl.fromTo("#c6-sol", { y: 260 }, { y: 0, duration: 0.8, ease: "power3.out" }, T(2, 12) + 0.2);
tl.fromTo(["#c6-m1", "#c6-m2"], { y: 300 }, { y: 0, duration: 0.6, stagger: 0.12, ease: "expo.out" }, T(2, 12));
tl.fromTo("#c6-bola", { y: 0 }, { y: -330, duration: 0.42, ease: "power2.out", yoyo: true, repeat: 3 }, T(2, 14) - 0.05);
''')

cena(7, "wht", '''
#c7-svg{left:0;top:0;width:1920px;height:1080px}
.c7-l{font-size:44px;font-weight:700;white-space:nowrap}
#c7-sem{left:490px;top:380px;width:940px;padding:50px 0;text-align:center;font-size:130px;background:var(--y)}
''', '''
<svg id="c7-svg" class="abs" viewBox="0 0 1920 1080" fill="none"><path d="M260 150V850H1680" stroke="#16150F" stroke-width="6"/>
<path id="c7-esp" d="M260 400H1660" stroke="#D92B16" stroke-width="14" pathLength="100" stroke-dasharray="100 120" stroke-dashoffset="110"/>
<path id="c7-tod" d="M260 800C800 790 1050 640 1300 400C1400 305 1500 240 1640 200" stroke="#2347D9" stroke-width="14" pathLength="100" stroke-dasharray="100 120" stroke-dashoffset="110"/><circle id="c7-x" cx="1300" cy="400" r="30" fill="#FFD21F" stroke="#16150F" stroke-width="8"/></svg>
<div id="c7-a" class="abs c7-l" style="left:300px;top:320px;color:var(--r)">o que o especialista sabe</div>
<div id="c7-b" class="abs c7-l" style="left:300px;top:630px;color:var(--b)">o que todo mundo sabe</div>
<div class="abs c7-l" style="left:260px;top:875px">hoje</div><div id="c7-am" class="abs c7-l" style="left:1210px;top:875px">amanhã</div>
<div class="abs" style="left:192px;top:965px;font-size:28px;color:#55544c">Gráfico ilustrativo, sem dados medidos</div>
<div id="c7-sem" class="abs disp" data-layout-allow-occlusion>Sem curso.</div>
''', '''
abrir(tl, "#c7-palco", "0px 0px 0px 1920px", 0.5);
tl.fromTo("#c7-b", { opacity: 0 }, { opacity: 1, duration: 0.2 }, T(2, 7));
tl.to("#c7-tod", { strokeDashoffset: 45, autoRound: false, duration: 2.6, ease: "power1.inOut" }, T(2, 1));
tl.fromTo("#c7-a", { opacity: 0 }, { opacity: 1, duration: 0.2 }, T(2, 15));
tl.to("#c7-esp", { strokeDashoffset: 0, autoRound: false, duration: 1.0, ease: "power2.out" }, T(2, 14));
tl.to("#c7-tod", { strokeDashoffset: 0, autoRound: false, duration: 1.5, ease: "power2.inOut" }, T(2, 18));
tl.fromTo("#c7-x", { scale: 0, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.35, ease: "back.out(1.6)" }, T(2, 22));
tl.fromTo("#c7-am", { opacity: 0 }, { opacity: 1, duration: 0.15 }, T(2, 22));
tl.fromTo("#c7-sem", { opacity: 0, scale: 1.8, rotation: 6 }, { opacity: 1, scale: 1, rotation: -3, duration: 0.2, ease: "power4.in" }, T(3, 0) - 0.15);
''')

cena(8, "yel", '''
#c8-cv{left:460px;top:90px;width:1000px;height:1300px;background:#fff;box-shadow:0 24px 60px rgba(22,21,15,.25);padding:80px 90px}
#c8-cv h2{font-size:92px;font-weight:400}
#c8-cv h3{font-size:40px;margin-top:70px;padding-bottom:16px;border-bottom:4px solid var(--ink)}
.c8-i{position:relative;width:max-content;font-size:58px;margin-top:48px}
.c8-i i{position:absolute;left:-10px;right:-10px;top:34px;height:12px;background:var(--r);transform-origin:0 50%}
#c8-busca{left:260px;top:440px;width:1400px;height:150px;border-radius:75px;background:#fff;border:5px solid var(--ink);font-size:46px;line-height:138px;padding-left:64px;white-space:nowrap}
#c8-cot{left:0;top:680px;width:1920px;text-align:center;font-size:110px}
''', '''
<div id="c8-cv" class="abs"><h2 class="disp">Currículo</h2><h3>Habilidades</h3><div class="c8-i"><span id="c8-1">Saber usar o Google</span><i id="c8-r1"></i></div><div class="c8-i"><span id="c8-2">Saber usar o Instagram</span><i id="c8-r2"></i></div></div>
<div id="c8-busca" class="abs mono"><span id="c8-q">"bolo de milho" site:.br filetype:pdf</span></div>
<div id="c8-cot" class="abs disp">só o cotidiano</div>
''', '''
abrir(tl, "#c8-palco", "380px 560px 510px 560px");
tl.fromTo("#c8-cv", { y: 1000, rotation: 5 }, { y: 0, rotation: -1.5, duration: 0.8, ease: "expo.out" }, 0.15);
digitar(tl, "#c8-1", T(1, 4), 1.1);
tl.fromTo("#c8-r1", { scaleX: 0 }, { scaleX: 1, duration: 0.25, ease: "power3.out" }, T(1, 8) + 0.35);
digitar(tl, "#c8-2", T(2, 2), 1.0);
tl.fromTo("#c8-r2", { scaleX: 0 }, { scaleX: 1, duration: 0.25, ease: "power3.out" }, T(2, 6) + 0.3);
tl.to("#c8-cv", { y: 1100, rotation: -6, duration: 0.5, ease: "power3.in" }, T(3, 0) - 0.1);
tl.fromTo("#c8-busca", { opacity: 0, scaleX: 0.4 }, { opacity: 1, scaleX: 1, duration: 0.5, ease: "expo.out" }, T(3, 2));
digitar(tl, "#c8-q", T(3, 4), 1.4);
tl.fromTo("#c8-cot", { opacity: 0, filter: "blur(8px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.2 }, T(3, 12));
''')

cena(9, "drk", '''
.c9-c{top:130px;font-size:20px}
#c9-ex{left:760px;top:430px;width:400px;text-align:center;font-size:84px;color:var(--y)}
#c9-n{left:0;top:440px;width:1920px;text-align:center;font-size:110px}
#c9-n span{position:relative}
#c9-r{position:absolute;left:-20px;right:-20px;top:56px;height:16px;background:var(--r);transform-origin:0 50%}
.c9-b{height:170px;text-align:center;font-size:92px;line-height:166px;color:var(--ink)}
#c9-t{left:0;top:110px;width:1920px;text-align:center;font-size:60px;font-weight:700}
#c9-g{left:810px;top:290px;width:300px;height:100px;background:var(--r);color:#fff;text-align:center;font-size:52px;line-height:98px}
''', f'''
<div id="c9-c1" class="abs cracha c9-c" style="left:200px">{cracha(["ESPECIALISTA","EM SEO"])}</div>
<div id="c9-c2" class="abs cracha c9-c" style="left:1200px">{cracha(["GESTOR DE","TRÁFEGO"])}</div>
<div id="c9-ex" class="abs disp">Existe.</div>
<div id="c9-n" class="abs disp"><span>“saber usar o Google”<i id="c9-r"></i></span></div>
<div id="c9-t" class="abs">O que eles vendem</div>
<div id="c9-b1" class="abs disp c9-b" style="left:260px;width:1400px;top:750px;background:var(--y)">marketing</div>
<div id="c9-b2" class="abs disp c9-b" style="left:360px;width:1200px;top:570px;background:var(--w)">negócio</div>
<div id="c9-b3" class="abs disp c9-b" style="left:460px;width:1000px;top:390px;background:#A9BCFF">dados</div>
<div id="c9-g" class="abs disp">Google</div>
''', '''
abrir(tl, "#c9-palco", "0px 0px 1080px 0px", 0.5);
tl.fromTo("#c9-c1", { y: -1000, rotation: -14 }, { y: 0, rotation: -3, duration: 0.6, ease: "back.out(1.2)" }, T(1, 3) - 0.2);
tl.fromTo("#c9-c2", { y: -1000, rotation: 14 }, { y: 0, rotation: 3, duration: 0.6, ease: "back.out(1.2)" }, T(1, 7) - 0.2);
tl.fromTo("#c9-ex", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: 0.18, ease: "power4.in" }, T(2, 0) - 0.12);
tl.to("#c9-c1", { x: -900, duration: 0.45, ease: "power3.in" }, T(3, 0) - 0.1);
tl.to("#c9-c2", { x: 900, duration: 0.45, ease: "power3.in" }, T(3, 0) - 0.1);
tl.to("#c9-ex", { opacity: 0, duration: 0.2 }, T(3, 0));
tl.fromTo("#c9-n", { opacity: 0, filter: "blur(8px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.2 }, T(3, 4));
tl.fromTo("#c9-r", { scaleX: 0 }, { scaleX: 1, duration: 0.35, ease: "power3.out" }, T(3, 8));
tl.to("#c9-n", { opacity: 0, duration: 0.2 }, T(4, 0));
tl.fromTo("#c9-t", { opacity: 0 }, { opacity: 1, duration: 0.2 }, T(4, 1));
[["#c9-b1", 6], ["#c9-b2", 8], ["#c9-b3", 10]].forEach(([s, w]) => tl.fromTo(s, { y: -950 }, { y: 0, duration: 0.4, ease: "power3.in" }, T(4, w) - 0.35));
tl.fromTo("#c9-g", { opacity: 0, y: -150 }, { opacity: 1, y: 0, duration: 0.35, ease: "back.out(1.4)" }, T(5, 1));
tl.to("#c9-t", { opacity: 0, duration: 0.2 }, T(5, 0) - 0.1);
''')

cena(10, "wht", '''
#c10-q{left:0;top:330px;width:1920px;text-align:center;font-size:124px;line-height:1.12}
#c10-s{left:0;top:390px;width:1920px;text-align:center;font-size:210px}
#c10-pcs{left:210px;top:130px;width:1500px;height:800px}
.c10-pc{position:absolute;width:220px;height:200px}
.c10-pc i{position:absolute;left:0;top:0;width:220px;height:150px;border:12px solid var(--ink);border-radius:14px;background:var(--b)}
.c10-pc u{position:absolute;left:65px;top:150px;width:90px;height:34px;background:var(--ink)}
#c10-voce{left:810px;top:447px;width:300px;text-align:center;font-size:54px}
''', '''
<div id="c10-q" class="abs disp">Então não vale<br>aprender IA?</div>
<div id="c10-s" class="abs disp">Claro que vale.</div>
<div id="c10-pcs" class="abs"></div>
<div id="c10-voce" class="abs disp">você</div>
''', '''
const g = document.querySelector("#c10-pcs");
g.innerHTML = Array.from({ length: 15 }, (_, i) => `<div class="c10-pc" id="c10-pc${i}" style="left:${(i % 5) * 320}px;top:${Math.floor(i / 5) * 280}px"><i></i><u></u></div>`).join("");
const outros = [...g.children].filter((_, i) => i !== 7);
abrir(tl, "#c10-palco", "290px 810px 690px 810px");
tl.fromTo("#c10-q", { opacity: 0, filter: "blur(8px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.2 }, T(1, 1));
tl.to("#c10-q", { opacity: 0, duration: 0.1 }, T(2, 0) - 0.12);
tl.fromTo("#c10-s", { opacity: 0, scale: 1.3 }, { opacity: 1, scale: 1, duration: 0.2, ease: "power4.in" }, T(2, 0) - 0.1);
tl.fromTo("#c10-palco", { backgroundColor: "#F5F6F8" }, { backgroundColor: "#FFD21F", duration: 0.3 }, T(2, 0));
tl.to("#c10-s", { opacity: 0, filter: "blur(8px)", duration: 0.2 }, T(3, 0) - 0.05);
tl.to("#c10-palco", { backgroundColor: "#F5F6F8", duration: 0.4 }, T(3, 0) - 0.05);
tl.fromTo("#c10-pc7", { opacity: 0, scale: 3 }, { opacity: 1, scale: 3, duration: 0.25 }, T(3, 7));
tl.fromTo("#c10-pc7 i", { backgroundColor: "#C9CCD3" }, { backgroundColor: "#FFD21F", duration: 0.2 }, T(4, 5));
tl.to("#c10-pc7", { scale: 1, duration: 0.7, ease: "power3.inOut" }, T(3, 10) - 0.1);
tl.fromTo(outros, { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.3, stagger: { each: 0.05, from: "center" }, ease: "back.out(1.4)" }, T(3, 12));
tl.fromTo("#c10-voce", { opacity: 0 }, { opacity: 1, duration: 0.12 }, T(4, 5) + 0.1);
''')

cena(11, "drk", '''
#c11-g{left:192px;top:110px;width:1536px;height:560px}
.c11-p{position:absolute;width:64px;height:100px;color:#4A493F}
.c11-p:before{content:"";position:absolute;left:16px;top:0;width:32px;height:36px;border-radius:50%;background:currentColor}
.c11-p:after{content:"";position:absolute;left:0;top:44px;width:64px;height:52px;border-radius:32px 32px 0 0;background:currentColor}
.c11-w{left:0;top:740px;width:1920px;text-align:center;font-size:190px}
''', '''
<div id="c11-g" class="abs"></div>
<div id="c11-v" class="abs disp c11-w" style="color:var(--y)">valioso</div>
<div id="c11-o" class="abs disp c11-w">obrigatório</div>
''', '''
const g = document.querySelector("#c11-g"), poucos = [19, 27, 38, 58];
g.innerHTML = Array.from({ length: 64 }, (_, i) => `<div class="c11-p" style="left:${(i % 16) * 98}px;top:${Math.floor(i / 16) * 145}px"></div>`).join("");
const ps = [...g.children];
abrir(tl, "#c11-palco", "447px 850px 480px 850px round 14px");
tl.fromTo(poucos.map(i => ps[i]), { color: "#4A493F" }, { color: "#FFD21F", duration: 0.2, stagger: 0.12 }, T(1, 1));
tl.fromTo("#c11-v", { opacity: 0, filter: "blur(8px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.2 }, T(1, 9));
tl.to(ps, { color: "#F5F6F8", duration: 0.15, stagger: { each: 0.012, from: "random" } , overwrite: false }, T(2, 1));
tl.to("#c11-v", { opacity: 0, duration: 0.15 }, T(2, 1));
tl.fromTo("#c11-o", { opacity: 0, scale: 1.5 }, { opacity: 1, scale: 1, duration: 0.2, ease: "power4.in" }, T(2, 6) - 0.15);
'''.replace('from: "random"', 'from: "center"'))

cena(12, "yel", '''
#c12-muro{left:0;top:0;width:1920px;height:1080px;transform-origin:960px 540px}
#c12-muro .cracha{position:absolute;font-size:6.4px;box-shadow:none}
#c12-muro .cargo b{font-size:5.4em}
#c12-faixa{left:0;top:330px;width:1920px;height:420px;background:var(--ink);color:var(--w);text-align:center}
#c12-faixa p{margin-top:70px;font-size:92px;line-height:1.15}
#c12-faixa small{display:block;margin-top:34px;font:400 34px "Space Mono",monospace;color:#D8D6C8}
''', '''
<div id="c12-muro" class="abs" data-layout-ignore></div>
<div id="c12-faixa" class="abs" data-layout-allow-occlusion><p class="disp"><span id="c12-q1">“Quando todo mundo é super,</span><br><span id="c12-q2" style="color:var(--y)">ninguém mais é.”</span></p><small id="c12-cr">Síndrome, Os Incríveis (2004)</small></div>
''', '''
const m = document.querySelector("#c12-muro");
// 11 x 5, com o crachá 27 exatamente no centro do quadro
m.innerHTML = Array.from({ length: 55 }, (_, i) => `<div class="cracha" style="left:${960 - 83 + ((i % 11) - 5) * 184}px;top:${540 - 115 + (Math.floor(i / 11) - 2) * 248}px"><div class="furo"></div><div class="foto"></div><div class="cargo"><b>SUPER</b></div><div class="barras"></div></div>`).join("");
const cs = [...m.children], outros = cs.filter((_, i) => i !== 27);
abrir(tl, "#c12-palco", "540px 960px 540px 960px", 0.5);
tl.fromTo(m, { scale: 3.7 }, { scale: 1, duration: 1.5, ease: "power3.inOut" }, T(2, 0));
tl.fromTo(outros, { opacity: 0 }, { opacity: 1, duration: 0.15, stagger: { each: 0.014, from: "center" } }, T(2, 1));
tl.fromTo("#c12-muro .cargo b", { opacity: 1 }, { opacity: 0, duration: 0.3 }, T(2, 5) + 0.1);
tl.fromTo("#c12-faixa", { clipPath: "inset(50% 0% 50% 0%)" }, { clipPath: "inset(0% 0% 0% 0%)", duration: 0.4, ease: "power3.inOut" }, T(2, 7) + 0.25);
tl.fromTo("#c12-cr", { opacity: 0 }, { opacity: 1, duration: 0.3 }, T(2, 7) + 0.8);
''')

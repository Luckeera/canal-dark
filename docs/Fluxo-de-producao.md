---
tipo: fluxo
criado: 2026-12-18
status: desenho (nada construído ainda)
tags: [dark, pipeline, fluxo]
---
# Fluxo de produção (Shorts reflexivos a partir de livros)

Conceito do canal: [[Conceito-reflexivo]]. Primeiros autores: Dostoiévski; depois trechos bíblicos.
Princípio: **cada etapa lê e escreve só arquivos com formato fixo**, assim dá para trocar uma etapa sem quebrar as outras.

## Etapas

| # | Etapa | Entra | Sai | Quem faz |
|---|---|---|---|---|
| 1a | Descoberta | Livro/autor | Lista de candidatos (temas, passagens muito citadas, o que circula em vídeo curto) | Claude (pesquisa web) |
| 1b | Verificação | Candidatos + texto do livro | `01-analise.md`: cada momento com ID, trecho curto, localização (capítulo/versículo), tradução, direitos, tema, potencial visual 1–5 | Claude |
| — | **Portão 1** | | Você escolhe quais momentos viram vídeo | Você |
| 2 | Roteiro + plano de animação | Momentos aprovados | `02-roteiro/<id>.md`: narração, metáfora visual, estilo, cenas com duração estimada e técnica | Claude |
| — | **Portão 2** | | Quadro-chave aprovado | Você |
| 3 | Áudio | Texto da narração | `03-audio/<id>.mp3` | Você no CapCut (ou voz sintética local) |
| 4 | Vídeo | Roteiro + áudio | `04-video/<id>.mp4` com legenda | Claude |
| — | **Portão 3** | | Vídeo final aprovado | Você |

## Estrutura de pastas
```
Dark/Pipeline/<livro>/
  00-livro/   (arquivo do livro; só para você)
  01-analise.md
  02-roteiro/<id>.md
  03-audio/<id>.mp3
  04-video/<id>.mp4
```
Cada nota de roteiro tem `status` no frontmatter (`candidato → aprovado → roteirizado → audio → renderizado → publicado`). O plugin **Bases** (já ativo) pode listar tudo numa tabela.

## Regras
- **Web só acha candidatos; a fonte é o texto.** Trecho que não aparece no livro é descartado (Dostoiévski tem muitas citações falsas online).
- **Direitos:** texto original antigo costuma ser de domínio público, mas a **tradução** pode ter dono. Usar tradução livre, ou **paráfrase sua** com crédito. Conferir cada tradução (não verificado).
- **Etapa 3 é manual:** não consigo operar o CapCut. A etapa 2 entrega o texto pronto para colar; você devolve o áudio com o ID certo.
- **Etapa 4 segue o áudio real** (primeiro o áudio, depois a animação; não confiar na duração estimada). Ver [[#Sincronia com o áudio]].
- Legenda por último; quadro-chave antes do vídeo inteiro (regras do [[Edit-Labs-AI]]).
- Marcar conteúdo de IA realista na publicação.

## Sincronia com o áudio
Decidido em 18/12/2026. **Ainda não testado com áudio do CapCut.**

1. No CapCut, deixar uma pausa clara entre as frases (cerca de 0,5 s ou mais) e exportar o `.mp3`.
2. Medir as pausas com `ffmpeg`, sem baixar nada:
   ```bash
   ffmpeg -hide_banner -i narracao.mp3 -af silencedetect=noise=-40dB:d=0.3 -f null - 2>&1 | grep silence_
   ```
3. Cenas e legendas entram nos inícios de frase medidos; o vídeo fica com a duração do áudio.
4. Legenda em blocos de 3–5 palavras; o tempo dentro da frase é **estimado** por sílabas.

**Whisper `small`** (testado na narração Kokoro de Eclesiastes 3): acertou as 34 palavras, mas errou os tempos, marcando inícios de frase dentro do silêncio (até 1,6 s antes). Não usar como referência de tempo. As pausas do `ffmpeg` bateram com o `tempos.json`.
**Alinhamento forçado (MMS):** só se a estimativa dentro da frase incomodar (baixa ~1,2 GB + PyTorch).

## Fontes de texto (a conferir)
Projeto Gutenberg, Wikisource, portal Domínio Público (BR). Bíblia: versões antigas/originais tendem a ser livres; versões modernas costumam ser protegidas.

## Decisões em aberto
- [ ] Primeiro livro e **língua da narração** (PT ou EN). Se PT: paráfrase própria.
- [ ] Animação da etapa 4: HTML/CSS animado ou imagens geradas? (não testado em 9:16)
- [ ] Como exportar HTML → MP4 (ver [[Skills-do-amigo]]). Candidato: **HyperFrames** (ver [[Repositorios-GitHub]]); a `animador-9x16` já resolve o básico.
- [ ] Testar a [[#Sincronia com o áudio]] com uma narração do CapCut; conferir se a licença das vozes permite uso comercial.
- [ ] Pesquisa de concorrência: o que já existe de Dostoiévski/filosofia em Shorts.

## Skills planejadas (uma por etapa)
`descobrir-trechos` (1a/1b) · `roteiro-e-animacao` (2) · `texto-para-voz` (3, prepara o texto) · `animador-9x16` (4). Aproveitar: [[_Analise]] (Higgsfield), [[Skills-do-amigo]], [[Repositorios-GitHub]].

## Construído
- [x] `animador-9x16` (etapa 4): `Pipeline/skills/animador-9x16/` — renderiza cena HTML Canvas em MP4 1080×1920 (+áudio opcional). Teste: `Pipeline/teste/eclesiastes-3.mp4`. Ver [[Skills-do-amigo]].

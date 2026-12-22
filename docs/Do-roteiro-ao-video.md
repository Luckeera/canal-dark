# Do roteiro ao vídeo: como a estrutura funciona

Este guia mostra como um texto cru no Obsidian vira um vídeo animado e narrado, com o Claude Code no meio do caminho. O exemplo é "Especialista em IA é uma profissão temporária" (2min25, horizontal), feito em 21/12/2026.

```
Obsidian (texto cru) ─▶ skills de roteiro (revisão, em ciclo) ─▶ roteiro final
   ─▶ voz local, com o tempo de cada palavra ─▶ cenas em HTML ─▶ MP4
```

**A divisão de trabalho:** o autor escreve, opina e decide. A IA checa fatos, melhora o ritmo da fala, aponta lacunas e programa a animação.

## 1. O Obsidian
O cofre é uma pasta de arquivos Markdown. O Claude Code lê e escreve nela direto, sem plugin nem integração.

```
Cofre/
├── 00-Inbox/        notas novas caem aqui
├── Projetos/        uma nota por projeto (objetivo, tarefas, decisões, log)
├── Roteiros/
│   ├── Index.md     lista de roteiros, separando os que só têm título
│   ├── Voz.md       como o autor fala
│   └── <Nome do vídeo>/
│       ├── Roteiro.md    o texto, que é do autor
│       ├── diffs.md      memória da revisão
│       └── Pesquisa.md   fontes, quando há pesquisa
├── skills/          cópia das skills de roteiro
├── Estudos/ · Notas/ · Diario/ · Anexos/
└── Templates/       modelos de projeto, nota, diário e experimento
```

Três decisões fazem diferença:

- **Uma pasta por vídeo.** Texto, memória e pesquisa ficam juntos, e a IA sabe onde procurar.
- **O cofre é um repositório git privado.** Com `git diff`, a IA vê o que o autor mudou desde o último commit e revisa só isso.
- **Tags por tipo de roteiro:** `pop` (cita jogo, anime ou filme), `code` (programação) e `pessoal` (relato ou reflexão).

### `Voz.md`
É o arquivo que evita que todo texto saia com cara de IA. As skills leem essa nota antes de revisar ou continuar um roteiro. O original é pessoal, mas o formato é este:

```markdown
# Voz do autor
## Estrutura recorrente
Analogia → "Ok, mas por que eu tô contando isso?" → definição → aplicação
## Marcas (copiar o movimento, não a frase)
- Abre com "Bem,". Usa "pensa comigo", "ou seja", "querendo ou não".
## Nunca
- "Fala galera...", listas de três adjetivos, "divisor de águas".
## Variar
No máximo 1 ou 2 marcas por parágrafo.
## Exemplos reais
- até 8 trechos literais, só do que o autor escreveu
## Correções do autor nas sugestões
- o que ele mudou no que a IA propôs
```

### `diffs.md`
Guarda o estado da revisão: fatos já verificados (com fonte), decisões do autor, pendências e uma linha por rodada. Assim a IA não checa duas vezes o mesmo fato nem insiste em algo que o autor já recusou.

> A skill publicada chama esse arquivo de `Revisao.md`. As pastas mais antigas usam `diffs.md`, e o nome ainda não foi unificado. O conteúdo é o mesmo.

## 2. As skills de roteiro
Uma skill é uma pasta com um `SKILL.md`: um arquivo de texto com instruções que o Claude carrega quando o assunto aparece. São quatro, e o autor só precisa falar com a primeira.

| Skill | O que faz |
|---|---|
| [`roteiro-copiloto`](../skills/roteiro-copiloto/SKILL.md) | Entende o pedido e chama as outras. Também cuida de gancho, ritmo, retenção e continuação do texto. |
| [`pesquisa-obsidian`](../skills/pesquisa-obsidian/SKILL.md) | Pesquisa o tema, cria o `Pesquisa.md` e sugere analogias, dizendo onde cada uma deixa de funcionar. |
| [`fact-check`](../skills/fact-check/SKILL.md) | Marca cada afirmação como confirmada, parcial ou a verificar, com a fonte. |
| [`humanizer`](../skills/humanizer/SKILL.md) | Tira vícios de texto de IA e deixa a leitura em voz alta natural. |

### O ciclo `revisar`
É o modo padrão. O autor escreve cru, com parágrafos enormes e sem acento, e pede "revisa". Numa ação só, a skill:

1. lê o roteiro, a memória da revisão e o `git diff`;
2. checa apenas os fatos novos ou alterados;
3. quebra o texto em frases fáceis de falar e corrige a acentuação;
4. remove vícios de IA, sem tocar nas marcas de voz do autor;
5. devolve a versão revisada, as pendências e um resumo do que mudou.

O autor aproveita o que quiser, mexe de novo e repete.

**As regras que sustentam o ciclo:**
- `revisar` não grava por cima do `Roteiro.md`. A sugestão vem na resposta.
- Opinião e conclusão são do autor. Se um fato derruba a tese, a IA avisa e espera.
- Nada é inventado. Fato sem fonte vira `[VERIFICAR: ...]` e trecho que falta vira `[COMPLETAR: ...]`.
- Decisão do autor vence e fica registrada.

O modo `continuar` serve para quando o texto trava: a skill oferece três continuações curtas (analogia, exemplo e transição) para o autor escolher.

### Instalar
```bash
git clone https://github.com/Luckeera/canal-dark && cd canal-dark
mkdir -p ~/.claude/skills
cp -r skills/{roteiro-copiloto,pesquisa-obsidian,fact-check,humanizer} ~/.claude/skills/
```
Isso substitui skills de mesmo nome, se você já tiver alguma. Depois, abra o Claude Code na pasta do cofre e crie o seu próprio `Roteiros/Voz.md`. As skills citam exemplos do autor original (animes, jogos, "Bem,"), então troque pelos seus.

## 3. A animação
Não há editor de vídeo nem gerador de imagem. Cada cena é uma página HTML animada com [GSAP](https://gsap.com), e o [HyperFrames](https://github.com/heygen-com/hyperframes) transforma isso em MP4. O código está em [`experimentos/03-especialista-ia-hyperframes/`](../experimentos/03-especialista-ia-hyperframes/LEIAME.md).

1. **Voz.** `narrar.py` lê o `Roteiro.md` e gera a narração com o Kokoro, que roda no próprio computador (voz `pm_alex`). Uma tabela de pronúncia corrige termos em inglês, como "GitHub" → "guít râb".
2. **Tempos.** Cada frase é gerada separadamente, então seu início e fim são exatos. O tempo de cada palavra é estimado pelas sílabas.
3. **Cenas.** `cenas.py` tem 12 cenas, uma por parágrafo. A animação é presa à palavra, não ao segundo: `T(1, 9)` significa "quando a palavra de índice 9 da frase 1 for dita" (a contagem de palavras começa em 0). Se a voz for refeita, as animações acompanham.
4. **Montagem.** `montar.py` junta cenas, narração e efeitos sonoros.
5. **Conferência.** Primeiro, quadros parados dos momentos importantes. Depois, `hyperframes check`, que procura erros de layout e contraste. No MP4, o ffmpeg procura tela preta, imagem congelada e volume errado.

**A ideia visual** é um objeto que se repete: um crachá de "engenheiro de prompt" com o carimbo "VAL.: EM BREVE". No final, o crachá "SUPER" se multiplica até perder o sentido, junto com a frase do Síndrome. As cores são poucas: amarelo, preto, branco, vermelho e azul.

### Skills de animação
- **HyperFrames:** o pacote npm já traz as próprias skills, em `node_modules/hyperframes/dist/skills/`. O Claude leu as referências de filme, som, movimento e vídeo explicativo antes de criar as cenas.
- [`animador-9x16`](../skills/animador-9x16/SKILL.md): skill própria, mais simples, para vídeos verticais em Canvas. Foi feita antes e não foi usada neste vídeo.

## 4. Os prompts
Os pedidos são curtos porque as regras já estão nas skills e nos arquivos. Estes são pedidos reais, só com a acentuação corrigida.

**O vídeo inteiro saiu deste:**
> Pode ler o último roteiro que eu fiz no Obsidian e gerar um vídeo horizontal com HyperFrames

**Durante a escrita dos roteiros:**
> Pode criar uma nota nos roteiros relacionada a "A IA desnichou o Linux"

> Revisa e organize o roteiro do Linux agora

> Fiz mais algumas mudanças

**O que deu origem ao ciclo `revisar`:**
> Eu queria que isso se concentrasse tudo em uma ação só, talvez chamando uma skill orquestradora. Quero ter um ciclo de iteração: escrevo o roteiro cru e peço pra você corrigir, pego o corrigido e, se quiser, faço mais alterações e envio de novo.

## 5. O que deu errado e o que falta
- **Pronúncia:** "SEO" e "IA" saíram erradas na primeira narração. A solução foi escrever como se fala. Só ouvir confirma se ficou bom.
- **Sincronia:** algumas palavras foram contadas errado e as animações entravam fora da hora. Foi preciso conferir frase por frase.
- **Citação:** a frase do Síndrome ainda não foi conferida com a dublagem.
- **Trilha:** o vídeo não tem música de fundo.
- **`continuar`:** o modo foi escrito, mas não foi testado quando foi criado.

## Créditos
- `humanizer`: usa como base o guia [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), da Wikipédia, e tem ideias em comum com o [blader/humanizer](https://github.com/blader/humanizer) (MIT).
- As skills [`fact-check` e `humanizer` do akitaonrails](https://github.com/akitaonrails/my-skills) serviram de comparação durante a construção do ciclo. Nenhum texto delas foi copiado.
- HyperFrames (Apache 2.0), GSAP e Kokoro-82M (Apache 2.0). Os efeitos sonoros vêm do pacote do HyperFrames e são do Pixabay.

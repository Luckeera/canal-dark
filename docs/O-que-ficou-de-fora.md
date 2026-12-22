# O que ficou de fora deste repositório

Este repositório é a versão pública das notas do Obsidian. Algumas coisas usadas no trabalho não estão aqui. Elas ficaram de fora por causa de direitos ou por serem de outra pessoa, não por serem secretas.

| O que | Por que ficou de fora | Onde encontrar / o que tem aqui no lugar |
|---|---|---|
| **Cópias das 4 skills da Higgsfield** (`faceless-script.md`, `seedance-prompts.md`, `faceless-production.md`, `youtube-packaging.md`) | São textos da Higgsfield, publicados num post promocional, sem licença que permita redistribuir. | Baixar no próprio post: [How to create a faceless YouTube channel with AI](https://higgsfield.ai/@adilinthewildtempo/blogs/how-to-create-a-faceless-youtube-channel-with-ai). Aqui ficou só a nossa análise: [`pesquisa/_Analise.md`](pesquisa/_Analise.md) e o resumo do post em [`pesquisa/Higgsfield-workflow.md`](pesquisa/Higgsfield-workflow.md). |
| **Nota "Skills do amigo"** | Analisa duas skills pessoais de um amigo, vistas num print. O material é dele e não foi publicado por ele. | Nada. A ideia que aproveitamos (separar a skill de roteiro da skill de animação, "estrutura sim, cópia não") está no [`Fluxo-de-producao.md`](Fluxo-de-producao.md). |
| **GSAP** (`gsap.min.js`) | É uma biblioteca de terceiros, com licença própria. Melhor instalar do que copiar. | `npm install` dentro de `experimentos/02-eclesiastes-hyperframes/` baixa e copia para `lib/` (script `postinstall`). |
| **Código do plugin Edit Labs AI** | O repositório [paullabs/edit-labs-ai](https://github.com/paullabs/edit-labs-ai) não declara licença, então os direitos são todos reservados. Foi lido, nunca copiado nem instalado. | O resumo das ideias está em [`pesquisa/Edit-Labs-AI.md`](pesquisa/Edit-Labs-AI.md). |
| **Modelos de voz e de fala** (Kokoro, Whisper) | São arquivos grandes (centenas de MB) e baixados na primeira execução. | O `npx hyperframes tts` baixa o Kokoro. O `npx hyperframes transcribe` baixa o Whisper. |
| **Áudio gravado no CapCut** | Ainda não existe. O teste com voz real está pendente. | Quando existir, vai entrar como um novo experimento, sincronizado com `skills/animador-9x16/sincronizar.py`. |
| **MP4, narração e efeitos sonoros do experimento 03** | O vídeo ainda não foi publicado. Os efeitos são do Pixabay, cuja licença não permite redistribuir os arquivos avulsos. | Dá para gerar com os comandos do [`LEIAME`](../experimentos/03-especialista-ia-hyperframes/LEIAME.md). |
| **`Voz.md` original e os outros roteiros** | São textos pessoais ou ainda não gravados. | O formato do `Voz.md` está em [`Do-roteiro-ao-video.md`](Do-roteiro-ao-video.md). |
| **Notas pessoais do vault** (Inbox, Projetos, Notas, modelos do Obsidian) | Não fazem parte do projeto do canal. | Nada. |

## Avisos que valem para o que está aqui
- Os textos bíblicos dos experimentos **não foram verificados** contra uma edição de referência, e a tradução pode ter direitos. Não publique os vídeos como estão.
- As vozes são sintéticas (Kokoro). Marque como conteúdo de IA o que publicar com elas.

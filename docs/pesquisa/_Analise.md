---
tipo: pesquisa
criado: 2026-12-18
tags: [dark, pesquisa, skills, analise]
---
# Análise das 4 skills da Higgsfield

Cópias baixadas do post ([[Higgsfield-workflow]]). Arquivos de texto, **não instalados nem executados**. Li o conteúdo inteiro: sem comandos, scripts ou links suspeitos. Skills = instruções em markdown para o Claude seguir.

| Arquivo | Tamanho | Para quê |
|---|---|---|
| `faceless-script.md` | 1098 linhas | Pesquisa tema, escreve roteiro "What if", plano de cenas, biblioteca de 50 receitas |
| `seedance-prompts.md` | 502 linhas | Escreve prompts para o modelo de vídeo Seedance 2.5 |
| `faceless-production.md` | 178 linhas | Narração, música, SFX, edição, Shorts |
| `youtube-packaging.md` | 197 linhas | 3 pares thumbnail+título, descrição, tags |

## O que vale aprender (independe da Higgsfield)

**Roteiro**
- "Contrato da premissa" em 1 linha: *mudamos [condição], mantemos [premissas], seguimos [sistema] por [sequência causal], respondemos [pergunta]*.
- Cada bloco do corpo: estado atual → mudança/pergunta → mecanismo+evidência → consequência visível. Transição precisa caber em "porque / portanto / a menos que".
- 1 curiosidade principal por vídeo. Resposta pode vir cedo; o "como" sustenta o interesse.
- Recap responde, não repete tudo. Outro payoff obrigatório: tudo que o gancho promete tem que ser entregue.
- 5 min ≈ 650–750 palavras (estimativa). Short = 1 setup, 1 causa, 1 payoff.
- Tabela de cena: `id | tempo | narração | ação visual | gráfico/legenda | função do áudio | fonte ou suposição`.
- Biblioteca: 50 receitas (gancho, intro, corpo, recap, outro) com variáveis `{change}`, `{first_sign}`. Escolher por "use_when", não pelo gancho mais forte.
- Pesquisa: 4–6 referências de ≥3 criadores; comparar vídeo com o próprio canal; **não inferir receita/retenção de views**. Separar metadado / transcrição / inspeção direta / fonte científica.

**Prompt de vídeo (Seedance)**
- "Escreva o visível": trocar adjetivo por algo observável (ex.: "tenso" → "punho fecha devagar, luz só de lado").
- Estrutura de blocos: cena → referências → mapa do local → primeiro quadro → formato (plano único / cortes / multishot cronometrado) → óptica → câmera → ação → física → luz → áudio → estilo → *locks* positivos.
- Cada geração não tem memória: prompt isolado; continuidade via imagens de referência (@tag) e locks.
- Até 30 s por geração; 2 min = ~4 gerações. Cortes com tempo: `0.0s to 1.0s — … / 1.0s HARD CUT`.
- Estilo distribuído em cada bloco, não um prefixo no topo.

**Produção**
- Plano cena+som com IDs editáveis (para refazer 1 tiro sem refazer tudo).
- Direção da narração por significado (hipótese inicial, número, incerteza, revelação); não acelerar para bater WPM.
- SFX só se responder "o que aconteceu / o que o espectador deve notar / por que o som ajuda". Música com arco (pergunta→descoberta etc.).
- Tempos *planejados* vs *medidos*; mixagem para inteligibilidade; checar em fone e celular; legendas sincronizadas com a voz final.
- Não copiar trilha, personagem, narração ou sequência de plano de outro criador.

**Embalagem**
- 3 promessas diferentes (consequência / escala-contraste / pergunta), não 3 variações da mesma ideia.
- Thumbnail: momento congelado, 1 foco, 0–5 palavras, longe do canto inferior direito (duração), testar em tamanho de celular. Título complementa a imagem.
- Sem promessas de ganho, números inventados ou urgência falsa; marcar premissa hipotética; descrição com fontes; capítulos só com tempos reais; disclosure de IA realista.
- Teste A/B do YouTube mede **watch time**, não só clique; Shorts têm teste separado.

## O que é específico da Higgsfield (não portável)
- Chamadas a ferramentas MCP (`generate_video`, `generate_audio`, `list_voices`, `get_preset_instructions`, Content Factory), modelos pagos (Seedance 2.5, ElevenLabs, `seed_audio`) e créditos.
- Para usar sem eles: roteiro + packaging funcionam só com o Claude; vídeo precisaria de outro caminho (HTML→vídeo, TTS, stock).

## Pontos de atenção
- Dependência de plataforma paga; custo por geração não informado (ver conta deles).
- As próprias skills admitem: modelos de padrão "não são fórmula de viralidade"; views públicas não explicam retenção.
- Termos "Fable 5.2 / Seedance 2.5" são do post; não verifiquei existência/preço.

## Próximo passo sugerido
Adaptar `faceless-script` + `youtube-packaging` como skills **suas** (sem Higgsfield), em português, e usar a parte de produção em HTML/TTS.

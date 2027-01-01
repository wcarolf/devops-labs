# Estudo complementar: observando um agente de IA

Uso IA desde 2024. Dessa vez, era uma coisa pessoal: pedi para um agente organizar minhas 2.825 músicas curtidas no Spotify.

Comecei pedindo ao Muse e, conforme fui executando, validei e refinei o prompt com o Gemini e depois com o ChatGPT, comparando as sugestões e definindo os critérios. A execução foi com o Muse, sob minha supervisão. Fui conferindo a tela, percebendo os erros e corrigindo.

Acompanhando a execução ao vivo, vi falhas que o log não mostrava:

- a playlist Rap BR vazia;
- músicas brasileiras misturadas na playlist Trap/Rap gringa;
- playlists duplicadas;
- “Jealou$y”, do The Neighbourhood (que tem batida R&B/hip-hop), dentro da playlist Indie, porque o agente classificou pelo artista e não pela faixa.

Foi uma automação pessoal, não um laboratório de cloud ou DevOps.

Mas o processo me ensinou uma mentalidade que quero levar para os meus estudos:

- definir critérios antes de executar;
- testar em lote pequeno;
- não confiar só no log;
- conferir o estado real na tela;
- perceber duplicação e inconsistência;
- corrigir, apagar e refazer quando necessário;
- auditar antes de considerar pronto.

Isso conversa com automação, qualidade e com o jeito de pensar que vou usar nos meus estudos de Redes de Computadores, cloud, infraestrutura em nuvem e DevOps.

Ainda não está pronto. E talvez esse seja o maior aprendizado: **não é pedir e esperar. É acompanhar, questionar e conferir.**

## Erros que apareceram

As falas em “Ana:” nas imagens resumem as minhas correções, não são citações literais.

<img src="erro-1.png" alt="Playlists por clima" width="420">

<img src="erro-2.png" alt="Playlists duplicadas" width="420">

<img src="erro-3.png" alt="BR misturado na playlist gringa" width="420">

<img src="erro-4.png" alt="Log dizia 62, tela mostrava zero" width="420">

<img src="erro-5.png" alt="Faixa no gênero errado" width="420">

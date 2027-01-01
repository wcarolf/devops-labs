# Estudo complementar: organização musical com ferramentas de IA

Projeto pessoal | Spotify

## Objetivo

Organizar uma biblioteca pessoal de aproximadamente 2.825 músicas curtidas no Spotify por gêneros, subgêneros e cenas, sem repetir música.

## Ferramentas utilizadas

- **Muse:** montagem inicial do prompt e execução das tarefas no Spotify.
- **Gemini e ChatGPT:** validação e refinamento do prompt e dos critérios.
- **Scripts em Python:** classificação e preenchimento das playlists.

## Atividades realizadas

- Definição e revisão dos critérios de organização.
- Exigência de pesquisa sobre artistas e gêneros antes de classificar.
- Supervisão das operações do Muse, conferindo a tela.
- Identificação de erros e inconsistências.
- Revisão das instruções para corrigir os problemas.

## Resultado

Organização concluída, com playlists criadas e preenchidas, revisão da playlist de Pop, remoção de repetidas entre playlists e auditoria final, com acompanhamento humano.

Foi uma automação pessoal, não um laboratório de cloud ou DevOps.

## Erros que apareceram

Acompanhando a execução ao vivo, vi falhas que o log não mostrava:

- a playlist Rap BR vazia;
- músicas brasileiras misturadas na playlist Trap/Rap gringa;
- playlists duplicadas;
- “Jealou$y”, do The Neighbourhood (que tem batida R&B/hip-hop), dentro da playlist Indie, porque o agente classificou pelo artista e não pela faixa.

As falas em “Ana:” nas imagens resumem as minhas correções, não são citações literais.

<img src="erro-1.png" alt="Playlists por clima" width="420">

<img src="erro-2.png" alt="Playlists duplicadas" width="420">

<img src="erro-3.png" alt="BR misturado na playlist gringa" width="420">

<img src="erro-4.png" alt="Log dizia 62, tela mostrava zero" width="420">

<img src="erro-5.png" alt="Faixa no gênero errado" width="420">

## O que levo para os estudos

- definir critérios antes de executar;
- testar em lote pequeno;
- não confiar só no log;
- conferir o estado real na tela;
- perceber duplicação e inconsistência;
- corrigir, apagar e refazer quando necessário;
- auditar antes de considerar pronto.

Isso conversa com automação, qualidade e com o jeito de pensar que vou usar nos meus estudos de Redes de Computadores, cloud, infraestrutura em nuvem e DevOps.

**Não é pedir e esperar. É acompanhar, questionar e conferir.**

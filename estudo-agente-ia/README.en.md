**Escolha o idioma / Choose your language:** 🇧🇷 [Leia em português](README.md) · 🇺🇸 **Read in English** (below)

# Side study: supervising an AI agent

Personal project | This is not a cloud or DevOps lab

## Summary

| | |
|---|---|
| **The task** | Organize about 2,825 liked songs on Spotify by genre, subgenre and scene, without repeating songs |
| **My role** | Set criteria, supervise the run by checking the screen, point out errors and ask for fixes |
| **Tools** | Muse (first prompt and execution), Gemini and ChatGPT (prompt refinement), Python scripts (classification and playlist filling) |
| **Result** | Organization completed, with playlists created and filled, under human oversight |

**The main lesson: it is not ask and wait. It is follow, question and check.**

## Errors I caught

The screenshots are in Portuguese. The “Ana:” lines summarize my corrections; they are not literal quotes.

### Empty playlist: the log said 62 songs, the screen showed none

<img src="erro-4.png" alt="Empty playlist: the log said 62 songs, the screen showed none" width="420">

### A Brazilian song mixed into the international playlist

<img src="erro-3.png" alt="A Brazilian song mixed into the international playlist" width="420">

### Duplicate playlists

<img src="erro-2.png" alt="Duplicate playlists" width="420">

### Track in the wrong genre: “Jealou$y”, by The Neighbourhood, in the Indie playlist

<img src="erro-5.png" alt="Track in the wrong genre: “Jealou$y”, by The Neighbourhood, in the Indie playlist" width="420">

### “Mood” playlists, when I wanted them by genre

<img src="erro-1.png" alt="“Mood” playlists, when I wanted them by genre" width="420">

## What I take into my studies

- define criteria before running;
- test on a small batch;
- do not trust the log alone, check the real state on screen;
- fix, delete and redo when needed;
- audit before calling it done.

I want to use this way of thinking in my studies of Computer Networks, cloud, cloud infrastructure and DevOps.

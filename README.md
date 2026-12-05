# Tiny 4K Chess Engine

A Python chess engine written for the [make.fun](https://make.fun) `tiny-chess-01` bounty: the entire engine has to fit in **4,096 bytes**.

The competition entry (`main.py`, 3,865 bytes) is this same engine compressed with LZMA to fit the limit. This repo contains the readable source (`engine7.py`), plus the MIT license.

## How it plays

- 0x88 board representation, alpha-beta search with quiescence search
- Transposition table with Zobrist hashing, killer-move and history heuristics
- Piece-square tables, king endgame tables, passed-pawn and rook-on-open-file bonuses
- Repetition detection, en passant, castling, promotion

The engine plays through the make.fun harness: it polls the game server (`MAKEFUN_ENV_URL`) for the position and posts its move back. It does nothing standalone without a harness.

## Result

- Practice Elo **1364**, qualified for the finals (cutoff 1154) out of ~12,601 entries
- Submitted 17 November 2026; finals: unranked (the official board only published the top 50)

## License

MIT

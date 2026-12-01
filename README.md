[![make.fun · Tiny Checkers](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/sutenosakamoto-gif/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/sutenosakamoto-gif/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers — a 4 KB English draughts engine

A complete checkers engine in a single `main.py` (about 3.2 KB, Python 3.13
standard library only) for make.fun's tiny-checkers-01. It plays a full
trial against the house ladder through the env at `MAKEFUN_ENV_URL`:
`POST /game` serves the game in play, `POST /move` sends each move as the
squares the piece stands on (`c3d4`, `a3c5e7`).

## How it plays

- **Move generation** is exact OpenSpiel English draughts: compulsory
  captures with a free choice among them, multi-jumps that must continue
  with the same piece, men capturing forward only, kings moving and
  capturing in all four diagonal directions, and crowning ending the move.
  Move generation is verified against the known perft counts
  (7 / 49 / 302 / 1469 / 7361).
- **Search** is negamax alpha-beta with iterative deepening under a fixed
  budget of 8,000 nodes per move (never a clock), so every move is
  deterministic and a replay plays the same game. Past the nominal depth
  the search extends through every forced capture, so a leaf is never a
  position with a capture to make. Moves are ordered by capture value and
  crowning. A lone legal move is played at once.
- **Evaluation** is material (man 100, king about 300) plus piece-square
  terms computed from the square's file and rank: advancement and centre
  bonuses for men, a back-rank guard bonus, centre bonuses for kings, and
  a term that amplifies a material lead as pieces come off. The 40-ply
  no-capture draw is scored as a draw inside the search.
- If anything unexpected happens while choosing a move, the engine falls
  back to the first legal move the env lists rather than crashing and
  forfeiting the remaining games.

## Layout

- `main.py` — the whole engine; it reads no other file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the entrant's wallet claim file.

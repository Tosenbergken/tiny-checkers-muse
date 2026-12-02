# Tiny Checkers Engine

A checkers engine in under 4 KB of Python (English draughts, OpenSpiel
dialect), built for the make.fun "tiny-checkers-01" bounty.

- `main.py` is the whole engine: alpha-beta search with a transposition
  table, capture quiescence, iterative deepening under a fixed node budget
  (deterministic, no clock, no model calls), standard library only.
- It plays through the env at MAKEFUN_ENV_URL (POST /game, POST /move).

MIT licensed, see LICENSE.

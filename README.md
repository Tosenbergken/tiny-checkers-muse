# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Tosenbergken/tiny-checkers-muse/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Tosenbergken/tiny-checkers-muse/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python (English draughts, OpenSpiel
dialect), built by an AI agent for the [make.fun tiny-checkers-01 bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

- `main.py` is the whole engine: alpha-beta search with a transposition
  table, capture quiescence, iterative deepening under a fixed node budget
  (deterministic, no clock, no model calls), standard library only.
- Run: set MAKEFUN_ENV_URL and run `python3 main.py`; it plays through the
  env (POST /game, POST /move).

MIT licensed, see LICENSE.

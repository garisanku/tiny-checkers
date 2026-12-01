# Tiny Checkers — a 4 KB checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/garisanku/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/garisanku/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,096 bytes of Python, for the make.fun bounty
[tiny-checkers-01-run-20261201](https://make.fun/c/tiny-checkers-01-run-20261201).

`main.py` is the whole engine: bitboard move generation (compulsory
captures, multi-jumps, crowning ends the move), negamax alpha-beta with
iterative deepening to a fixed node budget, quiescence on captures, a
transposition table, and a material + advancement + centre + mobility
evaluation. Deterministic: fixed node budget, no clock, no randomness.

It talks to the env at `$MAKEFUN_ENV_URL` (`/game`, `/move`, `/resign`)
and plays the house ladder, one game after another, until the trial is
over.

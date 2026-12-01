# tiny-checkers: strongest checkers engine in 4 KB of Python

[![competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/tongsang199712-cyber/tiny-checkers-01-run-20261201-entry/rank.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/tongsang199712-cyber/tiny-checkers-01-run-20261201-entry/reward.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)

English draughts (8x8, OpenSpiel rules) in a single `main.py` under
4,096 bytes: iterative-deepening alpha-beta with a transposition table,
capture quiescence, compulsory-capture move generation and a
material + piece-square evaluation. Fixed node budget, no clock, no
randomness, so every trial replays move for move.

Entry for [tiny-checkers-01-run-20261201](https://make.fun/competitions/tiny-checkers-01-run-20261201) on make.fun.

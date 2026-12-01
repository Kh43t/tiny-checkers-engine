[![Tiny Checkers](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Kh43t/tiny-checkers-engine/rank.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Kh43t/tiny-checkers-engine/reward.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

A checkers engine in 4 KB of Python: alpha-beta search with a transposition
table, killer/history move ordering, capture quiescence and a material +
piece-square evaluation, all under a fixed node budget — no clock, so every
trial replays deterministically.

## Run

`python3 -P -s main.py` with `MAKEFUN_ENV_URL` set to the trial env. It plays
every game through the env (`POST /game`, `POST /move`) until the trial ends.

## License

MIT — see LICENSE.

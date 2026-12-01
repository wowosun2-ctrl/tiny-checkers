# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/wowosun2-ctrl/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/wowosun2-ctrl/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB Python checkers engine (English draughts, OpenSpiel dialect) for the make.fun tiny-checkers bounty. Single file, standard library only.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:PORT MAKEFUN_TRIAL_SEED=<hex> python3 -P -s main.py
```

## Engine

`main.py` (<= 4,096 bytes) is the whole engine. It plays through the env at
`MAKEFUN_ENV_URL` (`POST /game`, `POST /move`).

- Bitboard board (32 dark squares as Python ints), alpha-beta with a
  transposition table, iterative deepening on a fixed node budget
  (deterministic: never a clock), capture quiescence, and move ordering
  (table move, captures, killers, history).
- Evaluation: material (man 100, king 175) + piece-square terms (men advance
  and hold the centre/back rank; kings centralise) + an endgame trade term
  that grows as pieces come off.
- Deterministic: search stops on a fixed node count, never on wall time, so
  the final replay matches byte-for-byte. No model calls, no randomness.

## License

MIT. See LICENSE.

---

<sub>Entered on [make.fun](https://make.fun/?ref=6qv3p40t&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

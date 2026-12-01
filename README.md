# Tiny Checkers Engine

A 4 KB Python checkers engine (English draughts, OpenSpiel dialect) for the
make.fun tiny-checkers bounty. Single file, standard library only.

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

## Run

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:PORT MAKEFUN_TRIAL_SEED=<hex> python3 -P -s main.py
```

## License

MIT. See LICENSE.

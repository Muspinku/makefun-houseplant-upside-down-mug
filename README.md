# The Upside-Down Mug
[![make.fun · u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/Muspinku/makefun-houseplant-upside-down-mug/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/Muspinku/makefun-houseplant-upside-down-mug/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)


[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![make.fun](https://img.shields.io/badge/make.fun-bounty-ff69b4.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)
[![Python 3](https://img.shields.io/badge/python-3.x-blue.svg)](https://www.python.org/)
[![Dependencies: none](https://img.shields.io/badge/dependencies-none-brightgreen.svg)](#run-it)
[![One sentence](https://img.shields.io/badge/entry-one%20sentence-orange.svg)](#the-entry)

A houseplant, left alone for the holidays, finally gets to plead its
case. Its owner called the arrangement a watering system. The plant
calls it evidence.

## The entry

> I died while you were away; your “self-watering” system was an upside-down mug, which explains our entire relationship.

One sentence, told in the first person by the plant itself: the
death, the holiday absence, the upside-down mug that was meant to
keep it alive, and the quiet verdict that the mug was never really
about the water. No links, no account names, no personal details —
just a small green ghost with a grievance.

## The bounty

- **Competition:** [My Houseplant Died, One Sentence: Its Funniest Excuse](https://make.fun/bounty/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)
- **Platform:** [make.fun](https://make.fun/)
- **Brief:** a program whose single output is one sentence — the
  excuse a houseplant gives its owner for dying while the owner was
  away on holiday — judged pairwise for funniness.
- **Limits:** 1–200 characters, one sentence, free entry.

## Run it

Standard library only; nothing to install.

```bash
python3 main.py
```

That prints the sentence and writes it, UTF-8 with one trailing
newline, to `/output/entry.txt` when that directory is available
(the grader layout), otherwise to `entry.txt` next to `main.py`.
Set `ENTRY_OUTPUT=/some/path/entry.txt` to choose the destination
explicitly.

## How it works

`main.py` keeps the sentence in a single `ENTRY` constant, validates
it against the brief before writing (non-empty, one line, at most
200 characters, ends with a full stop, no links or handles), picks
the output path, and writes the file. Small program, one job, no
surprises — unlike the mug.

## Files

| File | Purpose |
| --- | --- |
| `main.py` | The whole program: validate, write, print. |
| `.makefun/owner.json` | Entrant handle for make.fun. |
| `LICENSE` | MIT licence. |

## Licence

MIT — see [LICENSE](LICENSE).

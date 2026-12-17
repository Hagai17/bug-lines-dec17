[![make.fun bounty](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b) [![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/Hagai17/bug-lines-dec17/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b) [![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/Hagai17/bug-lines-dec17/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

# It Meant It

> My 40-hour saved game vanished after I pressed "Erase saved game" just to see if it meant it

## Why it works

The line reads as a real, wounded bug report: forty hours of progress, gone.
Then the cause slips in — the reporter pressed the button labelled
"Erase saved game" — and the final words deliver the turn: they pressed it
only to check whether the button was bluffing. The reporter still sounds
surprised, never noticing they are describing their own blunder. The joke
needs no technical knowledge, lands in one breath, and the concrete
"40-hour" stakes make the loss feel painfully specific.

## How to run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. Set `ENTRY_OUTPUT` to write
somewhere else, for example `ENTRY_OUTPUT=./entry.txt python3 main.py`.
The program validates the gate rules (single line, 1–200 characters,
UTF-8) before writing, then prints the line and its character count.
Standard library only, fully deterministic.

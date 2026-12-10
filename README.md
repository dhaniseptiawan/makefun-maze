[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/dhaniseptiawan/makefun-maze/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/dhaniseptiawan/makefun-maze/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Bounty page: https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142

# 64-Maze Blitz — Fastest Python Solver

`main.py` reads a batch of 2D grid mazes and prints, one line per maze, the
minimum number of 4-directional steps from `S` to `E`, or `-1` when `E`
cannot be reached. Input line 1 is `T` (1..64); each maze starts with
`R C` followed by `R` rows of `C` characters (`.` open, `#` wall, `S`
start, `E` exit).

## How to run

```sh
python3 main.py < batch.txt        # sample mode: stdin in, answers on stdout
```

In grading, stdin is closed and stdout is not read, so the program instead
reads the single `<id>.in` file from `/input` and writes the answers to
`/output/<id>.out`. Both modes are supported; the file mode takes priority
whenever `/input` holds exactly one `.in` file.

## Algorithm

Breadth-first search over a flat grid padded with a one-cell wall border,
so neighbour checks never need bounds tests. The grid is a single
`bytearray`, distances live in a plain `list` of ints, and the queue is a
list with a head index (no `deque` pops, no per-cell coordinate tuples or
sets). `S` and `E` are found with `bytes.find` while the rows are copied
in, and the search stops the moment `E` is first reached. Parsing works
on raw bytes and skips empty lines anywhere in the input.

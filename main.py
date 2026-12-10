#!/usr/bin/env python3
"""Fastest-maze solver: minimum 4-directional steps from S to E per maze.

Modes (see RULES.txt):
  * grading: /input holds exactly one <id>.in -> answers go to /output/<id>.out
  * sample check: otherwise stdin is piped -> answers go to stdout
Empty lines are skipped anywhere in the input.
"""

import os
import sys


def bfs(grid, start, target, w, size):
    """Breadth-first search over the flat padded grid.

    grid is a bytes-like object whose border cells are all walls ('#', 35),
    so neighbours never run off the grid. Returns the fewest steps from
    start to target, or -1 when target cannot be reached.
    """
    dist = [-1] * size
    dist[start] = 0
    queue = [start]
    head = 0
    while head < len(queue):
        idx = queue[head]
        head += 1
        nd = dist[idx] + 1
        nb = idx - 1
        if grid[nb] != 35 and dist[nb] < 0:
            if nb == target:
                return nd
            dist[nb] = nd
            queue.append(nb)
        nb = idx + 1
        if grid[nb] != 35 and dist[nb] < 0:
            if nb == target:
                return nd
            dist[nb] = nd
            queue.append(nb)
        nb = idx - w
        if grid[nb] != 35 and dist[nb] < 0:
            if nb == target:
                return nd
            dist[nb] = nd
            queue.append(nb)
        nb = idx + w
        if grid[nb] != 35 and dist[nb] < 0:
            if nb == target:
                return nd
            dist[nb] = nd
            queue.append(nb)
    return -1


def solve_all(data):
    """Parse the whole batch (bytes) and return the answers as one string."""
    lines = [ln.rstrip(b"\r") for ln in data.split(b"\n") if ln.strip()]
    n = len(lines)
    pos = 0
    t = int(lines[pos])
    pos += 1
    out = []
    append = out.append
    for _ in range(t):
        parts = lines[pos].split()
        pos += 1
        r = int(parts[0])
        c = int(parts[1])
        w = c + 2  # padded width: one wall column on each side
        grid = bytearray((r + 2) * w)
        # fill the padding with walls ('#') and copy the rows in
        for i in range(len(grid)):
            grid[i] = 35
        start = -1
        target = -1
        for row in range(r):
            line = lines[pos]
            pos += 1
            base = (row + 1) * w + 1
            grid[base:base + c] = line
            s = line.find(b"S")
            if s >= 0:
                start = base + s
            e = line.find(b"E")
            if e >= 0:
                target = base + e
        append(str(bfs(grid, start, target, w, (r + 2) * w)))
    return "\n".join(out) + "\n"


def main():
    in_dir = "/input"
    out_dir = "/output"
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    ins = [nm for nm in names if nm.endswith(".in")]
    if len(ins) == 1:
        name = ins[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        result = solve_all(data)
        os.makedirs(out_dir, exist_ok=True)
        out_name = name[:-3] + ".out"
        with open(os.path.join(out_dir, out_name), "wb") as fh:
            fh.write(result.encode())
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(solve_all(data))


if __name__ == "__main__":
    main()

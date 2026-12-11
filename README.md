# Minimum Spanning Tree Blitz — Fastest Solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/giber76/mst-blitz-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/giber76/mst-blitz-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Python 3.13, standard library only. Reads one case from `/input/<id>.in`,
writes the MST total weight (or `-1` when disconnected) to `/output/<id>.out`.

## Approach

- One fast parse of the whole file (`bytes.split()` + `map(int, ...)`).
- Edges built with `zip()` over strided slices, then a single C-level
  `list.sort()` on `(weight, u, v)` tuples.
- Kruskal with an iterative union-find (path halving + union by size),
  inlined in the main loop (no `find()` calls), stopping the moment
  `n - 1` tree edges are found.
- Exact Python integers throughout: weights reach `2**62 - 1` and totals
  can pass `2**63`. Loops need no special case (both ends share a root);
  a graph with fewer than `n - 1` tree edges is disconnected → `-1`.

## Files

- `main.py` — the whole solver, run by Python 3.13 with no arguments.

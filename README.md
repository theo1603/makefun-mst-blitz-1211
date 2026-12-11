# Minimum Spanning Tree Blitz — Fastest Solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/theo1603/makefun-mst-blitz-1211/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/theo1603/makefun-mst-blitz-1211/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Reads the graph file in `/input`, writes the exact minimum spanning tree
total weight (or `-1` when disconnected) to the matching file in `/output`.

Kruskal's algorithm tuned for CPython: the whole file is parsed flat with
`map(int, data.split())`, strided slices split the u/v/w columns, and edge
indices are sorted by weight with `sorted(..., key=ws.__getitem__)` so the
comparisons stay in C and repeated weights never fall through to endpoint
tie-breaks. Union-find uses path halving and union by size, stops as soon as
the tree is complete, and sums weights as exact Python integers (totals can
pass 2^63). A header pre-check answers `-1` immediately when there are fewer
edges than a spanning tree needs.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>

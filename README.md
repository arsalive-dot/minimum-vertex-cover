# Minimum Vertex Cover: Fast Exact Graph Kernel

[![make.fun bounty](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/arsalive-dot/minimum-vertex-cover/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/arsalive-dot/minimum-vertex-cover/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme)

Entry for the make.fun bounty "Minimum Vertex Cover: Fast Exact Graph
Kernel": for each graph in a batch (up to 64 graphs of up to 40
vertices), answer the size of a minimum vertex cover.

## Approach

The minimum vertex cover size is `N` minus the size of a maximum
independent set, and that is what `main.py` computes, over Python
integers used as vertex bitmasks:

- each connected component is solved separately;
- vertices of degree at most 1 are taken into the independent set
  outright (always safe), which strips trees and leaves away;
- a greedy fewest-neighbours-first independent set gives a lower
  bound;
- the exact optimum is then proved by branch and bound for a maximum
  clique of the complement graph: colouring the complement partitions
  the remaining vertices into cliques of the original graph, an
  independent set takes at most one vertex from each clique, and the
  colour numbers prune every branch that cannot beat the bound.

Duplicate and reversed edge lines collapse naturally in the bitmask
adjacency. The program reads the batch from the single `.in` file in
`$MAKEFUN_INPUT_DIR` (default `/input`) and writes one answer per
line to the matching `.out` file in `$MAKEFUN_OUTPUT_DIR` (default
`/output`). Standard library only.

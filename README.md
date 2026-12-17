# Maximum-Degree Independent-Set Branching with Cycle Cores

[![make.fun competition](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/linjiangyu52-coder/minimum-vertex-cover-p428/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/linjiangyu52-coder/minimum-vertex-cover-p428/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

An exact Python solver for the
[make.fun competition](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
"Minimum Vertex Cover: Fast Exact Graph Kernel": batches of up to 64
undirected graphs of up to 40 vertices, each answered with the size of a
minimum vertex cover.

`main.py` reads the single batch file in `/input` and writes one integer
per graph to the matching file in `/output` (the `MAKEFUN_INPUT_DIR` /
`MAKEFUN_OUTPUT_DIR` variables override those directories for local
grading).

How it works: the cover size is `N - alpha(G)`, so the solver computes
alpha, the maximum independent set size, by branch-and-reduce over
vertex bitmasks.

- each graph is split into connected components, solved apart;
- a vertex of degree at most one is always taken into the independent
  set, removing its closed neighbourhood;
- a remainder of maximum degree at most two is a disjoint union of
  paths and cycles, answered by their closed forms;
- a clique remainder contributes exactly one;
- otherwise it branches on a vertex of maximum degree: take it (its
  closed neighbourhood leaves) or drop it (only it leaves).

Repeated edge lines are harmless: adjacency is a bitmask, so listing an
edge twice sets the same bit twice.

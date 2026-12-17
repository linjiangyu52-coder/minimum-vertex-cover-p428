#!/usr/bin/env python3
"""Exact minimum vertex cover sizes for batches of graphs with N <= 40.

The cover size is N - alpha(G), so the work is finding alpha, the size of
a maximum independent set.  Alpha is computed by branch-and-reduce over
vertex bitmasks:

* the graph is first split into connected components, solved apart;
* a vertex of degree at most one is always taken into the independent
  set (with its neighbour, if any, removed);
* a remainder whose maximum degree is at most two is a disjoint union of
  paths and cycles, answered by the closed forms for those;
* a clique remainder contributes exactly one;
* otherwise the search branches on a vertex of maximum degree: take it
  (its closed neighbourhood leaves) or drop it (only it leaves).

Input is the single batch file in $MAKEFUN_INPUT_DIR (default /input);
answers go to the matching .out file in $MAKEFUN_OUTPUT_DIR (default
/output), one integer per graph.
"""
import os
import sys

sys.setrecursionlimit(10000)


def alpha(adj, n):
    """Size of a maximum independent set of the graph with adjacency masks."""
    closed = [adj[v] | (1 << v) for v in range(n)]

    def component(mask):
        """The connected component of mask containing its lowest vertex."""
        comp = 0
        frontier = mask & -mask
        while frontier:
            comp |= frontier
            nxt = 0
            f = frontier
            while f:
                lsb = f & -f
                nxt |= adj[lsb.bit_length() - 1]
                f ^= lsb
            frontier = nxt & mask & ~comp
        return comp

    def paths_and_cycles(mask):
        """Alpha of a graph of maximum degree <= 2: paths and cycles."""
        total = 0
        rest = mask
        while rest:
            comp = component(rest)
            size = comp.bit_count()
            is_cycle = True
            m = comp
            while m:
                lsb = m & -m
                if (adj[lsb.bit_length() - 1] & comp).bit_count() != 2:
                    is_cycle = False
                    break
                m ^= lsb
            total += size // 2 if is_cycle else (size + 1) // 2
            rest &= ~comp
        return total

    def solve(mask):
        if mask == 0:
            return 0
        best_v = -1
        best_d = -1
        min_d = n + 1
        m = mask
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            nb = adj[v] & mask
            d = nb.bit_count()
            if d <= 1:
                return 1 + solve(mask & ~(nb | lsb))
            if d > best_d:
                best_d = d
                best_v = v
            if d < min_d:
                min_d = d
            m ^= lsb
        if min_d == mask.bit_count() - 1:
            return 1  # a clique
        if best_d <= 2:
            return paths_and_cycles(mask)
        v = best_v
        take = 1 + solve(mask & ~closed[v])
        drop = solve(mask & ~(1 << v))
        return take if take >= drop else drop

    total = 0
    rest = (1 << n) - 1
    while rest:
        comp = component(rest)
        total += solve(comp)
        rest &= ~comp
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    pos = 1
    answers = []
    for _ in range(nums[0]):
        n, m = nums[pos], nums[pos + 1]
        pos += 2
        adj = [0] * n
        for _ in range(m):
            u, v = nums[pos], nums[pos + 1]
            pos += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        answers.append(str(n - alpha(adj, n)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name.rsplit(".", 1)[0] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()

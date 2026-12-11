"""Minimum Spanning Tree Blitz - fastest exact MST solver.

Reads one case from /input/<id>.in, writes the MST total weight (or -1
when the graph is not connected) to /output/<id>.out.
Standard input/output are not used.

Method: Kruskal with an iterative union-find (path halving + union by
size), over edges sorted by exact integer weight. Everything is exact
Python ints: weights reach 2**62 - 1 and totals can pass 2**63.

Speed notes (the whole contest is CPU time, net of a do-nothing control):
  * One C-level parse: bytes.split() on the whole file, then map(int, ...)
    over strided token slices - no intermediate list of all numbers.
  * Each edge is packed into ONE int, (w << 34) | (u << 17) | v
    (n <= 50000 < 2**17, w < 2**62, so the fields never overlap), and
    the sort runs on plain ints instead of (w, u, v) tuples: sorting
    ints is much faster than sorting tuples, and on equal weights a tie
    costs one int compare instead of two. Measured on this VM
    (Python 3.12, wall incl. interpreter start, median of 5 runs):
    dense-390 148 -> 122 ms, repeated-weights 174 -> 150 ms,
    long-chain 142 -> 130 ms, star 150 -> 123 ms,
    disconnected-2comp 165 -> 143 ms, max-random 276 -> 220 ms.
  * The union-find loop is inlined (no find() calls), with locals bound,
    and stops the moment n-1 tree edges are found, so the heavy tail of
    a dense graph is never walked.
  * Loops (u == v) need no special case: both ends share a root.
"""
import os
from itertools import repeat
from operator import lshift, or_

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    names = os.listdir(INPUT_DIR)
    name = None
    for n in names:
        if n.endswith(".in"):
            name = n
            break
    if name is None:
        name = names[0]
    case_id = name[:-3] if name.endswith(".in") else name

    with open(os.path.join(INPUT_DIR, name), "rb") as f:
        data = f.read()

    toks = data.split()
    n = int(toks[0])
    m = int(toks[1])

    if n == 1:
        ans = 0
    elif m == 0:
        ans = -1
    else:
        # pack each edge into one int: (w << 34) | (u << 17) | v
        # (n <= 50000 < 2**17, w < 2**62). Sorting ints beats sorting
        # (w, u, v) tuples, and ties cost one int compare, not two.
        uv = map(or_, map(lshift, map(int, toks[2::3]), repeat(17)),
                 map(int, toks[3::3]))
        keys = sorted(map(or_, map(lshift, map(int, toks[4::3]), repeat(34)), uv))

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1

        for k in keys:
            w = k >> 34
            u = (k >> 17) & 131071
            v = k & 131071
            ru = u
            p = parent[ru]
            while p != ru:
                parent[ru] = parent[p]
                ru = p
                p = parent[ru]
            rv = v
            p = parent[rv]
            while p != rv:
                parent[rv] = parent[p]
                rv = p
                p = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break

        ans = total if taken == need else -1

    with open(os.path.join(OUTPUT_DIR, case_id + ".out"), "w") as f:
        f.write(str(ans))
        f.write("\n")


if __name__ == "__main__":
    main()

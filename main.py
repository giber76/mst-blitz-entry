"""Minimum Spanning Tree Blitz - fastest exact MST solver.

Reads one case from /input/<id>.in, writes the MST total weight (or -1
when the graph is not connected) to /output/<id>.out.
Standard input/output are not used.

Method: Kruskal with an iterative union-find (path halving + union by
size), over edges sorted by exact integer weight. Everything is exact
Python ints: weights reach 2**62 - 1 and totals can pass 2**63.

Speed notes (the whole contest is CPU time, net of a do-nothing control):
  * One C-level parse: bytes.split() + map(int, ...) over the whole file.
  * Edges built with zip() over strided slices (C-level), then one
    list.sort() on (weight, u, v) tuples - the sort is the only O(m log m)
    step and runs in C.
  * The union-find loop is inlined (no find() calls), with locals bound,
    and stops the moment n-1 tree edges are found, so the heavy tail of
    a dense graph is never walked.
  * Loops (u == v) need no special case: both ends share a root.
"""

import os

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

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        ans = 0
    elif m == 0:
        ans = -1
    else:
        # nums layout: n m u0 v0 w0 u1 v1 w1 ...
        us = nums[2::3]
        vs = nums[3::3]
        ws = nums[4::3]
        edges = list(zip(ws, us, vs))
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1

        for w, u, v in edges:
            # find(u) with path halving, inlined
            ru = u
            p = parent[ru]
            while p != ru:
                parent[ru] = parent[p]
                ru = p
                p = parent[ru]
            # find(v) with path halving, inlined
            rv = v
            p = parent[rv]
            while p != rv:
                parent[rv] = parent[p]
                rv = p
                p = parent[rv]
            if ru != rv:
                # union by size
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

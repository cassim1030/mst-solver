"""Minimum Spanning Tree Blitz entry: exact MST total weight, or -1.

Kruskal with union-find (union by size, path halving). The input is parsed
in one C-level pass (map(int, bytes.split())), the three columns are sliced
out of the flat list, and edge indices are sorted by weight with the
built-in sort, so no per-edge tuples are built. This shape benchmarked
faster than tuple-edge Kruskal, heap Prim and Boruvka-style scans on the
practice case and on synthetic graphs matching the eight hidden-test
shapes in the rules (dense, repeated weights, chain, star, disconnected,
loops/repeats, zeros/giants). Exact integer arithmetic throughout: weights
up to 2^62 - 1 and totals past 2^63 stay precise.
"""

import os


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        nums = list(map(int, fh.read().split()))
    n, m = nums[0], nums[1]
    if n == 1:
        answer = 0
    elif m < n - 1:
        # Too few edges to connect n vertices, whatever their weights.
        answer = -1
    else:
        us = nums[2::3]
        vs = nums[3::3]
        ws = nums[4::3]
        order = sorted(range(m), key=ws.__getitem__)
        # parent[x] < 0: x is a root and -parent[x] is its tree size.
        parent = [-1] * n
        total = 0
        picked = 0
        need = n - 1
        for i in order:
            ru = us[i]
            while parent[ru] >= 0:
                p = parent[ru]
                gp = parent[p]
                if gp >= 0:
                    parent[ru] = gp
                ru = p
            rv = vs[i]
            while parent[rv] >= 0:
                p = parent[rv]
                gp = parent[p]
                if gp >= 0:
                    parent[rv] = gp
                rv = p
            if ru != rv:
                if parent[ru] > parent[rv]:
                    ru, rv = rv, ru
                parent[ru] += parent[rv]
                parent[rv] = ru
                total += ws[i]
                picked += 1
                if picked == need:
                    break
        answer = total if picked == need else -1
    fd = os.open("/output/" + name[:-3] + ".out", os.O_WRONLY | os.O_CREAT | os.O_TRUNC)
    try:
        os.write(fd, str(answer).encode() + b"\n")
    finally:
        os.close(fd)


main()

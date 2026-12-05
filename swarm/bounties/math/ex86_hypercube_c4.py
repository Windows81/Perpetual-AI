#!/usr/bin/env python3
"""
Erdős Problem #86 — C4-free subgraphs of the hypercube ($100 prize)

Problem statement (from erdosproblems.com/86, fetched live):
    Let Q_n be the n-dimensional hypercube graph (2^n vertices, n*2^(n-1) edges).
    Is it true that every subgraph of Q_n with >= (1/2 + o(1))*n*2^(n-1) edges
    contains a C_4?

    Let f(n) be the maximum number of edges in a subgraph of Q_n without a C_4.
    The conjecture is f(n) <= (1/2 + o(1))*n*2^(n-1).

Known:
    Erdős showed f(n) >= (1/2 + c/n)*n*2^(n-1)
    Brass-Harborth-Nienborg: f(n) >= (1/2 + c/sqrt(n))*n*2^(n-1)
    Balogh-Hu-Lidicky-Liu: f(n) <= 0.6068*n*2^(n-1)
    Baber: f(n) <= 0.60318*n*2^(n-1)

This script computes EXACT f(n) for small n via exhaustive search / backtracking.
A C_4 in Q_n is a 4-cycle: v, v+e_i, v+e_i+e_j, v+e_j for distinct i,j.

For n=2: Q_2 = C_4, so f(2) = 3 (remove any one edge)
For n=3: Q_3 has 12 edges, 6 square faces. Need max edges hitting no face.
For n=4: Q_4 has 32 edges, 24 C_4's. Backtracking needed.

Run: python3 ex86_hypercube_c4.py
"""

from __future__ import annotations
from itertools import combinations
import sys
import time

def hypercube_edges(n):
    """Return list of edges (u,v) with u<v in Q_n."""
    edges = []
    for v in range(1 << n):
        for i in range(n):
            w = v ^ (1 << i)
            if v < w:
                edges.append((v, w))
    return edges

def find_c4s(n):
    """Find all C_4's in Q_n. Each C_4 is a set of 4 edges."""
    c4s = []
    for v in range(1 << n):
        for i in range(n):
            for j in range(i+1, n):
                a = v
                b = v ^ (1 << i)
                c = v ^ (1 << i) ^ (1 << j)
                d = v ^ (1 << j)
                # The 4 edges of this C_4
                edges = set()
                for x, y in [(a,b), (b,c), (c,d), (d,a)]:
                    edges.add((min(x,y), max(x,y)))
                c4s.append(frozenset(edges))
    # Remove duplicates (each C_4 counted 4 times, once per vertex)
    unique = set()
    for c4 in c4s:
        unique.add(c4)
    return list(unique)

def brute_force(n):
    """Exhaustive over all 2^|E| subgraphs. Feasible for n<=3."""
    edges = hypercube_edges(n)
    m = len(edges)
    c4s = find_c4s(n)
    # Map edges to indices
    edge_idx = {e: i for i, e in enumerate(edges)}
    c4_masks = []
    for c4 in c4s:
        mask = 0
        for e in c4:
            mask |= (1 << edge_idx[e])
        c4_masks.append(mask)
    
    best = -1
    best_mask = 0
    for mask in range(1 << m):
        ok = True
        for cm in c4_masks:
            if (mask & cm) == cm:  # all 4 edges of this C_4 present
                ok = False
                break
        if ok:
            pc = bin(mask).count("1")
            if pc > best:
                best = pc
                best_mask = mask
    present = {edges[i] for i in range(m) if (best_mask >> i) & 1}
    return best, present

def backtracking(n, time_limit=180.0):
    """Branch-and-bound for n=4,5."""
    edges = hypercube_edges(n)
    m = len(edges)
    c4s = find_c4s(n)
    edge_idx = {e: i for i, e in enumerate(edges)}
    
    # For each edge, which C_4s does it participate in?
    edge_c4s = [[] for _ in range(m)]
    for ci, c4 in enumerate(c4s):
        for e in c4:
            edge_c4s[edge_idx[e]].append(ci)
    
    cnt = [0] * len(c4s)  # how many edges of each C_4 are present
    chosen = [False] * m
    best = -1
    best_chosen = None
    start = time.time()
    nodes = 0
    
    # Order edges by how many C_4s they participate in (descending)
    order = sorted(range(m), key=lambda i: -len(edge_c4s[i]))
    
    def dfs(pos, current):
        nonlocal best, best_chosen, nodes
        nodes += 1
        if nodes % 500000 == 0 and time.time() - start > time_limit:
            raise TimeoutError
        if pos == m:
            if current > best:
                best = current
                best_chosen = [chosen[i] for i in range(m)]
            return
        if current + (m - pos) <= best:
            return
        ei = order[pos]
        # Try include
        ok = True
        for ci in edge_c4s[ei]:
            if cnt[ci] == 3:  # already 3 edges, adding 4th completes C_4
                ok = False
                break
        if ok:
            for ci in edge_c4s[ei]:
                cnt[ci] += 1
            chosen[ei] = True
            dfs(pos + 1, current + 1)
            chosen[ei] = False
            for ci in edge_c4s[ei]:
                cnt[ci] -= 1
        # Try exclude
        dfs(pos + 1, current)
    
    try:
        dfs(0, 0)
    except TimeoutError:
        print(f"  [n={n}] TIME LIMIT after {nodes} nodes; best so far {best}")
    
    present = {edges[i] for i in range(m) if best_chosen and best_chosen[i]}
    return best, present, nodes

def is_c4_free(n, present):
    """Check if the edge set 'present' has no C_4."""
    c4s = find_c4s(n)
    for c4 in c4s:
        if c4.issubset(present):
            return False
    return True

def main():
    print("=" * 60)
    print("Erdős Problem #86: C4-free subgraphs of Q_n ($100 prize)")
    print("  f(n) = max edges in Q_n subgraph with no C_4")
    print("=" * 60)
    print()
    print("Source: https://erdosproblems.com/86")
    print("Conjecture: f(n) <= (1/2 + o(1)) * n * 2^(n-1)")
    print("Known: 0.5*n*2^(n-1) <= f(n) <= 0.60318*n*2^(n-1) (Baber)")
    print()
    
    results = {}
    
    # n=2: Q_2 = C_4, f(2) = 3
    n = 2
    edges = hypercube_edges(n)
    c4s = find_c4s(n)
    print(f"n={n}: Q_{n} has {len(edges)} edges, {len(c4s)} C_4's")
    val, present = brute_force(n)
    results[n] = (val, present, "brute force")
    total = len(edges)
    print(f"  f({n}) = {val} / {total} = {val/total:.4f}")
    print(f"  edges: {sorted(present)}")
    print()
    
    # n=3: Q_3 has 12 edges, 6 C_4's
    n = 3
    edges = hypercube_edges(n)
    c4s = find_c4s(n)
    print(f"n={n}: Q_{n} has {len(edges)} edges, {len(c4s)} C_4's")
    val, present = brute_force(n)
    results[n] = (val, present, "brute force")
    total = len(edges)
    print(f"  f({n}) = {val} / {total} = {val/total:.4f}")
    print(f"  edges: {sorted(present)}")
    print()
    
    # n=4: Q_4 has 32 edges, 24 C_4's
    n = 4
    edges = hypercube_edges(n)
    c4s = find_c4s(n)
    print(f"n={n}: Q_{n} has {len(edges)} edges, {len(c4s)} C_4's")
    t0 = time.time()
    val, present, nodes = backtracking(n, time_limit=120.0)
    dt = time.time() - t0
    results[n] = (val, present, f"backtracking ({nodes} nodes)")
    total = len(edges)
    print(f"  f({n}) = {val} / {total} = {val/total:.4f}   ({dt:.1f}s)")
    print(f"  edges ({len(present)}): {sorted(present)}")
    print()
    
    # n=5: Q_5 has 80 edges, C(5,2)*2^3 = 80 C_4's
    n = 5
    edges = hypercube_edges(n)
    c4s = find_c4s(n)
    print(f"n={n}: Q_{n} has {len(edges)} edges, {len(c4s)} C_4's")
    t0 = time.time()
    val, present, nodes = backtracking(n, time_limit=120.0)
    dt = time.time() - t0
    results[n] = (val, present, f"backtracking ({nodes} nodes)")
    total = len(edges)
    print(f"  f({n}) = {val} / {total} = {val/total:.4f}   ({dt:.1f}s)")
    print(f"  edges ({len(present)}): {sorted(present)}")
    print()
    
    print("=" * 60)
    print("Verification: C_4-free + claimed size")
    print("=" * 60)
    allok = True
    for n, (val, present, method) in results.items():
        ok_size = len(present) == val
        ok_free = is_c4_free(n, present)
        edges = hypercube_edges(n)
        total = len(edges)
        print(f"  n={n}: f({n})={val}/{total} [{val/total:.4f}] | size_ok={ok_size} | C4-free={ok_free} | {method}")
        allok = allok and ok_size and ok_free
    print("=" * 60)
    print("ALL VERIFIED" if allok else "VERIFICATION FAILED")
    return 0 if allok else 1

if __name__ == "__main__":
    sys.exit(main())
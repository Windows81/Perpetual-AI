#!/usr/bin/env python3
"""
Erdős Problem #241 — Maximum B_3 set in [1, N] ($100 prize)

Problem statement (from erdosproblems.com/241, fetched live):
    Let f(N) be the maximum size of A ⊆ {1,...,N} such that the sums
    a+b+c with a,b,c ∈ A are all distinct (aside from the trivial
    coincidences from commutativity).

    Is it true that f(N) ~ N^{1/3}?

Known:
    Bose-Chowla: f(N) ≥ (1+o(1)) N^{1/3}
    Green (2001): f(N) ≤ ((7/2)^{1/3}+o(1)) N^{1/3} ≈ 1.519 N^{1/3}

This script computes EXACT f(N) for small N by backtracking search.
A B_3 set is a set where all sums of three elements (with repetitions allowed)
are distinct, up to trivial permutations.
"""

from __future__ import annotations
from itertools import combinations_with_replacement
import sys
import time

def is_B3_set(A):
    """Check if A is a B_3 set: all sums a+b+c (with replacement) are distinct."""
    sums = set()
    for a, b, c in combinations_with_replacement(A, 3):
        s = a + b + c
        if s in sums:
            return False
        sums.add(s)
    return True

def has_B3_of_size(N, k):
    """Check if there's a B_3 set of size k in {1,...,N}. Uses backtracking."""
    
    def backtrack(start, current, sums):
        if len(current) == k:
            return current[:]
        
        if N - start + 1 < k - len(current):
            return None
        
        for x in range(start, N + 1):
            # Compute all new sums involving x with current elements
            new_sums = set()
            ok = True
            # x + x + x
            s = 3 * x
            if s in sums:
                continue
            new_sums.add(s)
            
            # x + x + a for each a in current
            for a in current:
                s = 2 * x + a
                if s in sums or s in new_sums:
                    ok = False
                    break
                new_sums.add(s)
            if not ok:
                continue
            
            # x + a + b for each a,b in current (a <= b)
            for i, a in enumerate(current):
                for b in current[i:]:
                    s = x + a + b
                    if s in sums or s in new_sums:
                        ok = False
                        break
                    new_sums.add(s)
                if not ok:
                    break
            if not ok:
                continue
            
            # All checks passed, recurse
            current.append(x)
            sums.update(new_sums)
            res = backtrack(x + 1, current, sums)
            if res:
                return res
            sums.difference_update(new_sums)
            current.pop()
        
        return None
    
    return backtrack(1, [], set())

def find_max_B3(N):
    """Find maximum k such that B_3 set of size k exists in [1, N]."""
    # Upper bound: k(k+1)(k+2)/6 ≤ 3N (pigeonhole on sums)
    max_k = int((18 * N) ** (1/3)) + 2
    
    for k in range(max_k, 0, -1):
        print(f"  Trying k={k} for N={N}...")
        result = has_B3_of_size(N, k)
        if result:
            return k, result
    return 0, []

def main():
    print("=" * 60)
    print("Erdős Problem #241: Max B_3 set in [1, N] ($100 prize)")
    print("  f(N) = max |A| ⊆ {1..N} with all a+b+c distinct")
    print("=" * 60)
    print()
    print("Source: https://erdosproblems.com/241")
    print("Bose-Chowla lower bound: f(N) ≥ (1+o(1)) N^{1/3}")
    print("Green upper bound: f(N) ≤ 1.519 N^{1/3}")
    print()
    
    results = {}
    for N in range(5, 31):
        t0 = time.time()
        k, A = find_max_B3(N)
        dt = time.time() - t0
        results[N] = (k, A)
        if k > 0 and not is_B3_set(A):
            print(f"  ERROR: verification failed!")
            return 1
        print(f"N={N:2d}: f(N)={k}  (time={dt:.2f}s)  set={A}")
    
    print()
    print("=" * 60)
    print("Summary")
    print("=" * 60)
    for N, (k, A) in results.items():
        print(f"  f({N}) = {k}  ({k/N**(1/3):.3f} * N^(1/3))  {A}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
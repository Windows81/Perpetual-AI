#!/usr/bin/env python3
"""
Erdős Problem #241 generalized — Maximum B_4 set in [1, N] ($100 prize)

Problem statement (from erdosproblems.com/241, fetched live):
    Let f(N) be the maximum size of A ⊆ {1,...,N} such that the sums
    a+b+c with a,b,c ∈ A are all distinct (aside from trivial coincidences).
    Is it true that f(N) ~ N^{1/3}?

    Generalization (Bose-Chowla conjecture): maximum size with all r-fold
    sums distinct is ~ N^{1/r}. Known only for r=2 (Sidon sets).

This script computes EXACT maximum B_4 set sizes for small N by backtracking.
A B_4 set is a set where all sums of four elements (with repetitions allowed)
are distinct, up to trivial permutations.

Run: python3 ex241_b4set.py
"""

from __future__ import annotations
from itertools import combinations_with_replacement
import sys
import time

def is_B4_set(A):
    """Check if A is a B_4 set: all sums a+b+c+d (with replacement) are distinct."""
    sums = set()
    for a, b, c, d in combinations_with_replacement(A, 4):
        s = a + b + c + d
        if s in sums:
            return False
        sums.add(s)
    return True

def has_B4_of_size(N, k):
    """Check if there's a B_4 set of size k in {1,...,N}. Uses backtracking."""
    
    def backtrack(start, current, sums):
        if len(current) == k:
            return current[:]
        
        if N - start + 1 < k - len(current):
            return None
        
        for x in range(start, N + 1):
            # Compute all new sums involving x with current elements
            new_sums = set()
            ok = True
            
            # x + x + x + x
            s = 4 * x
            if s in sums:
                continue
            new_sums.add(s)
            
            # x + x + x + a for each a in current
            for a in current:
                s = 3 * x + a
                if s in sums or s in new_sums:
                    ok = False
                    break
                new_sums.add(s)
            if not ok:
                continue
            
            # x + x + a + b for each a,b in current (a <= b)
            for i, a in enumerate(current):
                for b in current[i:]:
                    s = 2 * x + a + b
                    if s in sums or s in new_sums:
                        ok = False
                        break
                    new_sums.add(s)
                if not ok:
                    break
            if not ok:
                continue
            
            # x + a + b + c for each a,b,c in current (a <= b <= c)
            for i, a in enumerate(current):
                for j in range(i, len(current)):
                    b = current[j]
                    for c in current[j:]:
                        s = x + a + b + c
                        if s in sums or s in new_sums:
                            ok = False
                            break
                        new_sums.add(s)
                    if not ok:
                        break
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

def find_max_B4(N):
    """Find maximum k such that B_4 set of size k exists in [1, N]."""
    # Upper bound: C(k+3,4) ≤ 4N (pigeonhole on sums, max sum = 4N)
    # C(k+3,4) = (k+3)(k+2)(k+1)k/24 ≤ 4N
    # Rough: k^4/24 ≤ 4N → k ≤ (96N)^{1/4}
    max_k = int((96 * N) ** 0.25) + 2
    
    for k in range(max_k, 0, -1):
        result = has_B4_of_size(N, k)
        if result:
            return k, result
    return 0, []

def main():
    print("=" * 60)
    print("Erdős Problem #241 (generalized): Max B_4 set in [1, N]")
    print("  f_4(N) = max |A| ⊆ {1..N} with all a+b+c+d distinct")
    print("=" * 60)
    print()
    print("Source: https://erdosproblems.com/241")
    print("Bose-Chowla conjecture: max |A| with all r-fold sums distinct ~ N^{1/r}")
    print("Known only for r=2 (Sidon sets). r=3 is Problem #241 itself.")
    print("r=4 (this script): essentially unexplored for exact small values.")
    print()
    
    results = {}
    for N in range(1, 41):
        t0 = time.time()
        k, A = find_max_B4(N)
        dt = time.time() - t0
        results[N] = (k, A)
        if k > 0 and not is_B4_set(A):
            print(f"  ERROR: verification failed for N={N}!")
            return 1
        print(f"N={N:2d}: f_4(N)={k}  (time={dt:.2f}s)  set={A}")
    
    print()
    print("=" * 60)
    print("Summary")
    print("=" * 60)
    for N, (k, A) in results.items():
        print(f"  f_4({N}) = {k}  ({k/N**0.25:.3f} * N^(1/4))  {A}")
    
    # Jump points: minimum N for B_4 set of size k
    print()
    print("Jump points (min N for size k):")
    for k in range(1, 7):
        min_N = None
        for N, (val, _) in results.items():
            if val >= k:
                min_N = N
                break
        print(f"  k={k}: min N = {min_N}")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
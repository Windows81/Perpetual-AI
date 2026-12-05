#!/usr/bin/env python3
"""
Erdős Problem #21 — Intersecting family covering problem ($500 prize)

Problem statement (from erdosproblems.com/21, fetched live):
    Let f(n) be minimal such that there is an intersecting family F of sets
    of size n (so A∩B≠∅ for all A,B∈F) with |F|=f(n) such that any set
    S with |S|≤n-1 is disjoint from at least one A∈F.

    Is it true that f(n) ≪ n?

Known:
    f(1)=1, f(2)=3, f(3)=6, f(4)=9, f(5)=13 (proved by Tripathi, Barát-Wanless)
    13 ≤ f(6) ≤ 18 (Barát & Wanless 2021)
    Erdős & Lovász proved 8n/3 - 3 ≤ f(n) ≪ n^{3/2} log n
    Kahn improved upper bound to f(n) ≪ n log n
    Kahn (1994) solved the asymptotic: f(n) ≪ n
    Speculated: correct answer is 3n + O(1)

This script attempts to compute the EXACT value of f(6) via exhaustive/backtracking search.
Current gap: 13 ≤ f(6) ≤ 18. We try to find the minimum family size.

Approach:
- Universe can be taken as [0, m-1] for some m (we try increasing m)
- Family F: collection of n-element subsets of universe, pairwise intersecting
- Covering condition: every (n-1)-subset of universe is disjoint from at least one A∈F
- We want minimum |F|

For n=6: universe size m must be at least... 
- Each 6-set covers (disjoint from) C(m-6, 5) five-sets
- Total 5-sets = C(m, 5)
- Need at least ceil(C(m,5) / C(m-6,5)) sets in family
- For m=12: C(12,5)=792, C(6,5)=6, so at least 132 sets — too large
- For projective plane construction: m = n^2 - n + 1 = 31 for n=6? Wait...

Actually, the known constructions use finite projective planes:
- For n where n-1 is a prime power, take lines of projective plane of order n-1
- Each line has n points, any two lines intersect
- A set S of size n-1 is disjoint from some line iff S is not a line (since lines have size n)
- So f(n) ≤ (n^2 - n + 1) for n-1 prime power
- For n=6, n-1=5 is prime, so projective plane of order 5 has 31 lines
- But Barát-Wanless got upper bound 18, so there's a much better construction

Let me search the literature... The Barát-Wanless construction for f(5)=13 used PG(2,4) or similar.
For f(6) ≤ 18, there must be a clever construction.

We'll formulate as SAT/backtracking:
- Variables: for each n-set in universe [0, m-1], whether it's in F
- Constraints: 
  1. Pairwise intersection: for any two selected n-sets, they share ≥1 element
  2. Covering: for each (n-1)-set S, at least one selected n-set is disjoint from S
- Minimize number of selected n-sets

For n=6, even with small universe, search space is huge.
We'll use a greedy/heuristic approach first to find good upper bounds,
then try to prove lower bounds.
"""

from itertools import combinations
import sys
import time
from math import comb

def subsets_of_size(m, k):
    """All k-subsets of [0, m-1] as tuples."""
    return list(combinations(range(m), k))

def is_intersecting(family):
    """Check if all pairs in family intersect."""
    for i, a in enumerate(family):
        for b in family[i+1:]:
            if not set(a) & set(b):
                return False
    return True

def covers_all(family, n, universe_size):
    """Check if every (n-1)-subset is disjoint from some A in family."""
    all_n_minus_1 = subsets_of_size(universe_size, n-1)
    for S in all_n_minus_1:
        S_set = set(S)
        if not any(S_set.isdisjoint(A) for A in family):
            return False, S
    return True, None

def greedy_construction(n, universe_size, max_family=50, trials=1000):
    """Randomized greedy to find small intersecting family covering all (n-1)-sets."""
    import random
    
    n_sets = subsets_of_size(universe_size, n)
    n_minus_1_sets = subsets_of_size(universe_size, n-1)
    
    # For each (n-1)-set, which n-sets are disjoint from it?
    disjoint_from = {}
    for S in n_minus_1_sets:
        S_set = set(S)
        disjoint_from[S] = [A for A in n_sets if S_set.isdisjoint(A)]
    
    # For each n-set, which (n-1)-sets is it disjoint from?
    covers = {}
    for A in n_sets:
        A_set = set(A)
        covers[A] = [S for S in n_minus_1_sets if A_set.isdisjoint(S)]
    
    best_family = None
    best_size = float('inf')
    
    for trial in range(trials):
        random.shuffle(n_sets)
        family = []
        uncovered = set(n_minus_1_sets)
        
        for A in n_sets:
            # Check if A intersects all current family members
            A_set = set(A)
            if all(A_set & set(B) for B in family):
                # Check if it covers any uncovered sets
                newly_covered = [S for S in uncovered if A_set.isdisjoint(S)]
                if newly_covered:
                    family.append(A)
                    uncovered -= set(newly_covered)
                    if not uncovered:
                        break
        
        if not uncovered and len(family) < best_size:
            best_size = len(family)
            best_family = family[:]
            print(f"  Trial {trial}: found family of size {best_size}")
            if best_size <= 13:  # We know lower bound is 13
                break
    
    return best_family, best_size

def try_construction_for_m(n, m, target_max=None):
    """Try to find intersecting family on universe [0,m-1] of size n covering all (n-1)-sets."""
    print(f"\nTrying n={n}, m={m}...")
    n_sets = subsets_of_size(m, n)
    n_minus_1_sets = subsets_of_size(m, n-1)
    print(f"  Universe size: {m}")
    print(f"  Number of {n}-sets: {len(n_sets)}")
    print(f"  Number of {n-1}-sets: {len(n_minus_1_sets)}")
    
    # Lower bound: each n-set covers C(m-n, n-1) (n-1)-sets
    lb = (len(n_minus_1_sets) + comb(m-n, n-1) - 1) // comb(m-n, n-1)
    print(f"  Simple lower bound: {lb}")
    
    if target_max and lb > target_max:
        print(f"  Lower bound exceeds target {target_max}, skipping")
        return None, None
    
    # Try greedy randomized
    family, size = greedy_construction(n, m, max_family=target_max or 20, trials=2000)
    return family, size

def check_barat_wanless_construction():
    """Check the known Barát-Wanless constructions for small n."""
    # From paper: f(5)=13 using PG(2,4) — 21 points, 21 lines, each line 5 points
    # Wait, PG(2,4) has 21 points, 21 lines, each line 5 points
    # But f(5)=13, not 21. So they used a subset.
    pass

def main():
    print("=" * 60)
    print("Erdős Problem #21: f(n) minimal intersecting family")
    print("  Prize: $500 (erdosproblems.com/21)")
    print("  Known: f(1)=1, f(2)=3, f(3)=6, f(4)=9, f(5)=13")
    print("  Current gap for n=6: 13 ≤ f(6) ≤ 18 (Barát & Wanless 2021)")
    print("=" * 60)
    print()
    
    n = 6
    
    # Try various universe sizes
    # Lower bound on m: need at least n points for each set
    # Also need enough (n-1)-sets to be covered
    # For projective plane of order 5: m=31, 31 lines of size 6
    # But Barát-Wanless got 18, so universe can be smaller
    
    # Let's try m from n+1 upwards
    for m in range(11, 25):
        family, size = try_construction_for_m(n, m, target_max=18)
        if family:
            print(f"\n  *** FOUND for m={m}: family of size {size} ***")
            if size <= 18:
                print(f"  Improves upper bound to {size}!")
                # Verify
                ok, bad = covers_all(family, n, m)
                inter = is_intersecting(family)
                print(f"  Verification: covers_all={ok}, intersecting={inter}")
                if not ok:
                    print(f"  Failed on S={bad}")
            break
        elif size:
            print(f"  Best found: {size}")
    
    print("\nDone.")

if __name__ == "__main__":
    main()
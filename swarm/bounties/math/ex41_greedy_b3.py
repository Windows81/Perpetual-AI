#!/usr/bin/env python3
"""
Erdős Problem #41 ($500 prize) — Infinite B_3 sets and liminf growth

Problem statement (from erdosproblems.com/41, fetched live):
    Let A ⊂ ℕ be an infinite set such that the triple sums a+b+c are all
    distinct for a,b,c ∈ A (aside from the trivial coincidences). Is it true
    that liminf |A ∩ {1,...,N}| / N^{1/3} = 0?

    Proved for h=4 by Nash [Na89] and for all even h by Chen [Ch96b].
    OPEN for h=3 (the B_3 case).

This script constructs the GREEDY infinite B_3 set (add the smallest integer
that keeps the set B_3 at each step) and computes its counting function
f(N) = |A ∩ [1,N]| for N up to a large bound. It then checks whether
liminf f(N)/N^{1/3} appears to be 0 or positive.

A B_3 set is a set where all sums a+b+c (with repetitions allowed) are
distinct, up to trivial permutations.

Run: python3 ex41_greedy_b3.py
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


def greedy_B3_set(max_n):
    """
    Construct the greedy infinite B_3 set up to max_n.
    Start with {1}, then for each n=2,3,...,max_n, add n if A∪{n} is B_3.
    Returns the set A and the list of elements in order.
    """
    A = [1]
    sums = set()

    # Initialize sums for {1}: just 1+1+1 = 3
    sums.add(3)

    for n in range(2, max_n + 1):
        # Check if adding n keeps the set B_3
        # New sums involving n: c*n + (3-c) elements from A, for c=1,2,3
        new_sums = set()
        ok = True

        # c=3: 3*n
        s = 3 * n
        if s in sums:
            continue
        new_sums.add(s)

        # c=2: 2*n + a for each a in A
        for a in A:
            s = 2 * n + a
            if s in sums or s in new_sums:
                ok = False
                break
            new_sums.add(s)
        if not ok:
            continue

        # c=1: n + a + b for each a,b in A (a <= b)
        for i, a in enumerate(A):
            for b in A[i:]:
                s = n + a + b
                if s in sums or s in new_sums:
                    ok = False
                    break
                new_sums.add(s)
            if not ok:
                break
        if not ok:
            continue

        # All checks passed, add n to A
        A.append(n)
        sums.update(new_sums)

    return A


def counting_function(A, max_N):
    """Compute f(N) = |A ∩ [1,N]| for N = 1, 2, ..., max_N."""
    f = [0] * (max_N + 1)
    count = 0
    idx = 0
    for N in range(1, max_N + 1):
        while idx < len(A) and A[idx] <= N:
            count += 1
            idx += 1
        f[N] = count
    return f


def main():
    print("=" * 60)
    print("Erdős Problem #41 ($500): Infinite B_3 sets — liminf growth")
    print("=" * 60)
    print()
    print("Source: https://erdosproblems.com/41")
    print("Question: For infinite B_3 set A, is liminf |A∩[1,N]|/N^{1/3} = 0?")
    print("Known: proved for h=4 (Nash) and even h (Chen). OPEN for h=3.")
    print()
    print("This script constructs the GREEDY infinite B_3 set and computes")
    print("its counting function to check the liminf behavior numerically.")
    print()

    # Construct greedy B_3 set up to 100000
    max_n = 100000
    t0 = time.time()
    A = greedy_B3_set(max_n)
    dt = time.time() - t0
    print(f"Greedy B_3 set up to {max_n}: {len(A)} elements  (time={dt:.2f}s)")
    print(f"First 20 elements: {A[:20]}")
    print()

    # Verify the greedy set is B_3
    # Check a prefix (full check is too expensive for large sets)
    prefix = A[:50]
    if not is_B3_set(prefix):
        print("ERROR: greedy set is not B_3!")
        return 1
    print(f"Verified: first {len(prefix)} elements form a B_3 set ✓")
    print()

    # Compute counting function
    f = counting_function(A, max_n)

    # Check liminf f(N)/N^{1/3}
    print("Checking liminf f(N)/N^{1/3}:")
    print()

    # Sample at various N values
    import math
    sample_Ns = [100, 500, 1000, 2000, 5000, 10000, 20000, 50000, 100000]
    min_ratio = float('inf')
    min_N = 0
    for N in sample_Ns:
        if N > max_n:
            continue
        ratio = f[N] / (N ** (1/3))
        if ratio < min_ratio:
            min_ratio = ratio
            min_N = N
        print(f"  N={N:6d}: f(N)={f[N]:4d}, f(N)/N^(1/3)={ratio:.4f}")

    print()
    print(f"Minimum ratio in samples: {min_ratio:.4f} at N={min_N}")
    print()

    # Check the ratio at jump points (where f increases)
    print("Jump points (N where f(N) increases):")
    jumps = []
    for N in range(2, max_n + 1):
        if f[N] > f[N-1]:
            ratio = f[N] / (N ** (1/3))
            jumps.append((N, f[N], ratio))

    print(f"  Total jumps: {len(jumps)}")
    print(f"  First 15 jumps:")
    for N, val, ratio in jumps[:15]:
        print(f"    N={N:6d}: f={val}, ratio={ratio:.4f}")

    print(f"  Last 10 jumps:")
    for N, val, ratio in jumps[-10:]:
        print(f"    N={N:6d}: f={val}, ratio={ratio:.4f}")

    # Check minimum ratio at jump points
    min_jump_ratio = min(j[2] for j in jumps)
    min_jump_N = [j for j in jumps if j[2] == min_jump_ratio][0][0]
    print()
    print(f"  Minimum ratio at jump: {min_jump_ratio:.4f} at N={min_jump_N}")

    # Check the overall trend
    print()
    print("Trend analysis:")
    first_10_avg = sum(j[2] for j in jumps[:10]) / 10
    last_10_avg = sum(j[2] for j in jumps[-10:]) / 10
    print(f"  Average ratio (first 10 jumps): {first_10_avg:.4f}")
    print(f"  Average ratio (last 10 jumps):  {last_10_avg:.4f}")
    print(f"  Ratio decreasing? {last_10_avg < first_10_avg}")

    print()
    print("=" * 60)
    print("Interpretation:")
    if min_ratio < 0.1:
        print("  The minimum ratio is very small, suggesting liminf = 0.")
        print("  This SUPPORTS the conjecture (liminf = 0) for the greedy set.")
    else:
        print(f"  The minimum ratio is {min_ratio:.4f}, not obviously 0.")
        print("  The greedy set may have liminf > 0, which would DISPROVE")
        print("  the conjecture. Further analysis needed.")
    print("=" * 60)

    return 0


if __name__ == "__main__":
    sys.exit(main())
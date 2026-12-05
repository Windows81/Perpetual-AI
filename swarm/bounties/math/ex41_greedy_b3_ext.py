#!/usr/bin/env python3
"""
Erdős Problem #41 ($500) — Extended greedy B_3 set computation to N=1,000,000.

Extends ex41_greedy_b3.py to larger N to check if liminf f(N)/N^{1/3} → 0.
"""

from __future__ import annotations
from itertools import combinations_with_replacement
import sys
import time
import math


def greedy_B3_set(max_n):
    """Construct the greedy infinite B_3 set up to max_n."""
    A = [1]
    sums = {3}  # 1+1+1

    for n in range(2, max_n + 1):
        new_sums = set()
        ok = True

        s = 3 * n
        if s in sums:
            continue
        new_sums.add(s)

        for a in A:
            s = 2 * n + a
            if s in sums or s in new_sums:
                ok = False
                break
            new_sums.add(s)
        if not ok:
            continue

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

        A.append(n)
        sums.update(new_sums)

    return A


def main():
    print("=" * 60)
    print("Erdős Problem #41 ($500): Extended greedy B_3 to N=1,000,000")
    print("=" * 60)
    print()

    max_n = 1000000
    t0 = time.time()
    A = greedy_B3_set(max_n)
    dt = time.time() - t0
    print(f"Greedy B_3 set up to {max_n}: {len(A)} elements  (time={dt:.2f}s)")
    print(f"Last 10 elements: {A[-10:]}")
    print()

    # Compute ratios at various N
    print("f(N)/N^(1/3) at sampled N:")
    sample_Ns = [1000, 5000, 10000, 50000, 100000, 200000, 500000, 1000000]
    ratios = []
    for N in sample_Ns:
        if N > max_n:
            continue
        # Count elements <= N
        count = sum(1 for a in A if a <= N)
        ratio = count / (N ** (1/3))
        ratios.append((N, count, ratio))
        print(f"  N={N:8d}: f(N)={count:4d}, ratio={ratio:.4f}")

    print()

    # Check the ratio at each jump point
    print("Ratio at each jump (last 15 jumps):")
    jumps = []
    prev_count = 1
    prev_N = 1
    for a in A[1:]:
        ratio = len([x for x in A if x <= a]) / (a ** (1/3))
        jumps.append((a, ratio))
    print(f"  Total jumps: {len(jumps)}")
    for N, ratio in jumps[-15:]:
        print(f"    N={N:8d}: ratio={ratio:.4f}")

    print()
    min_ratio = min(j[1] for j in jumps)
    min_N = [j for j in jumps if j[1] == min_ratio][0][0]
    print(f"Minimum ratio at jump: {min_ratio:.4f} at N={min_N}")

    # Trend
    print()
    print("Trend (average of 10-jump windows):")
    for i in range(0, len(jumps) - 10, max(1, len(jumps) // 10)):
        window = jumps[i:i+10]
        avg = sum(j[1] for j in window) / len(window)
        print(f"  Jumps {i+1:3d}-{i+len(window):3d}: avg ratio = {avg:.4f}")

    # Extrapolate
    print()
    if ratios:
        first_ratio = ratios[0][2]
        last_ratio = ratios[-1][2]
        print(f"First sampled ratio: {first_ratio:.4f} (N={ratios[0][0]})")
        print(f"Last sampled ratio:  {last_ratio:.4f} (N={ratios[-1][0]})")
        print(f"Ratio decreased by factor {first_ratio/last_ratio:.2f}")

        # Rough extrapolation: if ratio ~ C / N^α, estimate α
        if len(ratios) >= 2:
            r1, r2 = ratios[0], ratios[-1]
            alpha = math.log(r1[2]/r2[2]) / math.log(r2[0]/r1[0])
            print(f"Estimated decay exponent α ≈ {alpha:.4f} (ratio ~ N^(-α))")
            if alpha > 0:
                print(f"  → ratio → 0 as N → ∞ (SUPPORTS conjecture)")
            else:
                print(f"  → ratio does not → 0 (would DISPROVE conjecture)")

    return 0


if __name__ == "__main__":
    sys.exit(main())
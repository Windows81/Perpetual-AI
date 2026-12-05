#!/usr/bin/env python3
"""
Targeted search for first 5-element B_6 set.
Fixes first two elements as 1, 2 (all known B_r sets start with 1, 2).
Searches for remaining 3 elements with minimum maximum element.
"""

from __future__ import annotations
from itertools import combinations_with_replacement
import sys
import time


def is_B6_set(A):
    sums = set()
    for combo in combinations_with_replacement(A, 6):
        s = sum(combo)
        if s in sums:
            return False
        sums.add(s)
    return True


def has_B6_of_size_fixed(N, k, fixed_prefix):
    """Check if there's a B_6 set of size k in {1,...,N} starting with fixed_prefix."""
    current = list(fixed_prefix)
    sums = set()

    # Initialize sums with all combinations from fixed_prefix
    for combo in combinations_with_replacement(current, 6):
        s = sum(combo)
        if s in sums:
            return None  # fixed prefix itself is not B_6
        sums.add(s)

    # Now add new elements
    start = fixed_prefix[-1] + 1 if fixed_prefix else 1

    def backtrack(start, current, sums, remaining):
        if remaining == 0:
            return current[:]

        if N - start + 1 < remaining:
            return None

        for x in range(start, N + 1):
            new_sums = set()
            ok = True

            # Check all sums involving x with current elements
            # c = number of times x appears (1 to 6)
            for c in range(6, 0, -1):
                base = c * x
                for combo in combinations_with_replacement(current, 6 - c):
                    s = base + sum(combo)
                    if s in sums or s in new_sums:
                        ok = False
                        break
                    new_sums.add(s)
                if not ok:
                    break

            # Also check sums with multiple x's
            for c in range(2, 7):
                if c <= 6:
                    base = c * x
                    # sums with c copies of x and (6-c) copies of... x or current
                    # This is handled by combinations_with_replacement(current + [x], 6-c)
                    pass

            # Actually, we need to check ALL sums involving x:
            # For each way to have j copies of x (1..6) and (6-j) copies from current+x
            # But current already includes previous elements, and x is new
            # The sums involving x are: for j=1..6, j*x + sum of (6-j) elements from current
            # (since x is not yet in current)
            # We already checked j=1..6 above with combinations_with_replacement(current, 6-j)

            if not ok:
                continue

            current.append(x)
            sums.update(new_sums)
            res = backtrack(x + 1, current, sums, remaining - 1)
            if res:
                return res
            sums.difference_update(new_sums)
            current.pop()

        return None

    result = backtrack(start, current, sums, k - len(fixed_prefix))
    return result


def main():
    print("=" * 60)
    print("Targeted search for first 5-element B_6 set")
    print("Fixed prefix: [1, 2], searching for 3 more elements")
    print("=" * 60)
    print()

    t0 = time.time()
    for N in range(29, 201):
        result = has_B6_of_size_fixed(N, 5, [1, 2])
        dt = time.time() - t0
        if result:
            assert is_B6_set(result), f"Verification failed for {result}"
            print(f"FOUND: f_6({N}) = 5, set = {result}  (elapsed={dt:.2f}s)")
            print(f"B_6 jump sequence: 1, 2, 8, 29, {N}")
            return 0
        if N % 5 == 0:
            print(f"  N={N}: no 5-element B_6 set with prefix [1,2]  (elapsed={dt:.2f}s)", flush=True)

    print(f"No 5-element B_6 set found for N <= 200  (elapsed={time.time()-t0:.2f}s)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
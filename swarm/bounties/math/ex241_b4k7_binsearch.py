#!/usr/bin/env python3
"""
Erdős Problem #241 (generalized r=4) — Binary-search the exact k=7 jump for B₄ ($100 prize).

Monotonicity: "a k-element B_r set exists in [1,N]" is monotone in N
(if a set fits in [1,N] it also fits in [1,N+1]). So the jump point
= minimal N with a 7-element B₄ set is found by binary search, O(log range)
checks instead of O(range) serial checks.

Sound reduction (WLOG min element = 1): translate so min element = 1;
r-sums shift by r(min-1), distinctness preserved, max non-increasing.
Hence a k-element B_r set exists in [1,N] iff one exists containing 1.
We fix element 1 = 1 and only search sets containing 1.

Bounds (unconditional):
  lower: no 7-set in [1,132]  -> jump >= 133  (ex241_b4k7_full.py, N=107..132;
                                     N=102..106 via ex241_b4k6.py)
  upper: 7-set {1,2,54,129,208,217,223} exists at N=223  -> jump <= 223
         (conditional witness ex241_b4k7_cond.py; contains 1 so valid unconditionally,
          independently re-verified with is_Br_set)

Search interval: jump in (132, 223]. Binary search narrows to exact value.

Closest known result (erdosproblems.com/241, fetched live):
    Bose-Chowla (1962): (1+o(1)) N^{1/r} <= f_r(N); known exactly only for r=2.
    $100 prize for the base problem.

State is persisted to ex241_b4k7_binsearch_state.json so interrupted runs resume.

Run: python3 ex241_b4k7_binsearch.py
"""

from __future__ import annotations
import json
import os
import sys
import time

R = 4
K = 7

STATE_FILE = "ex241_b4k7_binsearch_state.json"

from ex241_b4k7_full import has_Br_of_size, is_Br_set  # noqa: E402


def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE) as f:
            st = json.load(f)
        return st
    st = {"lo": 132, "hi": 223, "checks": [],
          "witness": [1, 2, 54, 129, 208, 217, 223]}
    assert is_Br_set(st["witness"], R)
    return st


def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)


def check(N):
    t0 = time.time()
    res = has_Br_of_size(N, K, R)
    dt = time.time() - t0
    if res is not None:
        assert is_Br_set(res, R), f"Verification failed for {res}"
        print(f"  N={N}: 7-SET EXISTS {res}  ({dt:.2f}s)", flush=True)
        return True, res
    print(f"  N={N}: no 7-set  ({dt:.2f}s)", flush=True)
    return False, None


def main():
    state = load_state()
    lo = state["lo"]
    hi = state["hi"]
    checks = state.get("checks", [])
    witness = state.get("witness", [1, 2, 54, 129, 208, 217, 223])

    print("=" * 66)
    print(f"Erdős #241 generalized r={R}: binary-search exact k={K} jump for B_{R}")
    print(f"  Sound WLOG min element = 1; fix element 1 = 1 (translation argument).")
    print(f"  Current bracket: jump in ({lo}, {hi}]  (no set at {lo}, set exists at {hi})")
    print(f"  Prior checks: {[c['N'] for c in checks]}")
    print(f"  Source: https://erdosproblems.com/241 ($100 prize, base problem).")
    print("=" * 66)
    print()

    t0 = time.time()
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if any(c["N"] == mid for c in checks):
            print(f"  N={mid}: already checked, advancing bracket from recorded result",
                  flush=True)
            rec = next(c for c in checks if c["N"] == mid)
            if rec["exists"]:
                hi = mid
                if rec.get("set"):
                    witness = rec["set"]
            else:
                lo = mid
            state["lo"], state["hi"], state["checks"], state["witness"] = lo, hi, checks, witness
            save_state(state)
            print(f"  bracket now: jump in ({lo}, {hi}]  (total={time.time()-t0:.2f}s)",
                  flush=True)
            continue
        exists, res = check(mid)
        checks.append({"N": mid, "exists": exists, "set": res})
        if exists:
            hi = mid
            witness = res
        else:
            lo = mid
        state["lo"], state["hi"], state["checks"], state["witness"] = lo, hi, checks, witness
        save_state(state)
        print(f"  bracket now: jump in ({lo}, {hi}]  (total={time.time()-t0:.2f}s)",
              flush=True)

    print("=" * 66)
    print(f"RESULT: exact k={K} jump for B_{R} is N = {hi}")
    print(f"  No 7-set in [1, {lo}]; 7-set exists at {hi}.")
    if witness is not None:
        assert is_Br_set(witness, R)
        print(f"  Witness at {hi}: {witness}")
    print(f"  Total elapsed: {time.time()-t0:.2f}s")
    print("=" * 66)
    return 0


if __name__ == "__main__":
    sys.exit(main())

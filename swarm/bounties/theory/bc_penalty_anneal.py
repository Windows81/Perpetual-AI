#!/usr/bin/env python3
"""Penalty-annealing for dense B3: start from random dense set,
minimize E_X/|A|^4 + λ*violations + μ*(|A|-k_target)^2.
Measurement only.
"""
import itertools, math, random, sys
import numpy as np

def B3_violations(A):
    sums = {}
    viol = 0
    for s in itertools.combinations_with_replacement(A, 3):
        v = sum(s)
        if v in sums:
            viol += 1
        sums[v] = sums.get(v, 0) + 1
    return viol

def E_vals(A, N, Xmax=20):
    n = len(A)
    v = round(N ** (16 / 17)); Mg = 2 * N + v
    r = np.arange(1, Xmax + 1)
    ph = 2 * np.pi * np.outer(r, A) / Mg
    hats = (np.cos(ph).sum(axis=1) ** 2 + np.sin(ph).sum(axis=1) ** 2) / n ** 2
    cum = 2 * np.cumsum(hats ** 2)
    return {X: float(cum[X - 1]) for X in (6, 10, 17, 20)}

def penalty_anneal(N, k_target, Xobj=20, seconds=120, seed=1):
    rng = random.Random(seed)
    np.random.seed(seed)

    # Start from random dense set (larger than target)
    A = sorted(rng.sample(range(1, N + 1), k_target + 10))
    n = len(A)
    v = round(N ** (16 / 17)); Mg = 2 * N + v
    r = np.arange(1, Xobj + 1)
    ph = np.exp(1j * 2 * np.pi * np.outer(r, np.arange(1, N + 1)) / Mg)  # (Xobj, N)

    def compute_obj(A):
        nA = len(A)
        hats = ph[:, np.array(A) - 1].sum(axis=1)
        mag2 = np.abs(hats) ** 2 / nA ** 2
        EX = 2 * np.sum(mag2 ** 2)
        viol = B3_violations(A)
        size_pen = (nA - k_target) ** 2
        return EX, viol, nA, size_pen

    EX, viol, nA, size_pen = compute_obj(A)
    lam = 1.0
    mu = 0.1
    best_A = list(A)
    best_viol = viol
    best_EX = EX
    start_time = __import__('time').time()

    while __import__('time').time() - start_time < seconds:
        frac = (__import__('time').time() - start_time) / seconds
        lam = 1.0 * (1 + 1000 * frac)       # violations penalty grows
        mu = 0.1 * (1 + 100 * frac)         # size penalty grows
        T = 0.05 * (1 - frac) + 0.0001

        # pick move
        move_type = rng.random()
        if move_type < 0.5 and nA > 1:
            # swap
            o = rng.choice(A)
            rest = [a for a in A if a != o]
            x = rng.randint(1, N)
            while x in rest:
                x = rng.randint(1, N)
            A2 = sorted(rest + [x])
        elif move_type < 0.8:
            # add
            x = rng.randint(1, N)
            while x in A:
                x = rng.randint(1, N)
            A2 = sorted(A + [x])
        else:
            # remove
            if nA <= k_target - 5:
                continue
            o = rng.choice(A)
            A2 = [a for a in A if a != o]

        EX2, viol2, nA2, size_pen2 = compute_obj(A2)
        obj2 = EX2 + lam * viol2 + mu * size_pen2
        obj = EX + lam * viol + mu * size_pen

        if obj2 <= obj or rng.random() < math.exp(-(obj2 - obj) / max(1e-12, T)):
            A = A2
            EX, viol, nA, size_pen = EX2, viol2, nA2, size_pen2
            if viol == 0 and EX < best_EX - 1e-12:
                best_EX = EX
                best_A = list(A)
                best_viol = 0

    return best_A, best_EX, E_vals(best_A, N), best_viol

def main():
    N = 29791
    for k in [25, 28, 31]:
        dens = k / N ** (1/3)
        print(f"trying N={N} k={k} density={dens:.3f}")
        A, EX, E, viol = penalty_anneal(N, k, seconds=80)
        print(f"  result: |A|={len(A)} E6={E[6]:.4f} E10={E[10]:.4f} E17={E[17]:.4f} E20={E[20]:.4f} viol={viol}")
        sys.stdout.flush()

if __name__ == "__main__":
    main()
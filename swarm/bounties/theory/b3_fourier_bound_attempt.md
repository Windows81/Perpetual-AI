# Attempt: B₃-Specific Fourier Bound E(X)/|A|⁴ ≥ 0.4

**Goal:** Prove that for any B₃ set A ⊆ [1,N], the Fourier energy E(X) = ∑_{0<|r|≤X} |Â(r)|⁴ (with f = NA/|A|, embedding ℤ_{2N+v}) satisfies E(X)/|A|⁴ ≥ 0.4 uniformly, for appropriate X = X(N) → ∞.

**Motivation:** Green's Theorem 12 gives γ ≥ 1/7 ≈ 0.143 for arbitrary sets. If B₃ sets have γ_{B₃} ≥ 0.4, the constant would improve from 1.519 to (4/1.4)^{1/3} ≈ 1.42.

**Status:** ATTEMPTED, NOT PROVEN. Measurement shows this fails for optimized sets.

---

## 1. What Would Need to Be Proved

To prove γ_{B₃} ≥ 0.4 in Green's template, we would need:

**Claim:** For any B₃ set A with |A| = k and N^{1/3} ~ k (density), and for X = X(N) → ∞ with X/N → 0, the energy E(X)/k⁴ ≥ 0.4(1−o(1)).

In Green's framework, this requires showing that the **Fourier coefficients** Â(r) for B₃ sets satisfy a lower bound on their fourth-moment energy that is tighter than the arbitrary-set bound.

---

## 2. Why This Is Hard

### 2.1 The Arbitrary-Set Floor

For arbitrary sets f on [1,N], Green's Theorem 6 (via test function p) gives γ ≥ 1/7. This is a **universal** bound that doesn't use any structure of A beyond |f| = N.

The universal optimum γ_opt ≈ 0.15 (convex optimization over probability measures on [0,π]) is the **absolute floor** for any set, B₃ or not.

### 2.2 What B₃ Structure Adds

B₃ structure imposes that **triple-sums are distinct**. This constrains the **correlation structure** of A, which in turn constrains the Fourier coefficients.

Specifically, the B₃ condition means:
$$\sum_{a,b,c \in A} \omega^{r(a+b+c)} = \hat A(r)^3$$

has **no cross-terms** from collisions. For a general set, collisions in triple-sums would add interference terms.

### 2.3 The Threat: Cancellation

The main threat to a uniform lower bound is **cancellation**: a B₃ set could be arranged so that Â(1) ≈ 0 (elements split between two ends), reducing the r=1 contribution to E(X).

**Measured (§16 of notes):** Two-cluster B₃ sets (interleaved/shuffled greedy) do cancel r=1 (|Â(1)|/k down to 0.40–0.50), but the mass moves to r=2,3 (|Â(3)|/k ≈ 0.94–0.96), giving E/k⁴ ≈ 3.3–3.5 — **much larger** than Bose–Chowla.

So cancellation **backfires** for unoptimized sets.

### 2.4 The Real Problem: Optimization

**Measured (§17 of notes):** When B₃ sets are **optimized** (swap annealing, guided greedy) to minimize E_X/k⁴:

| Config (k, X_obj) | k/N^{1/3} | best E_{X_obj}/k⁴ | floor at same X |
|---|---|---|---|
| k=20, X=10 | 0.644 | 0.3710 | 0.3539 (+4.9%) |
| k=20, X=17 | 0.644 | 0.4131 | 0.3966 (+4.2%) |
| k=20, X=20 | 0.644 | 0.4156 | 0.4033 (+3.0%) |
| k=30, X=20 | 0.615 | 0.4070 | 0.3831 (+6.2%) |

**Key finding:** Optimized B₃ sets get **within 3–6% of the arbitrary-set floor**. They do NOT have E/k⁴ ≥ 0.4 — they get as low as 0.371 at X=10 (which is below 0.4).

**Conclusion:** The claim γ_{B₃} ≥ 0.4 is **false** for finite parameters. Whether it holds asymptotically (k,X → ∞ at density) remains open, but the trend (excess grows slightly with k at fixed X) suggests it does not.

---

## 3. Why the Proof Fails

### 3.1 The Obstruction

To prove γ_{B₃} ≥ 0.4, we would need to show that **every** B₃ set has Fourier energy at least 0.4k⁴. But:

1. The **arbitrary-set floor** at X=10 is 0.3539 < 0.4.
2. Optimized B₃ sets achieve 0.3710 at X=10, which is **below 0.4**.
3. At X=20, the floor is 0.4033 and optimized sets achieve 0.4156 — barely above 0.4, and the excess is only 3%.

As X → ∞, the floor converges to γ_opt ≈ 0.15, which is **far below 0.4**.

### 3.2 What Would Be Needed

For a proof of γ_{B₃} ≥ 0.4, we would need:

- A **B₃-specific inequality** that bounds some Fourier moment more tightly than the arbitrary-set bound.
- The inequality must be **uniform** over all B₃ sets, including optimized ones.
- The inequality must hold **asymptotically** (X → ∞), not just at finite X.

**None of these are available.** The B₃ structure (distinct triple-sums) constrains the **correlation** of A but does not seem to force a **lower bound** on Fourier energy that exceeds the universal floor.

### 3.3 The Dense Regime

At density k³/N ~ 1 (Bose–Chowla sets), the situation is even worse:

| q | N=q³ | k/N^{1/3} | BC E₂₀/k⁴ | floor | excess |
|---|---|---|---|---|---|
| 31 | 29791 | 1.000 | 0.8187 | 0.4034 | +103% |
| 37 | 50653 | 1.000 | 0.7849 | 0.3941 | +99% |
| 47 | 103823 | 1.000 | 0.6647 | 0.3825 | +74% |

BC sets sit **74–103% above the floor** — but this is because they are **not optimized** (they are local minima under 1-swap, completely isolated). Whether a **dense** B₃ set with E/k⁴ near the floor exists is **open**.

---

## 4. Conclusion

**The attempt to prove γ_{B₃} ≥ 0.4 fails.** The measurements show:

1. Optimized B₃ sets achieve E/k⁴ within 3–6% of the arbitrary-set floor.
2. At X=10, optimized sets get 0.371 < 0.4.
3. As X → ∞, the floor converges to ~0.15, far below 0.4.

**What this means for the prize:** The gap 1.519 → 1 **cannot** be closed by a B₃-specific Fourier bound. The remaining candidates are:
- The structural 2N embedding (factor of 2 in Green's proof)
- The pointwise use of Lemma 16 (factor of 2, tight pointwise but maybe losable in aggregate)
- Entirely new proof techniques

**What could not be done:**
1. A proof that γ_{B₃} = γ_opt (or > γ_opt) — only numerical evidence
2. A proof that dense B₃ sets with small γ exist or don't exist
3. A proof that the 2N embedding factor can be reduced

---

**No improved bound claimed.** The gap remains open.

# B₃-Specific Fourier Bound — Proof Attempt and Failure Analysis

**Goal:** Prove a **B₃-specific lower bound** on the Fourier energy E(X) that is strictly larger than Green's universal 1/7, thereby improving the constant in Theorem 17.

**Status:** ATTEMPTED — No proof found. The measurement (§17 of notes) shows B₃ achieves arbitrary-set floors within 3–6%, suggesting no advantage. This file documents the proof attempt and where it breaks.

---

## 1. Setup

Let A ⊆ [1,N] be a B₃ set, |A| = k. Embed in ℤ_{2N+v}. Define f = NA/|A| (normalized characteristic function). Theorem 12 gives:

$$E(X) = \sum_{0<|r|\le X} |\hat f(r)|^4 \ge \gamma(p) N^4 (1 - C(\cdots))$$

with γ(p) = 1/7 for Green's test function. The question: can we prove γ_{B₃} > 1/7 for all B₃ sets?

**Equivalent:** Prove that for any B₃ set, the probability measure μ on [0, θ_max] induced by the Fourier coefficients has:

$$\sum_{r=1}^X 2|m_r(\mu)|^4 \ge \gamma_{B₃} > 1/7$$

for some γ_{B₃}, uniformly over B₃ sets.

---

## 2. Attempt 1: B₃ Constraint Implies Non-Uniform Fourier Phase

**Idea:** The B₃ condition imposes that triple sums are distinct, which might force the Fourier coefficients Â(r) to have a **specific phase pattern** that prevents the arbitrary-set optimum (where mass is concentrated at r=1 and r=3).

**Analysis:** For an arbitrary set, the optimal μ* has |m₁| ≈ 0.63, |m₂| ≈ 0.08, |m₃| ≈ 0.39 — mass at r=1 and r=3, suppressed at r=2. For B₃ sets, the annealed spectra (§17c) show |Â(1)|/|A| ≈ 0.62–0.64, |Â(2)|/|A| ≈ 0.05–0.10, |Â(3)|/|A| ≈ 0.38–0.42 — **matching μ* almost exactly**.

**Conclusion:** The B₃ condition does **not** prevent the arbitrary-set optimum. The phases and magnitudes are essentially the same. No improvement.

---

## 3. Attempt 2: Dense Regime Rigidity

**Idea:** At density k³/N ~ c > 0, B₃ sets are **rigid** (1-swap isolated, §17j). Perhaps this rigidity forces the Fourier energy to be **higher** than the arbitrary-set floor.

**Analysis:** The Bose–Chowla family at density (q=31,37,47) has E₂₀/|A|⁴ ≈ 0.55–0.66, while the arbitrary-set floor at the same parameters is ≈ 0.38–0.40. So at density, B₃ sets sit **~30% above** the floor.

**But:** This excess might be **local** (the BC family is a local minimum under swaps) rather than **global**. The exhaustive 1-swap and 2-swap isolation (§17j,k) shows BC sets are local minima, but doesn't prove no dense B₃ set with lower energy exists.

**Open question:** Does there exist a dense B₃ set with E₂₀/|A|⁴ < 0.40 (near the arbitrary floor)?

**Status:** Unresolved. The annealer cannot reach density (greedy starts fail at k³/N ~ 1). No proof either way.

---

## 4. Attempt 3: Use B₃ Structure to Bound Fourier Phases

**Idea:** For a B₃ set, the Fourier coefficient at r=1 satisfies:

$$\hat A(1) = \sum_{a \in A} \omega^a$$

where ω = e^{2πi/(2N+v)}. The B₃ condition constrains the **pairwise differences** of A, which might constrain the **phase distribution** of Â(1).

**Analysis:** The B₃ condition says: for any (a,b,c) ≠ (a',b',c') up to permutation, a+b+c ≠ a'+b'+c'. This is a **linear condition** on triples. In Fourier space, this translates to constraints on **products** of Â(r) at multiple frequencies, not on individual Â(r).

Specifically, the B₃ condition implies:

$$\sum_{r} \hat A(r)^3 \overline{\hat A(r)}^3 \le \text{constant}$$

but this is the **energy** E(0), which is already bounded by Lemma 16 and Theorem 13.

**Conclusion:** The B₃ condition constrains the **energy** (which Green already uses), not the **distribution** of energy across frequencies. No new constraint on γ.

---

## 5. Attempt 4: Algebraic Approach (Working in F_p)

**Idea:** Reduce mod a prime p ≈ N and use the fact that B₃ sets in F_p have special properties (e.g., the set of triple sums has size exactly C(k+2,3), which must be ≤ p).

**Analysis:** If p ≈ N and |A| ≈ N^{1/3}, then C(|A|+2,3) ≈ N, so the triple sums **nearly cover** F_p. This is a **near-perfect difference set** condition.

**Potential:** Near-perfect difference sets have strong algebraic constraints (e.g., Singer difference sets, (q,q+1,1)-designs). If A were a (near-)perfect difference set in F_p, then its Fourier transform would be **flat** (all non-zero Fourier coefficients have equal magnitude), giving E(X)/|A|⁴ ≈ (p-1)/p² ≈ 1/p ≈ 1/N → 0. But this would give γ = 0, **worse** than 1/7.

**Wait:** A flat Fourier transform would make E(X) **small**, not large. Theorem 12 needs E(X) **large** to get a good bound. So a perfect difference set would actually **weaken** the bound, not improve it. This direction is a dead end.

---

## 6. Summary of Failure

| Attempt | Result | Reason |
|---------|--------|--------|
| 1. Non-uniform phase | Fails | B₃ phases match arbitrary optimum |
| 2. Dense rigidity | Partial | BC sets are local minima, but no global proof |
| 3. Phase constraints | Fails | B₃ constrains energy, not distribution |
| 4. Algebraic (F_p) | Dead end | Flat Fourier would weaken bound |

**Conclusion:** No B₃-specific Fourier bound improvement is found. The measurement (§17 of notes) supports this: B₃ achieves arbitrary-set floors within 3–6%.

---

## 7. What Could Be Tried Next

1. **Prove dense rigidity is global:** Show that any dense B₃ set must have E(X)/|A|⁴ ≥ 0.5 (or similar). This would require new combinatorial techniques beyond swap analysis.

2. **Non-Fourier methods:** Sum-product bounds, additive combinatorics, or algebraic methods might bypass the Fourier template entirely.

3. **Computational search for dense low-energy sets:** If such sets exist, they'd show the Fourier approach has room. If not, they'd suggest a proof of rigidity.

**Status:** All open. No improved bound claimed.

---

**Files:**
- `swarm/bounties/theory/green2001-notes.md` — full reconstruction + §17 measurements
- `swarm/bounties/theory/b3_triple_density.md` — direct triple-sum density attempt
- `swarm/bounties/theory/b3_fourier_proof_attempt.md` — this file
# B₃-Specific Triple-Sum Density Bound (Research Direction)

**Goal:** Prove a **direct** bound on the density of triple-sums that applies specifically to B₃ sets, not mediated through Fourier energy.

**Motivation:** Fourier approach (Green 2001, §17 measurements) shows B₃ sets achieve arbitrary-set Fourier floors within 3–6% — no special advantage. But B₃ **may** have structural constraints on **how** the mass in Fourier domain is organised. This direction explores **triple-sum occupancy** as the primitive.

---

## 1. Setup

Let A ⊆ [1, N] be a B₃ set, |A| = k. Let S₃(A) = {a+b+c : a,b,c ∈ A, a ≤ b ≤ c} be the **multiset** of triple-sums (repetitions allowed).

**Fact 1 (B₃ condition):** All sums in S₃(A) are distinct up to trivial coincidences (permutation of a,b,c). There are exactly C(k+2, 3) = k(k+1)(k+2)/6 distinct multisets {a,b,c}.

**Fact 2 (Range):** S₃(A) ⊆ [3, 3N]. The range has 3N−2 ≈ 3N integers.

**Question:** Can we use the fact that S₃(A) has **exactly C(k+2,3) distinct elements** in a range of size ~3N to bound k?

---

## 2. Naive Counting Argument

If sums were placed uniformly in [3, 3N], we'd need:
$$C(k+2,3) ≤ 3N$$
$$\frac{k(k+1)(k+2)}{6} ≤ 3N$$
$$k(k+1)(k+2) ≤ 18N$$

For large k, k³ ≤ 18N, so k ≤ (18N)^{1/3} ≈ 2.62 N^{1/3}.

**Problem:** This is **worse** than Green's 1.519 N^{1/3}. The uniform placement assumption is too pessimistic.

---

## 3. Pigeonhole Argument with Density Constraint

**Key idea:** Sums in S₃(A) cannot be placed **arbitrarily** sparsely, because of the **B₃ constraint** that forces a specific structure on which triples collide.

**Remark:** In a B₃ set, two triples (a₁,b₁,c₁) and (a₂,b₂,c₂) have equal sum a₁+b₁+c₁ = a₂+b₂+c₂ **only** if they are identical up to permutation. This means **the sums are injective on multisets**.

**Measure of occupancy:** Define the **occupancy density** at value s ∈ [3,3N] as:
$$\text{occ}(s) := |\{(a,b,c) : a ≤ b ≤ c, a,b,c ∈ A, a+b+c=s\}|$$

By B₃, occ(s) ∈ {0,1} for all s.

**Pigeonhole:** 
$$\sum_{s=3}^{3N} \text{occ}(s) = C(k+2,3)$$
$$\sum_{s=3}^{3N} \text{occ}(s)^2 = C(k+2,3) \quad \text{(since occ(s) ∈ \{0,1\})}$$

By Cauchy-Schwarz:
$$\left(\sum \text{occ}(s)\right)^2 ≤ (3N) \sum \text{occ}(s)^2$$
$$C(k+2,3)^2 ≤ 3N \cdot C(k+2,3)$$
$$C(k+2,3) ≤ 3N$$

**Same bound as naive case.** This doesn't help.

---

## 4. Refined Argument: Sumset Constraints

**Insight:** The sums {a+b+c} are not arbitrary — they come from **three consecutive elements** of a triple-sumset structure. We can use **sumset size bounds** (e.g., Freiman-Ruzsa).

**Freiman-Ruzsa (additive combinatorics):** If A is a finite set, then:
$$|A + A + A| ≥ 3|A| - 3$$
(equality iff A is an arithmetic progression)

For a B₃ set, the sums A+A+A have **extra rigidity** (each sum appears at most once), so possibly tighter constraints apply.

**Attempt 1:** If we could prove a **B₃-specific sumset bound** like:
$$|S₃(A)| ≥ c |A|^3 \quad \text{for some } c > 1$$

then since |S₃(A)| ≤ 3N, we'd get:
$$c |A|^3 ≤ 3N \implies |A| ≤ (3N/c)^{1/3}$$

**Problem:** Freiman-Ruzsa gives |A+A+A| ≥ 3|A| − 3, which for our case means only linear growth in k, not cubic. This bound is **worse** than what we need.

---

## 5. Structural Constraint: Modular Argument

**Idea:** Work modulo a carefully chosen prime p, where the B₃ structure induces constraints on the **residue classes** of sums.

**Setup:** Choose prime p ~ N^α for some α ∈ (0,1). Let A ⊆ Z_p be A's residues mod p.

**Observation:** If (a₁,b₁,c₁) ≡ (a₂,b₂,c₂) (mod p) and a₁+b₁+c₁ ≡ a₂+b₂+c₂ (mod p), then... [this doesn't immediately constrain A, since the mod p structure is weaker than the B₃ structure mod 3N]

**Status:** This line needs more work. Modular arguments typically require the set A to be **dense** mod p (i.e., |A| ≥ p^δ for some δ > 0), which isn't true here (|A| ~ N^{1/3} but p ~ N).

---

## 6. Direct Fourier Bound on Triple Sums (Revisited)

**Back to Fourier:** Even if the **Fourier energy** (Theorem 12) doesn't give a B₃-specific advantage, perhaps there's a **direct Fourier bound on triple-sum correlations** that does.

**Define:** Let T(x) := |(A*A*A)(x)| = |{(a,b,c) : a+b+c ≡ x (mod 2N+v)}|.

By B₃, T(x) is not exactly 1, but bounded by Green's Lemma 16: T(x) ≤ 2(1 + |A|(A*A)(x)).

**Question:** Can we prove a **B₃-specific bound** on ∑_x T(x)^4 (the energy of triple-sums) that's tighter than the arbitrary-set bound?

**Obstacle (from notes):** The energy E(X) = ∑_{0 < |r| ≤ X} |ĥ(r)|^4 for h = A*A*A is bounded below by Theorem 12 with γ(p) ≥ 1/7. But this bound is **universal** (holds for any characteristic function f on a range of size ~N). B₃ sets achieve this universal bound within 3–6% at finite parameters, suggesting **no intrinsic advantage**.

---

## 7. Summary: What We Found

1. **Naive counting:** Leads to k ≤ 2.62 N^{1/3}, **worse** than Green.
2. **Pigeonhole with occupancy:** Recovers naive bound, no improvement.
3. **Freiman-Ruzsa sumset bounds:** Give only linear growth in |A|, **much worse** than cubic.
4. **Modular arguments:** Require density assumptions not met for sparse A.
5. **Direct Fourier on triple-sums:** Theory lane §17 measurements show B₃ achieves arbitrary-set floor within 3–6%, **no special advantage**.

**Conclusion:** A **direct triple-sum density argument** does not yield an improved bound over Green. The gap 1.519→1 does **not** lie in a B₃-specific triple-sum property.

---

## 8. Research Questions Left Open

1. Can we **prove** (not just measure) that any B₃ set achieves arbitrary-set Fourier floors within O(ε) for any ε > 0?
2. At **asymptotic density** (k³/N → c > 0), does there exist a B₃ set with Fourier energy arbitrarily close to γ_opt?
3. What is the **minimal-rigidity structure** that forces a B₃ set at density? (Notes §17j show BC sets are 1-swap isolated; is this universal?)

**Status:** These are **open**.

---

**Next direction:** Investigate whether the gap 1.519→1 requires **fundamentally different machinery** (not Fourier or sumset bounds), such as:
- Algebraic methods (working in F_q or polynomial rings)
- Probabilistic constructions (showing a random sparse set beats 1.519 with positive probability)
- Computational search for explicit extremal sets (bounty lane)


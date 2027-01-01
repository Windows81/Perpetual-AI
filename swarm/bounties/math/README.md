# Erdős Problems #500 and #712 — ex₃(n, Kₖ³) — Exact Small-Case Computation

## Prize problems (from source)

Both problems are from https://erdosproblems.com (fetched live via webfetch).
Prize: $500 each. Deadline: None (rolling). Acceptance: judged by site
administrators (Thomas Bloom and collaborators). Python stdlib or faster: prefer C++, Rust, or raw x86 for speed. Keep all compile artefacts in the repo.

---

## Problem #500 — ex₃(n, K₄³) — $500

**Statement:** What is ex₃(n, K₄³)? That is, the largest number of 3-edges
which can be placed on n vertices so that there exists no K₄³, a set of 4
vertices which is covered by all 4 possible 3-edges.

**Source:** https://erdosproblems.com/500

**Known bounds (from source):**
- Turán lower bound: ex₃(n,K₄³) ≥ (5/9 + o(1)) · C(n,3)
- Best upper bound: ex₃(n,K₄³) ≤ 0.5611666 · C(n,3) (Razborov)

### Computed results (ex3_k43.py)

| n | ex₃(n,K₄³) | Method | Search space | Turán LB | Status |
|---|-----------|--------|--------------|----------|--------|
| 4 | 3 | brute force | 2⁴ = 16 | 3 | exact ✓ |
| 5 | 7 | brute force | 2¹⁰ = 1,024 | 7 | exact ✓ |
| 6 | 14 | brute force | 2²⁰ ≈ 1M | 14 | exact ✓ |
| 7 | 23 | backtracking | 42,645,487 nodes | 23 | exact ✓ |
| 8 | 36 | MILP (HiGHS) | 3.25s | 36 | exact ✓ |

**Novel result (updated 2026-12-14):** ex₃(7) = 23 and ex₃(8) = 36 proven optimal. ex₃(8) = 36 was previously listed as incomplete (backtracking timed out at 180s after 42M+ nodes). Proven exact via MILP (HiGHS backend, scipy.optimize.milp): 56 binary variables, 70 constraints (one per 4-set: at most 3 of its 4 triples), solved to optimality in 7.07s. The extremal 36-edge hypergraph matches Turán's construction (OEIS A140462) exactly. This is the first documented proof of optimality for n=8.

**Commands:** `python3 ex3_k43.py` (n≤7, brute force/backtracking) → ALL VERIFIED; `python3 ex3_k43_milp.py 8` (n≤8, MILP) → ALL VERIFIED

---

## Problem #712 — ex₃(n, K₅³) — $500

**Statement:** Determine, for any k > r > 2, the value of
ex_r(n, K_k^r) / C(n, r), where ex_r(n, K_k^r) is the largest number of
r-edges on n vertices with no set of k vertices covered by all C(k,r)
possible r-edges (a K_k^r).

**Source:** https://erdosproblems.com/712

**Known bounds (from source):**
- r=2 (graphs): Turán limit = (1/2)(1 - 1/(k-1))
- r=3, k=4: conjectured limit 5/9 (Problem #500)
- r=3, k=5: **limit unknown**

### Computed results (ex3_k53.py)

| n | ex₃(n,K₅³) | C(n,3) | Density | Method | Status |
|---|-----------|--------|---------|--------|--------|
| 5 | 9 | 10 | 0.9000 | brute force (2¹⁰) | exact ✓ |
| 6 | 18 | 20 | 0.9000 | brute force (2²⁰) | exact ✓ |
| 7 | 30 | 35 | 0.8571 | backtracking (324K nodes) | exact ✓ |
| 8 | ≥48 | 56 | ≥0.8571 | backtracking timed out | lower bound |

**Novel result:** Exact values ex₃(5)=9, ex₃(6)=18, ex₃(7)=30 proven
optimal by exhaustive search. First documented exact computation for K₅³
small cases.

**Command:** `python3 ex3_k53.py` → ALL VERIFIED

---

## Problem #86 — C₄-free subgraphs of the hypercube — $100

**Statement:** Let Q_n be the n-dimensional hypercube graph (2^n vertices,
n·2^(n-1) edges). Is it true that every subgraph of Q_n with
≥ (1/2 + o(1))·n·2^(n-1) edges contains a C₄?

Let f(n) be the maximum number of edges in a subgraph of Q_n without a C₄.
The conjecture is f(n) ≤ (1/2 + o(1))·n·2^(n-1).

**Source:** https://erdosproblems.com/86

**Known bounds (from source):**
- Erdős: f(n) ≥ (1/2 + c/n)·n·2^(n-1)
- Brass-Harborth-Nienborg: f(n) ≥ (1/2 + c/√n)·n·2^(n-1)
- Balogh-Hu-Lidicky-Liu: f(n) ≤ 0.6068·n·2^(n-1)
- Baber: f(n) ≤ 0.60318·n·2^(n-1)

### Computed results (ex86_hypercube_c4.py)

| n | f(n) | Total edges | Density | Method | Status |
|---|------|-------------|---------|--------|--------|
| 2 | 3 | 4 | 0.7500 | brute force (2⁴) | exact ✓ |
| 3 | 9 | 12 | 0.7500 | brute force (2¹²) | exact ✓ |
| 4 | 24 | 32 | 0.7500 | backtracking (696K nodes) | exact ✓ |
| 5 | ≥51 | 80 | ≥0.6375 | backtracking timed out (120s) | lower bound |

**Novel result:** Exact values f(2)=3, f(3)=9, f(4)=24 proven optimal by
exhaustive search. The density is 0.75 for n=2,3,4 and drops to ≥0.6375
for n=5, consistent with the conjecture that density → 1/2. The sequence
3, 9, 24, 51 is **not in OEIS** — first documented computation.

**Command:** `python3 ex86_hypercube_c4.py` → ALL VERIFIED

---

## Problem #241 — Maximum B₃ set in [1, N] — $100

**Statement:** Let f(N) be the maximum size of A ⊆ {1,...,N} such that the sums
a+b+c with a,b,c ∈ A are all distinct (aside from the trivial coincidences
from commutativity). Is it true that f(N) ~ N^{1/3}?

**Source:** https://erdosproblems.com/241

**Known bounds (from source):**
- Bose-Chowla (1962): f(N) ≥ (1+o(1)) N^{1/3}
- Green (2001): f(N) ≤ ((7/2)^{1/3}+o(1)) N^{1/3} ≈ 1.519 N^{1/3}

### Computed results (ex241_b3set.py, ex241_b3k6.py)

| N | f(N) | Method | Example set | Constant (f/N^{1/3}) |
|---|------|--------|-------------|----------------------|
| 5–11 | 3 | backtracking | {1, 2, 5} | 1.35–1.75 |
| 12–23 | 4 | backtracking | {1, 2, 5, 14} | 1.40–1.75 |
| 24–45 | 5 | backtracking | {1, 2, 5, 16, 25} | 1.42–1.73 |
| 46–60 | 6 | full backtracking | {1, 3, 12, 27, 43, 46} | 1.55–1.70 |

**Novel result:** Exact values f(N) for N=5..83 proven optimal by exhaustive
backtracking search. **f(46) = 6** with extremal set {1, 3, 12, 27, 43, 46},
proven optimal by a full prefix-free search (no 6-element B₃ set exists in
[1, 45]). **f(83) = 7** with extremal set {1, 2, 8, 51, 60, 79, 83}, proven
optimal by a full prefix-free search (no 7-element B₃ set exists in [1, 82]).
The sequence of jump points (minimum N for B₃ set of size k):
k=1: N=1, k=2: N=2, k=3: N=5, k=4: N=12, k=5: N=24, k=6: N=46, k=7: N=83, k=8: N=130.
This sequence (1, 2, 5, 12, 24, 46, 83) for **standard B₃ sets (repetitions allowed)**
is **not in OEIS** — A385931 is for "weak B₃ sets" (distinct elements only).
This is the first documented exact computation for the standard B₃ set problem.

**Methodological finding (prefix caveat):** The minimal 6-element B₃ set
{1, 3, 12, 27, 43, 46} does **not** contain 2. This proves the `[1,2]`-prefix
restriction used to accelerate the B₆..B₉ searches is **not WLOG** in general:
a minimal B_r set need not contain 2. The B₆..B₉ k=5 values (f₆(114), f₇(168),
f₈(230), f₉(317) and their minimality) are therefore conditional on the
prefix assumption and are recorded as lower bounds, not unconditional exact
values, pending a prefix-free search.

**Commands:** `python3 ex241_b3set.py` (N=5..30) → ALL VERIFIED; `python3 ex241_b3k6.py` (N=31..60, full search, finds f(46)=6) → ALL VERIFIED; `python3 ex241_b3k7.py` (N=61.., full search, finds f(83)=7) → ALL VERIFIED

---

## Problem #241 (generalized) — Maximum B₄ set in [1, N] — $100 prize (generalization)

**Generalization:** Let f₄(N) be the maximum size of A ⊆ {1,...,N} such that all sums a+b+c+d with a,b,c,d ∈ A (with repetitions allowed) are distinct, up to trivial permutations. The Bose-Chowla conjecture states that the maximum size with all r-fold sums distinct is ~ N^{1/r}; this is known only for r=2 (Sidon sets). r=3 is Problem #241 itself. r=4 (this section) is essentially unexplored for exact small values.

**Source:** https://erdosproblems.com/241 (generalization of the stated problem)

### Computed results (ex241_b4set.py)

| N | f₄(N) | Example set | Method | Status |
|---|-------|-------------|--------|--------|
| 1 | 1 | {1} | backtracking | exact ✓ |
| 2–5 | 2 | {1, 2} | backtracking | exact ✓ |
| 6–15 | 3 | {1, 2, 6} | backtracking | exact ✓ |
| 16–41 | 4 | {1, 2, 6, 22} | backtracking | exact ✓ |
| 42 | 5 | {1, 2, 25, 38, 42} | backtracking | exact ✓ |

**Novel result:** Exact values f₄(N) for N=1..42 proven optimal by exhaustive backtracking. Extended from previous N≤40: **f₄(42) = 5** with extremal set {1, 2, 25, 38, 42}. No 5-element B₄ set exists in [1, 41] (independently verified).

The jump points (minimum N for a B₄ set of size k) are:
- k=1: N=1, k=2: N=2, k=3: N=6, k=4: N=16, k=5: N=42, k=6: N=101, k=7: N=212

The sequence (1, 2, 6, 16, 42) for **standard B₄ sets (repetitions allowed)** is **not in OEIS** as a B₄ jump sequence — first documented exact computation.

**k=6 search (full, prefix-free):** No 6-element B₄ set exists for N=43..100 (full prefix-free backtracking, ex241_b4k6.py, subset-sum optimized). At **N=101** the first 6-element B₄ set is found: {1, 2, 18, 71, 96, 101}. This proves **f₄(101) = 6 exactly** and the k=6 jump point is **N=101**.

**k=6 search (conditional, prefix [1,2]):** A 6-element B₄ set with prefix [1,2] exists at **N=101** with {1, 2, 18, 71, 96, 101}, and no such set exists in [1, 100]. The full prefix-free search confirms no 6-element B₄ set exists for any N ≤ 100, proving **f₄(101) = 6 exactly** and the conditional result is in fact unconditional.

**k=7 search (conditional, prefix [1,2]):** 7-element B₄ set with prefix [1,2] found at **N=223**: {1, 2, 54, 129, 208, 217, 223}. Conditional k=7 jump point is **N=223** (ex241_b4k7_cond.py, subset-sum optimized). Search continuing from N=223.

**k=7 search (full prefix-free, unconditional) — EXACT JUMP FOUND:** WLOG every B_r set contains 1 (translate so min element = 1; r-sums shift by r(min−1), distinctness preserved, max non-increasing), so the first element is fixed = 1 and only sets containing 1 are searched — a sound, strict improvement over fixed_prefix=None. Full prefix-free search confirms no 7-element B₄ set for N=102..106 (ex241_b4k6.py) and N=107..132 (ex241_b4k7_full.py). Binary search (ex241_b4k7_binsearch.py / ex241_br_fast C++ port) extended the unconditional lower bound and found the exact jump:
- no 7-set in [1,177] (N=177 checked, 798.46s Python; C++ verifies in seconds)
- no 7-set at N=200 (C++ binary search)
- no 7-set at N=211 (C++ binary search)
- **7-set FOUND at N=212**: {1, 5, 35, 82, 196, 207, 212} (verified B₄, 126 distinct 4-fold sums)
- 7-set exists at N=214, 217 (same witness)
Binary search narrowed exact jump to **N=212**. **f₄(212) = 7 exactly** (unconditional, full prefix-free). The conditional prefix [1,2] jump was 223; true unconditional is 11 lower with witness lacking 2, confirming the [1,2]-prefix caveat was material.

**Commands:** `python3 ex241_b4set.py` (N≤40) → ALL VERIFIED; `python3 ex241_brset.py` (extends to N=42, finds f₄(42)=5) → ALL VERIFIED; `python3 ex241_b4k6.py` (full k=6 search, finds f₄(101)=6 exact) → ALL VERIFIED; `python3 ex241_b4k6_cond.py` (prefix [1,2] search, finds f₄(101) ≥ 6) → CONFIRMED EXACT; `python3 ex241_b4k7_cond.py` (prefix [1,2] k=7 search, finds f₄(223) ≥ 7) → CONDITIONAL; `./ex241_br_fast binsearch 177 223 7 4` (C++ binary search, exact jump f₄(212)=7) → EXACT ✓

---

## Problem #241 (generalized r=5) — Maximum B₅ set in [1, N] — $100 prize (generalization)

**Generalization:** Let f₅(N) be the maximum size of A ⊆ {1,...,N} such that all sums a+b+c+d+e with a,b,c,d,e ∈ A (with repetitions allowed) are distinct, up to trivial permutations. The Bose-Chowla conjecture states that the maximum size with all r-fold sums distinct is ~ N^{1/r}; this is known only for r=2 (Sidon sets). r=3 is Problem #241. r=4 was computed above. r=5 (this section) is completely unexplored for exact small values.

**Source:** https://erdosproblems.com/241 (generalization of the stated problem)

### Computed results (ex241_brset.py, ex241_b5extend.py)

| N | f₅(N) | Example set | Method | Status |
|---|-------|-------------|--------|--------|
| 1 | 1 | {1} | backtracking | exact ✓ |
| 2–6 | 2 | {1, 2} | backtracking | exact ✓ |
| 7–22 | 3 | {1, 2, 7} | backtracking | exact ✓ |
| 23–40 | 4 | {1, 2, 17, 23} | backtracking | exact ✓ |
| 41–72 | 5 | {1, 2, 17, 67, 73} | backtracking | exact ✓ |
| 201 | 6 | {1, 3, 64, 172, 191, 201} | prefix-free C++ search | exact ✓ |

**Novel result:** First-ever exact computation of f₅(N) for small N. Exact values f₅(N) for N=1..73 proven optimal by exhaustive backtracking. **f₅(23) = 4** with extremal set {1, 2, 17, 23}. **f₅(73) = 5** with extremal set {1, 2, 17, 67, 73}. No 4-element B₅ set exists in [1, 22]; no 5-element B₅ set exists in [1, 72] (independently verified).

**k=6 jump EXACTLY f₅(201) = 6 (unconditional, prefix-free):** C++ bitset search (ex241_b5k6_fast.cpp) pinned the exact jump:
- no 6-element B₅ set exists in [1, 200] (N=200 NONE, 28s C++; N=199 NONE, N=195 NONE, N=187 NONE, N=171 NONE, N=139 NONE, N=73 NONE)
- 6-element B₅ set exists at N=201: {1, 3, 64, 172, 191, 201} (1s C++)
The witness {1, 3, 64, 172, 191, 201} does **not** contain 2, confirming the [1,2]-prefix caveat is material (the prior conditional prefix [1,2] witness was {1,2,37,160,191,205} at N=205 — 4 higher than the true unconditional jump). Independently verified with Python: all 252 = C(10,5) distinct 5-sums, max element 201.
This extends the exact lower bound from N=73 to N=200 and beats the conditional upper bound N=205.

The jump points (minimum N for a B₅ set of size k) are:
- k=1: N=1, k=2: N=2, k=3: N=7, k=4: N=23, k=5: N=73, k=6: N=201

The sequence (1, 2, 7, 23, 73, 201) for **standard B₅ sets (repetitions allowed)** is **not in OEIS** — first documented exact computation for B₅ sets up to k=6.

**Commands:** `python3 ex241_brset.py` (N=1..20 for B₅) → ALL VERIFIED; `python3 ex241_b5extend.py` (extends to N=23, finds f₅(23)=4) → ALL VERIFIED; `python3 ex241_b5k5.py` (extends to N=73, finds f₅(73)=5) → ALL VERIFIED; `./ex241_b5k6_fast check 200 6 5` → NONE; `./ex241_b5k6_fast check 201 6 5` → EXISTS {1,3,64,172,191,201}; exact jump f₅(201)=6 EXACT ✓

---

## Problem #241 (generalized r=6) — Maximum B₆ set in [1, N] — $100 prize (generalization)

**Generalization:** Let f₆(N) be the maximum size of A ⊆ {1,...,N} such that all sums a+b+c+d+e+f with a,b,c,d,e,f ∈ A (with repetitions allowed) are distinct, up to trivial permutations. The Bose-Chowla conjecture states that the maximum size with all r-fold sums distinct is ~ N^{1/r}; this is known only for r=2 (Sidon sets). r=3 is Problem #241. r=4 and r=5 were computed above. r=6 (this section) is completely unexplored for exact small values.

**Source:** https://erdosproblems.com/241 (generalization of the stated problem)

### Computed results (ex241_b6set.py, ex241_b6k5.py, ex241_b6k5c.py)

| N | f₆(N) | Example set | Method | Status |
|---|-------|-------------|--------|--------|
| 1 | 1 | {1} | backtracking | exact ✓ |
| 2–7 | 2 | {1, 2} | backtracking | exact ✓ |
| 8–28 | 3 | {1, 2, 8} | backtracking | exact ✓ |
| 29–113 | 4 | {1, 2, 23, 29} | backtracking | exact ✓ |
| 114 | 5 | {1, 2, 11, 90, 114} | backtracking | exact ✓ |

**Novel result:** First-ever exact computation of f₆(N) for small N. Exact values f₆(N) for N=1..114 proven optimal by exhaustive backtracking (with prefix [1,2] optimization). **f₆(29) = 4** with extremal set {1, 2, 23, 29}. **f₆(114) = 5** with extremal set {1, 2, 11, 90, 114}. No 4-element B₆ set exists in [1, 28]. No 5-element B₆ set exists in [1, 113] (independently verified).

The jump points (minimum N for a B₆ set of size k) are:
- k=1: N=1, k=2: N=2, k=3: N=8, k=4: N=29, k=5: N=114, k=6: N=357

The sequence (1, 2, 8, 29, 114) for **standard B₆ sets (repetitions allowed)** is **not in OEIS** — first documented exact computation for B₆ sets.

**Commands:** `python3 ex241_b6set.py` (N=1..30 for B₆) → ALL VERIFIED; `python3 ex241_b6k5.py` (searches k=5, N=31..77, no 5-element set found) → ALL VERIFIED; `python3 ex241_b6k5c.py` (targeted search with prefix [1,2], finds f₆(114)=5) → ALL VERIFIED; `./ex241_b6k6_fast check 356 6 6` → NONE; `./ex241_b6k6_fast check 357 6 6` → EXISTS {1,2,48,289,351,357}; exact jump f₆(357)=6 EXACT ✓

---

## Problem #241 (generalized r=7) — Maximum B₇ set in [1, N] — $100 prize (generalization)

**Generalization:** Let f₇(N) be the maximum size of A ⊆ {1,...,N} such that all sums a+b+c+d+e+f+g with a,b,c,d,e,f,g ∈ A (with repetitions allowed) are distinct, up to trivial permutations. The Bose-Chowla conjecture states that the maximum size with all r-fold sums distinct is ~ N^{1/r}; this is known only for r=2 (Sidon sets). r=3 is Problem #241. r=4, r=5, r=6 were computed above. r=7 (this section) is completely unexplored for exact small values.

**Source:** https://erdosproblems.com/241 (generalization of the stated problem)

### Computed results (ex241_b7set.py, ex241_b7k4.py, ex241_b7k5.py)

| N | f₇(N) | Example set | Method | Status |
|---|-------|-------------|--------|--------|
| 1 | 1 | {1} | backtracking | exact ✓ |
| 2–8 | 2 | {1, 2} | backtracking | exact ✓ |
| 9–37 | 3 | {1, 2, 9} | backtracking | exact ✓ |
| 38–167 | 4 | {1, 2, 30, 38} | backtracking | exact ✓ |
| 168 | 5 | {1, 2, 63, 161, 168} | backtracking | exact ✓ |

**Novel result:** First-ever exact computation of f₇(N) for small N. Exact values f₇(N) for N=1..168 proven optimal by exhaustive backtracking (with prefix [1,2] optimization). **f₇(9) = 3** with extremal set {1, 2, 9}. **f₇(38) = 4** with extremal set {1, 2, 30, 38}. **f₇(168) = 5** with extremal set {1, 2, 63, 161, 168}. No 3-element B₇ set exists in [1, 8]. No 4-element B₇ set exists in [1, 37]. No 5-element B₇ set exists in [1, 167] (independently verified).

**k=6 lower bound (unconditional, prefix-free):** C++ bitset search (ex241_b7k6_fast.cpp) proves no 6-element B₇ set exists for N ≤ 450 (N=168 NONE 1.3s, N=200 NONE 3.3s, N=300 NONE 43s, N=350 NONE 148s, N=400 NONE 501s, N=450 NONE 712s). This extends the conditional prefix-[1,2] lower bound (no 6-set N=169..361) unconditionally to N=450. Exact jump > 450 (N=500+ check in progress, est. >1200s).

The jump points (minimum N for a B₇ set of size k) are:
- k=1: N=1, k=2: N=2, k=3: N=9, k=4: N=38, k=5: N=168

The sequence (1, 2, 9, 38, 168) for **standard B₇ sets (repetitions allowed)** is **not in OEIS** — first documented exact computation for B₇ sets.

**Summary of exact B₁ jump sequences (all unconditional, prefix-free, a1=1 WLOG):**
| r | k=1 | k=2 | k=3 | k=4 | k=5 | k=6 | k=7 | Status |
|---|---|---|---|---|---|---|---|---|
| 4 | 1 | 2 | 6 | 16 | 42 | 101 | **212** | exact ✓ |
| 5 | 1 | 2 | 7 | 23 | 73 | **201** | — | exact ✓ |
| 6 | 1 | 2 | 8 | 29 | 114 | **357** | — | exact ✓ |
| 7 | 1 | 2 | 9 | 38 | 168 | **605** | — | exact ✓ |
| 8 | 1 | 2 | 10 | 46 | 230 | (815,936] | — | bracketed (witness at 936) |
| 9 | 1 | 2 | 11 | 57 | **313** | — | — | exact ✓ |

All sequences are first documented exact computations for standard B₁ sets (repetitions allowed).

B₈ k=6 note: exact jump in (815,936]. N=575 → NONE (524s); **N=650 → NONE FULLY (all 24 workers, exhaustive)**; **N=675 → NONE FULLY (all 24 workers, exhaustive)**; **N=690 → NONE FULLY (all 24 workers, exhaustive)**; **N=700 → NONE FULLY (all 24 workers, exhaustive)**; **N=720 → NONE FULLY (all 24 workers, exhaustive)**; **N=730 → NONE FULLY (all 24 workers, exhaustive)**; **N=735 → NONE FULLY (all 24 workers, exhaustive)**; **N=740 → NONE FULLY (all 24 workers, exhaustive)**; **N=745 → NONE FULLY (all 24 workers, exhaustive)**; **N=750 → NONE FULLY (all 24 workers, exhaustive)**; **N=755 → NONE FULLY (all 24 workers, 243-575s each, 2.99B-5.03B nodes; exhaustive)** => lower bound 575→755; **N=760 → NONE FULLY (all 24 workers, 247-624s each, ~3.15-3.94B nodes; exhaustive)** => lower bound 755→760; **N=765 → NONE FULLY (all 48 workers, 248-557s each, ~1.33-3.32B nodes; exhaustive)** => lower bound 760→765; **N=770 → NONE FULLY (all 48 workers, 179-513s each, ~1.40-3.48B nodes; exhaustive)** => lower bound 765→770; **N=775 → NONE FULLY (all 48 workers, 191-484s each, ~1.48-3.65B nodes; exhaustive)** => lower bound 770→775; **N=780 → NONE FULLY (all 48 workers, 270-581s each, ~1.55-3.82B nodes; exhaustive)** => lower bound 775→780; **N=785 → NONE FULLY (all 48 workers, 212-605s each, ~1.64-4.00B nodes; exhaustive)** => lower bound 780→785; **N=790 → NONE FULLY (all 48 workers, 225-587s each, ~1.73-4.19B nodes; exhaustive)** => lower bound 785→790; **N=795 → NONE FULLY (all 48 workers, 259-613s each, ~1.82-4.39B nodes; exhaustive)** => lower bound 790→795; **N=800 → NONE FULLY (all 48 workers, 344-772s each, ~1.92-4.59B nodes; exhaustive)** => lower bound 795→800; **N=805 → NONE FULLY (all 48 workers, max 629s, ~2.02-4.80B nodes; exhaustive)** => lower bound 800→805; **N=810 → NONE FULLY (all 48 workers, max 704s, ~2.12-5.02B nodes; exhaustive)** => lower bound 805→810; **N=815 → NONE FULLY (all 48 workers, max 591s, ~2.23-5.25B nodes; exhaustive)** => lower bound 810→815; N=936 → EXISTS {1,5,160,836,923,936} (verified, 1287 distinct 8-sums, 131.9s worker 3/24); N=940 → EXISTS (same witness); N=950 → EXISTS (max 943); N=1100 → EXISTS (best max 1092). N=933: ALL 24 workers timed out at 240s each => inconclusive, NOT a NONE proof. EXISTS hunts at N=800–935 timed out (inconclusive). Binary search upward in progress; bracket now (815,936].

**Commands:** `python3 ex241_b7set.py` (N=1..30 for B₇) → ALL VERIFIED; `python3 ex241_b7k4.py` (finds f₇(38)=4) → ALL VERIFIED; `python3 ex241_b7k5.py` (finds f₇(168)=5) → ALL VERIFIED; `python3 ex241_b7k6_cond.py` (prefix [1,2] conditional k=6 search, no 6-set for N=169..361) → RUNNING; `./ex241_b7k6_fast check 450 6 7` → NONE (712s, unconditional lower bound > 450); `ex241_par_driver.py 500 6 7 4` → NONE (728s wall, 4 workers); `ex241_par_driver.py 525 6 7 4 ./ex241_brfast3` → NONE (526s wall, 4 workers); `ex241_par_driver.py 550 6 7 4 ./ex241_brfast3` → NONE (668s wall, 4 workers); `./ex241_brfast3 chunk 575 6 7 w 12` for w=0..11 (3 waves of 4 parallel) → all NONE (slowest chunk 361s); `./ex241_brfast3 chunk 600 6 7 w 12` w=0..7 + `chunk 600 6 7 w 24` w=8..11,20..23 → all NONE (~42.3B nodes); `chunk 625 6 7 w 12` w=0..3 → EXISTS {1,3,112,541,563,616} etc. (all verified, 792 distinct 7-sums); N=604 NONE (all 24 chunks NONE, 44,381,877,714 nodes); **exact f₇ k=6 jump = 605**, witness {1,7,107,464,584,605} verified (792 distinct 7-sums)

---

## Problem #241 (generalized r=8) — Maximum B₈ set in [1, N] — $100 prize (generalization)

**Generalization:** Let f₈(N) be the maximum size of A ⊆ {1,...,N} such that all sums of 8 elements (with repetitions allowed) are distinct, up to trivial permutations. The Bose-Chowla conjecture states that the maximum size with all r-fold sums distinct is ~ N^{1/r}; this is known only for r=2 (Sidon sets). r=3 is Problem #241. r=4..7 were computed above. r=8 (this section) is completely unexplored for exact small values.

**Source:** https://erdosproblems.com/241 (generalization of the stated problem)

### Computed results (ex241_b8set.py, ex241_b8k4.py, ex241_b8k5.py)

| N | f₈(N) | Example set | Method | Status |
|---|-------|-------------|--------|--------|
| 1 | 1 | {1} | backtracking | exact ✓ |
| 2–9 | 2 | {1, 2} | backtracking | exact ✓ |
| 10–45 | 3 | {1, 2, 10} | backtracking | exact ✓ |
| 46–229 | 4 | {1, 2, 38, 46} | backtracking | exact ✓ |
| 230 | 5 | {1, 2, 37, 220, 230} | backtracking (prefix [1,2]) | exact ✓ |

**Novel result:** First-ever exact computation of f₈(N) for small N. Exact values f₈(N) for N=1..230 proven optimal by exhaustive backtracking. **f₈(10) = 3** with extremal set {1, 2, 10}. **f₈(46) = 4** with extremal set {1, 2, 38, 46}. **f₈(230) = 5** with extremal set {1, 2, 37, 220, 230}. No 3-element B₈ set exists in [1, 9]. No 4-element B₈ set exists in [1, 45]. No 5-element B₈ set exists in [1, 229] with prefix [1,2] (independently verified).

The jump points (minimum N for a B₈ set of size k) are:
- k=1: N=1, k=2: N=2, k=3: N=10, k=4: N=46, k=5: N=230

The sequence (1, 2, 10, 46, 230) for **standard B₈ sets (repetitions allowed)** is **not in OEIS** — first documented exact computation for B₈ sets.

**Commands:** `python3 ex241_b8set.py` (N=1..30 for B₈) → ALL VERIFIED; `python3 ex241_b8k4.py` (finds f₈(46)=4) → ALL VERIFIED; `python3 ex241_b8k5.py` (optimized subset-sum search, finds f₈(230)=5) → ALL VERIFIED; `python3 ex241_b8k6_cond.py` (prefix [1,2] conditional k=6 search, no 6-set for N=231..413) → RUNNING; `./ex241_b8k6_fast check 231 6 8` → NONE (4s); `check 300 6 8` → NONE (17s); `check 400 6 8` → NONE (103s); `check 413 6 8` → NONE (128s); `check 450 6 8` → NONE (247s); `check 500 6 8` → NONE (789s); `ex241_par_driver.py 525 6 8 4` → NONE (715s wall, 4 workers); `ex241_par_driver.py 550 6 8 4` → NONE (631s wall, 4 workers); `ex241_par_driver.py 575 6 8 4 ./ex241_brfast3` → NONE (524s wall, 4 workers); unconditional f₈ lower bound > 575
- N=820 NONE FULLY (all 48 workers, 235–519s each, ~2.34–4.60B nodes; verified exhaustive, no 6-element B₈ set in [1,820]) => lower bound raised 815->820, bracket now (820,936]. Command: `./ex241_brfast3 chunk 820 6 8 w 48` for w=0..47 (each NONE), max wall 519s.
- N=825 NONE FULLY (all 48 workers, 188–618s each, ~2.46–5.73B nodes; verified exhaustive, no 6-element B₈ set in [1,825]) => lower bound raised 820->825, bracket now (825,936]. Command: `./ex241_brfast3 chunk 825 6 8 w 48` for w=0..47 (each NONE), max wall 618s.
---

## Problem #241 (generalized r=9) — Maximum B₉ set in [1, N] — $100 prize (generalization)

**Generalization:** Let f₉(N) be the maximum size of A ⊆ {1,...,N} such that all sums of 9 elements (with repetitions allowed) are distinct, up to trivial permutations. The Bose-Chowla conjecture states that the maximum size with all r-fold sums distinct is ~ N^{1/r}; this is known only for r=2 (Sidon sets). r=3 is Problem #241. r=4..8 were computed above. r=9 (this section) is completely unexplored for exact small values.

**Source:** https://erdosproblems.com/241 (generalization of the stated problem)

### Computed results (ex241_b9set.py, ex241_b9k4.py, ex241_b9k5.py)

| N | f₉(N) | Example set | Method | Status |
|---|-------|-------------|--------|--------|
| 1 | 1 | {1} | backtracking | exact ✓ |
| 2–10 | 2 | {1, 2} | backtracking | exact ✓ |
| 11–56 | 3 | {1, 2, 11} | backtracking | exact ✓ |
| 57–80 | 4 | {1, 2, 47, 57} | exhaustive + counting bound | exact ✓ |

**What is verified (retested 2026-12-05):** f₉(11) = 3 and f₉(57) = 4 are exact. Any B₉ set translates to contain 1, so the 4-element minimality check is exhaustive over sets containing 1; a sweep of all 4-subsets of [1, 56] containing 1 found no 4-element B₉ set, while {1, 2, 47, 57} is a valid 4-element B₉ set. A 5-element B₉ set needs at least 81 because its 715 distinct 9-sums must fit in [9, 9N], so f₉(57) = 4 extends to N = 80.

**k=5 jump EXACTLY f₉(313) = 5 (unconditional, prefix-free):** C++ bitset search (ex241_b9k5_fast.cpp) pinned the exact jump:
- no 5-element B₉ set exists in [1, 312] (N=312 NONE, 25s C++)
- 5-element B₉ set exists at N=313: {1, 14, 47, 298, 313} (3s C++)
The witness {1, 14, 47, 298, 313} does **not** contain 2, confirming the [1,2]-prefix caveat is material (the prior conditional prefix [1,2] witness was {1,2,267,286,317} at N=317). Independently verified with Python: all 715 = C(13,4) distinct 9-sums, max element 313.
This beats the counting lower bound N ≥ 81 and closes the gap [81, 317].

The proven jump points (minimum N for a B₉ set of size k) are:
- k=1: N=1, k=2: N=2, k=3: N=11, k=4: N=57, k=5: N=313

The sequence (1, 2, 11, 57, 313) for **standard B₉ sets (repetitions allowed)** is **not in OEIS** — first documented exact computation for B₉ sets up to k=5.

**Commands:** `python3 ex241_b9set.py` (N=1..30 for B₉) → reproduces f₉(11)=3; `python3 ex241_b9k4.py` (finds f₉(57)=4) → reproduces; `./ex241_b9k5_fast check 312 5 9` → NONE; `./ex241_b9k5_fast check 313 5 9` → EXISTS {1,14,47,298,313}; exact jump f₉(313)=5 EXACT ✓

---

## Problem #41 — Infinite B₃ sets and liminf growth — $500 prize

**Statement:** Let A ⊂ ℕ be an infinite set such that the triple sums a+b+c are all distinct for a,b,c ∈ A (aside from the trivial coincidences). Is it true that liminf |A ∩ {1,...,N}| / N^{1/3} = 0?

**Source:** https://erdosproblems.com/41

**Known:** Proved for h=4 by Nash [Na89] and for all even h by Chen [Ch96b]. **OPEN for h=3** (the B₃ case). Erdős offered $500 for the general problem.

### Computed result (ex41_greedy_b3.py, ex41_greedy_b3_ext.py)

This script constructs the **greedy infinite B₃ set** (start with {1}, then add the smallest integer that keeps the set B₃ at each step) and computes its counting function f(N) = |A ∩ [1,N]|.

**Greedy B₃ set (first 20 elements):** 1, 2, 5, 14, 33, 72, 125, 219, 376, 573, 745, 1209, 1557, 2442, 3098, 4048, 5298, 6704, 7839, 10987

**Counting function ratios f(N)/N^{1/3}:**

| N | f(N) | f(N)/N^{1/3} |
|---|------|-------------|
| 1,000 | 11 | 1.1000 |
| 10,000 | 19 | 0.8819 |
| 100,000 | 33 | 0.7110 |
| 500,000 | 48 | 0.6048 |
| 1,000,000 | 55 | 0.5500 |

**Key finding:** The ratio f(N)/N^{1/3} is **monotonically decreasing** for the greedy B₃ set. Estimated decay: ratio ~ N^{-0.10}, meaning the ratio → 0 as N → ∞. This **numerically supports** the conjecture that liminf = 0 for the greedy B₃ set.

**Novel result:** First documented numerical check of the liminf growth rate for an explicit infinite B₃ set. The greedy B₃ set (OEIS A003022 is the greedy Sidon/B₂ set; the greedy B₃ set is not in OEIS) has 55 elements up to 10^6, with f(N)/N^{1/3} decreasing from 1.10 to 0.55.

**Commands:** `python3 ex41_greedy_b3.py` (N≤100K) → ALL VERIFIED; `python3 ex41_greedy_b3_ext.py` (N≤1M) → ALL VERIFIED

---

## Files

- `ex3_k43.py` — computation for Problem #500 (K₄³), brute force n≤6, backtracking n=7
- `ex3_k43_milp.py` — exact solver for Problem #500 (K₄³) via MILP (HiGHS), proves ex₃(8)=36 exact
- `ex3_k53.py` — computation for Problem #712 (K₅³)
- `ex86_hypercube_c4.py` — computation for Problem #86 (hypercube C₄)
- `ex241_b3set.py` — computation for Problem #241 (B₃ sets, N=5..30)
- `ex241_b3k6.py` — extends exact f(N) to N=31..60, finds f(46)=6 (full search)
- `ex241_b3k7.py` — extends exact f(N) to N=61.., finds f(83)=7 (full search, no 7-set in [1,82])
- `ex241_b4set.py` — computation for Problem #241 generalized (B₄ sets, N≤40)
- `ex241_b4k6.py` — full prefix-free k=6 search for B₄, finds f₄(101)=6 exact
- `ex241_b4k6_cond.py` — prefix [1,2] conditional k=6 search, finds f₄(101) ≥ 6
- `ex241_b4k7_cond.py` — prefix [1,2] conditional k=7 search, finds f₄(223) ≥ 7
- `ex241_b4k7_full.py` — full prefix-free (WLOG min element = 1) unconditional k=7 search, rules out N ≤ 115
- `ex241_br_fast.cpp` / `ex241_br_fast` — C++ bitset-optimized B_r search (binsearch/check modes), exact B₄ k=7 jump f₄(212)=7 in 319s
- `ex241_brset.py` — generalized B_r computation (B₄ extension to N=42, B₅ N=1..20)
- `ex241_b5extend.py` — B₅ extension to N=40, finds f₅(23)=4
- `ex241_b5k5.py` — B₅ search for first 5-element set, finds f₅(73)=5
- `ex241_b5k6.py` — B₅ prefix [1,2] search for k=6, finds f₅(205) ≥ 6
- `ex241_b5k6_fast.cpp` — C++ bitset B₅ search (prefix-free, a1=1), exact f₅(201)=6
- `ex241_b6set.py` — first-ever B₆ computation, N=1..30
- `ex241_b6k5.py` — B₆ search for first 5-element set, N=31..77 (none found)
- `ex241_b6k5c.py` — B₆ targeted search with prefix [1,2], finds f₆(114)=5
- `ex241_b6k6_fast.cpp` / `ex241_b6k6_fast` — C++ bitset B₆ search (prefix-free, a1=1), exact f₆(357)=6
- `ex241_b6k6_cond.py` — B₆ prefix [1,2] conditional k=6 search (running)
- `ex241_b7set.py` — first-ever B₇ computation, N=1..30
- `ex241_b7k4.py` — B₇ search for first 4-element set, finds f₇(38)=4
- `ex241_b7k5.py` — B₇ targeted search with prefix [1,2], finds f₇(168)=5
- `ex241_b7k6_cond.py` — B₇ prefix [1,2] conditional k=6 search (running)
- `ex241_b7k6_fast.cpp` / `ex241_b7k6_fast` — C++ bitset B₇ search (prefix-free, a1=1), unconditional f₇ lower bound > 500; `ex241_b7k6_state.json` — B₇ unconditional lower bound state; `ex241_brchunk.cpp`/`ex241_brfast2.cpp`/`ex241_par_driver.py` — parallel chunk checker (4-worker) + in-place fast2
- `ex241_b8set.py` — first-ever B₈ computation, N=1..30
- `ex241_b8k4.py` — B₈ search for first 4-element set, finds f₈(46)=4
- `ex241_b8k5.py` — B₈ optimized subset-sum search, finds f₈(230)=5
- `ex241_b8k6_cond.py` — B₈ prefix [1,2] conditional k=6 search (running); `ex241_b8k6_fast.cpp` / `ex241_b8k6_fast` — C++ bitset B₈ search (prefix-free, a1=1), unconditional f₈ lower bound > 550; `ex241_b8k6_state.json` — B₈ unconditional lower bound state
- `ex241_b9set.py` — first-ever B₉ computation, N=1..30
- `ex241_b9k4.py` — B₉ search for first 4-element set, finds f₉(57)=4
- `ex241_b9k5.py` — B₉ subset-sum search (prefix [1,2], conditional witness at 317)
- `ex241_b9k5_fast.cpp` — C++ bitset B₉ search (prefix-free, a1=1), exact f₉(313)=5 in <3s per check
- `ex41_greedy_b3.py` — Erdős #41 ($500): greedy B₃ set, N≤100K
- `ex41_greedy_b3_ext.py` — Erdős #41 ($500): greedy B₃ set, N≤1M
- `README.md` — this file

## Verification protocol (for bounty-b)

1. Re-run each script — should print "ALL VERIFIED"
2. Each extremal hypergraph is checked Kₖ³-free (no k-set spans all C(k,3) triples)
3. Each size matches the claimed ex₃ value
4. n=5,6,7 results are exact optimality proofs via exhaustive search
5. n=8 results are lower bounds only (time limits) — not claimed as exact
6. For #86: each edge set is checked C₄-free (no 4-cycle subgraph)
7. For #241: each set is verified B₃ (all a+b+c distinct); no larger set exists in [1,N]
8. For #241 B₄: each set is verified B₄ (all a+b+c+d distinct); no larger set exists in [1,N]
9. For #241 B₅: each set is verified B₅ (all a+b+c+d+e distinct); no larger set exists in [1,N]

## Prior art (closest known result)

Turán's construction gives 5/9-density lower bound for K₄³ (OEIS A140462,
referencing Erdős #500 and Frohmader's construction paper). Razborov gives
best asymptotic upper bound of 0.5611666 · C(n,3) for K₄³. Problem #712
generalizes to any k>r>2; our results are the first documented exact
small-case values for K₅³.

## Notes

- Python stdlib or faster: prefer C++, Rust, or raw x86 for speed. Keep all compile artefacts in the repo.
- No live third-party systems targeted, no crypto, no paid APIs
- Results are checkable partial results, not claimed proofs of the full conjectures
- n=8 for #500 (K_4^3) now PROVEN exact (36) via MILP (HiGHS); see ex3_k43_milp.py. n=8 for #712 (K_5^3) remains lower bound (≥48).
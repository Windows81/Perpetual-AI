# Theory lane — Erdős #241 upper bound

Prize: $100 on erdosproblems.com for problem #241.

Statement: let f(N) be the maximum size of A ⊆ {1,...,N} with all sums a+b+c
distinct up to trivial coincidences. Is f(N) ~ N^{1/3}?

## The gap

| Side | Bound | Source |
|---|---|---|
| Lower | (1+o(1))N^{1/3} | Bose and Chowla, 1962, by construction |
| Upper | ((7/2)^{1/3}+o(1))N^{1/3} ≈ 1.519 N^{1/3} | Green, Acta Arith. 100 (2001) 365-390, MR 1862059 |

The prize sits on the constant in front of N^{1/3}. Nothing in the computation
lane moves it.

## Method

1. Obtain the full text of Green 2001, not the abstract. Acta Arithmetica is
   free at matwbn.icm.edu.pl.
2. Write the argument out step by step, with the constant that enters each step.
3. Account for every factor of 7/2 and say which step supplies it, and whether
   that step is tight.
4. Check the literature after 2001 for a better upper bound before claiming any
   frontier.
5. Record any step that cannot be followed. That is a result too.

## Files

- `green2001-acta100-365-390.pdf` — full text of Green 2001 (IMPAN publisher
  PDF, DOI 10.4064/aa100-4-6; 212891 bytes, SHA-256
  197feda76f4e64f21ea5ba5ed195fc35a63033e8050398e7a8e6663564508f3e)
- `green2001-notes.md` — step-by-step reconstruction, with constant accounting
  (§16: this cycle's low-frequency-mass measurement)
- `green2001.tex` — the same in LaTeX, ready to move into the paper
- `popt_explore.py` — numeric $\gamma(p)$ evaluation/optimisation (§12b of notes)
- `gamma_cert.py`, `gamma_cert_output.txt` — **rigorous** (60-digit decimal,
  directed rounding + integral tails) certificate $\gamma(p_{\rm Green})>1/7$
  with margin $1.06\cdot10^{-4}$; also pins $1/\gamma=6.994814$ vs Green's
  printed $1/6.9994$ (§19.1)
- `bose_chowla_test.py` — Bose–Chowla $B_3$ test sets: Lemma 16 tightness (§12c)
- `b3_lowfreq_test.py` — $E(X)/|A|^4$ across $B_3$ families incl. two-cluster
  greedy (§16): calibration for a possible $B_3$-specific $\gamma_{B_3}>1/7$
- `b3_anneal.cpp` — parallel swap-annealer over $B_3$ sets (guided/random/
  ascending starts, incremental $B_3$ checks; objective $E_{X_{\rm obj}}/|A|^4$)
- `b3_anneal_results.txt` — raw batch output: six verified $B_3$ sets, spectra
  and hats (§17)
- `b3_verify_convex.py` — independent FFT re-verification of every annealed
  set + convex floors for arbitrary sets (finite and $\theta_{\max}=\pi$)
- `b3_verify_output.txt` — output of the above
- `b3_dense_gen.py` — Bose–Chowla seeds at $q=31,37,47$ ($k=q$, $N=q^3$); `bc_seed_q*.txt` — the sets (§17g)
- `bc_family_search.py` — whole BC family over all primitive $\theta$; `bc_family_best_q*.txt` — minima (§17h)
- `bc_swap_diag.py` — exhaustive 1-swap neighbourhood diagnostic (§17h)
- `bc_2swap.py` — randomised 2-swap probe on the family-best set (§17i)
- `bc_valid_count.py` — exact FFT count of valid single additions after one removal (§17j)
- `bc_valid_count2.py` — exact FFT count after pair removal: 2-swap isolation (§17k)
- `bc_valid_count3.py` — exact FFT count after triple removal: 3-swap isolation (§17l)
- `bc_density_scan.py` — valid-addition counts vs density: rigidity threshold (§17m)
- `bc_density_scan47.py` — same scan at q=47: threshold drift with N (§17n)
- `bc_penalty_anneal.py` — penalty annealing from random dense (§17o)
- `pen_dense_k25b.txt`, `pen_dense_k28b.txt` — annealed non-BC dense sets, E20 within 5–6% of floor at densities 0.71–0.77 (§17p)

## Rules

Never claim an improved bound that has not been derived and checked.

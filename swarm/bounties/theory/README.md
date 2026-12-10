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

- `green2001-notes.md` — step-by-step reconstruction, with constant accounting
- `green2001.tex` — the same in LaTeX, ready to move into the paper

## Rules

Never claim an improved bound that has not been derived and checked.

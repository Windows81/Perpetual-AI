# Creative routes to the B_r jump points

Collected 2026-12-10. None of these is a finished computation; each is a direction
that a lane could take.

## 1. Gluing (Plagne)

Source: Plagne, "Recent progress on finite B_h[g] sets" (survey, circa 2001-2002),
summarised at https://erdosproblems.ai/wiki/library/additive_bases/plagne_nd_recent_progress_finite_b_h_g

Idea. Take a small B_h[g] set C and place copies of it at the points of a second
small set {a_0, ..., a_k}. The result is a larger B_h[g] set with a provable density.
The small sets are called seed sets. The method generalises the Habsieger-Plagne
result mu_{2,2} = 4/sqrt(7).

What it gives. Asymptotic lower bounds, not exact jump points. Examples from the
survey: mu_{2,4} >= 12/sqrt(31), mu_{3,6} >= 5/14^{1/3}, mu_{3,9} >= 4/5^{1/3}.

How our work connects. Our exact small sets are seed sets. The r = 4, k = 7 set
{1, 5, 35, 82, 196, 207, 212} is a seed that nobody has used. Running the
gluing construction on it would give a new lower bound for mu_{4,7}, or for the
general r = 4 case. That is a publishable number even if the jump point is not
reached.

## 2. Modular sieving

A B_r set modulo a prime p must have at least C(k+r-1, r) distinct r-sums
modulo p. Therefore p >= C(k+r-1, r). This gives a lower bound on N (since N >= p
is not required, but the set lifts), and it can prune the search: any candidate
that fails modulo a small prime is rejected before the full sum test.

This is a prune, not a method. It does not remove the exponent.

## 3. The sieve for the last element (already in use)

Given k-1 elements, the last element is a function of them, computed by one pass
over the sum tables. This removes one factor of N from the cost. It does not
remove the exponent, but it is the only prune that is exact rather than a bound.

## 4. Algebraic constructions

Bose-Chowla (1962) builds B_r sets from finite fields: for a prime power q, take
q integers whose r-fold sums are distinct modulo q^r - 1. This gives the lower
bound (1+o(1))N^{1/r}. It produces large sets, not exact small ones, and it
does not reach the jump point.

Singer difference sets and perfect difference sets give exact Sidon sets (r = 2)
in cyclic groups. They do not generalise to r >= 3 in a way that gives exact
small values.

## 5. SAT and integer programming

No published result uses a SAT or ILP solver to compute B_h jump points. The
constraint system is large: for k elements and bound N, the number of sums is
C(k+r-1, r), and distinctness of all of them must be encoded. For r = 4, k = 7,
that is 210 sums in a range of size about 845. A solver might handle it, but
nobody has tried in print. This is the most promising untested route.

## 6. Polynomial method

The Croot-Lev-Pach polynomial method gave exponential upper bounds for cap sets
in (Z_4)^n. It has not been applied to B_h sets over the integers. Green's 2001
bound uses Fourier analysis, not polynomials. Whether the polynomial method can
improve 1.518 is open.

## 7. Local search and heuristics

Simulated annealing and genetic algorithms can find large B_h sets quickly, but
they do not prove minimality. They are useful for finding witnesses and for
seeding the gluing construction. No published exact result uses them.

## Recommendation

The highest-value action is (1): run the gluing construction on the 212 witness.
It turns an exact value we already have into a new asymptotic lower bound, with
no new search. The second highest is (5): encode the r = 4, k = 7 problem for a
SAT solver and see whether it can be solved faster than the backtracking search.
If it can, larger values become reachable.

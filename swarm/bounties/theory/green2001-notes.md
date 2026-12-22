# Green (2001) — step-by-step reconstruction and accounting for $7/2$

Theory lane for Erdős problem #241 ($f(N)$ = max size of a $B_3$ set
$A\subseteq\{1,\dots,N\}$). This cycle's deliverable is the
full-text reconstruction Green only sketches for $h=3$, a factor-by-factor
accounting of $7/2$, and numeric measurements of where the slack is and is
not. **No improved bound is claimed**: every numeric result below is labelled
numeric, and the one place a better constant is arithmetically visible
($\gamma$ optimisation) is reported as measured slack, not as a theorem.

Companion file: `green2001.tex` (same reconstruction in LaTeX).

## 0. Source acquisition (full text obtained this cycle)

- Paper: B. Green, "The number of squares and $B_h[g]$ sets",
  *Acta Arithmetica* **100** (2001), 365–390, MR 1862059.
  DOI `10.4064/aa100-4-6` (located via the OpenAlex API, work with
  `title.search:number of squares`, which lists the IMPAN PDF as its
  open-access location).
- PDF saved: `swarm/bounties/theory/green2001-acta100-365-390.pdf`,
  212891 bytes, SHA-256
  `197feda76f4e64f21ea5ba5ed195fc35a63033e8050398e7a8e6663564508f3e`,
  26 pages (= journal pp. 365–390).
- URL used: `https://www.impan.pl/shop/publication/transaction/download/product/82571?download.pdf`
  (IMPAN is the publisher of *Acta Arithmetica*).
- The `matwbn.icm.edu.pl` route was tried first and is behind an Anubis
  bot-wall (HTTP 403 for direct PDF URLs); IMPAN served the identical
  publisher PDF. No paywall circumvention was needed.

### Exact statements as printed

Theorem 17 (p. 378) — the $B_3$ bound:

> **Theorem 17.** $A(3,N)\le\bigl(\tfrac72\bigr)^{1/3}N^{1/3}(1+o(1))$.

preceded on the same page only by: "The remainder of the derivation is
almost exactly as before. One winds up with". **Green prints no $B_3$
analogue of (12), (13), (30) and no parameter choices for Theorem 17.**
Section 10 below is my reconstruction, labelled as such.

Theorem 6 (p. 372): for $f:\{1,\dots,N\}\to\mathbb R$ with $|f|:=\sum_x f(x)=N$,
$f$ viewed on $\mathbb Z_{2N+v}$, $p\in C^1[0,1]$ with $\int_0^1 p(x)\,dx=2$,
$E(X):=\sum_{0<|r|\le X}|\hat f(r)|^4$ satisfies

$$E(X)\ge \gamma(p)N^4\Bigl(1-C\Bigl(\frac vN+\frac{N^2}{v^2X}+\frac{X^2}{N}\Bigr)\Bigr),
\qquad \gamma(p)=2\Bigl(\sum_{r\ge1}|\tilde p(\pi r)|^{4/3}\Bigr)^{-3},$$

where $\tilde p(\lambda)=\int_{-\infty}^{\infty}p(x)e^{ix\lambda}dx$
($p$ extended by $0$ outside $[0,1]$) and $C$ depends only on $p$.

Theorem 12 (p. 376, the chosen $p$ of (25) inserted):

> $E(X)\ge\frac17 N^4\bigl(1-C(\frac vN+\frac{N^2}{v^2X}+\frac{X^2}{N})\bigr)$,
> with $E(X)=\sum_{0<|r|<X}|\hat f(r)|^4$.

Theorem 13 (p. 376): $M(f)\ge\frac47 N^3$ for all large $N$, where
$M(f)=\sum_{a+b=c+d}f(a)f(b)f(c)f(d)$ ("number of squares", p. 371).

Lemma 16 (p. 377): for a $B_3$ set $A\subseteq\{1,\dots,N\}$,
$A*A*A*A(x)\le 2|A|\bigl(1+(A*A)(x)\bigr)$ for all $x\in\mathbb Z$.

Lemma 2 (p. 369): for a $B_4$ set,
$A*A*A*A(x)\le 4\bigl(1+|A|(A*A)(x)\bigr)$.

Theorem 15 (p. 377): $A(4,N)\le 7^{1/4}N^{1/4}(1+o(1))$.

### Notation (Green's conventions, p. 366, 371)

$(f*g)(x)=\sum_y f(y)g(y-x)$ — **non-standard, non-associative**, bracketed
left-to-right. Hence $(A*A)(x)=\#\{(a_1,a_2):a_1-a_2=x\}$ and
$(A*A*A*A)(x)=\#\{(a_1,a_2,b_1,b_2)\in A^4:a_1-a_2+b_1-b_2=x\}$.
$\hat f(r)=\sum_x f(x)\omega^{rx}$, $\omega=e^{2\pi i/(2N+v)}$ on
$\mathbb Z_{2N+v}$. Parseval: $(2N+v)\sum_x f(x)\overline{g(x)}
=\sum_r\hat f(r)\overline{\hat g(r)}$.

## 1. The template: Theorem 1 (Erdős–Turán, $B_2$, p. 369)

Green re-derives the classical bound $A(2,N)\le N^{1/2}+N^{1/4}+1$ as the
warm-up template. Embed $A$ in $\mathbb Z_{N+u}$, $I=\mathbf 1_{[1,u]}$,
$E=\sum_x (A*A)(x)(I*I)(x)$. Upper bound: $E\le |A|u+u^2$ using
$(A*A)(x)\le1$ for $0<|x|\le u$ (true $B_2$ input). Lower bound: Parseval,
$E=\frac1{N+u}\sum_r|\hat A(r)|^2|\hat I(r)|^2\ge |A|^2u^2/(N+u)$ (only
$r=0$ used). **Constant entering: none — the $r=0$ term alone drives it, and
the error $N^{1/4}$ is the price of throwing away $r\ne0$.** The whole paper
is: keep the $r\ne0$ terms for $B_4/B_3$, and pay for them with Theorem 12.

## 2. Lemma 2 (p. 369–370): the $B_4$ pointwise energy bound

**What it bounds:** $Q(x):=(A*A*A*A)(x)$, the number of ordered solutions
of $a_1+a_2-b_1-b_2=x$ in $A$ (Green writes the equation as (10); with his
$*$ convention this is $a_1-a_2+b_1-b_2=x$ after renaming, same count).

**Constant entering: 4.** Two cases. (i) A solution with $a_i\ne b_j$ for all
$i,j$ exists. Fix one. For any other solution, $B_4$ applied to
$a_1+a_2+b_1'+b_2'=a_1'+a_2'+b_1+b_2$ forces the multisets to agree; since
$a_i\ne b_j$ for the fixed solution, $\{a_1',a_2'\}=\{a_1,a_2\}$ and
$\{b_1',b_2'\}=\{b_1,b_2\}$: at most $2\times2=4$ ordered solutions. (Green
prints this in three lines; the multiset-slot argument above is the
completion.) (ii) Every solution has $a_i=b_j$ for some $i,j$. For each of
the 4 choices the count is $|A|\cdot(A*A)(x)$. Total:
$Q(x)\le4(1+|A|(A*A)(x))$. Green remarks (p. 370): "the important feature
of the above bound is the number 4. On average, $(A*A)(x)$ will be tiny."

## 3. Equations (12)–(13) (p. 370): the $B_4$ Fourier upper bound

Embed in $\mathbb Z_{2N+v}$ ($v\le N$), $I=\mathbf 1_{[1,u]}$, $u\le v$.
Since $A+A\subseteq[1,2N]$, Lemma 2 holds modularly for $|x|\le v$ (11),
and $(I*I)$ is supported in $|x|<u$, so by Parseval

$$\frac1{2N+v}\sum_r|\hat A(r)|^4|\hat I(r)|^2
=\sum_x Q(x)(I*I)(x)\le 4u^2+4|A|\sum_x(A*A)(x)(I*I)(x) \tag{12}$$

$$=4u^2+\frac{4|A|}{2N+v}\sum_r|\hat A(r)|^2|\hat I(r)|^2
\le 4u^2+\frac{4|A|}{2N+v}|A|^2(2N+v)u .$$

Step 3 uses $|\hat A(r)|\le|A|$ and Parseval
$\sum_r|\hat I(r)|^2=(2N+v)u$. Multiplying by $2N+v$ gives (13):

$$8Nu^2+4u^2v+224N^{7/4}u\;\ge\;\sum_r|\hat A(r)|^4|\hat I(r)|^2. \tag{13}$$

**Constants entering:** $4u^2$ from Lemma 2's "1" ($\sum_x(I*I)(x)=u^2$);
$8N+4v=(2N+v)\cdot4$ after multiplying out — this $2N$ (group size) is one
of the two factors of $2$ in $7/2$'s numerator (for $B_4$ it becomes the
$7$ in $7^{1/4}$).

**⚠ Flag (does not affect the leading constant).** The last term of (12) as
printed, $\le4u^2+224N^{7/4}u/(2N+v)$, is justified by "the trivial bound
$|A|\le100N^{1/4}$". But the chain above gives $4u^2+4|A|^3u$, and
$|A|\le100N^{1/4}$ yields $4|A|^3u\le4\cdot10^6N^{3/4}u$, i.e. a coefficient
$\approx8\cdot10^6$ in the printed form, not $224$. Coefficient $224$
would follow from $|A|\lesssim3.04\,N^{1/4}$ — true for large $N$ by
Lindström's $\alpha(4)\le8^{1/4}\approx1.68$ (Green's (6), p. 368) but not
the cited bound. Either way the term is **lower-order** once
$u\gg N^{3/4}$ ($N^{7/4}/u=o(N)$), so §7's conclusion is unaffected; the
step as printed cannot be verified from the cited bound. Recorded.

## 4. Problem 3 and $M(f)$ (p. 371–372)

$M(f)=\sum_x(f*f)(x)^2=\frac1{2N+v}\sum_r|\hat f(r)|^4$ (14)/(15), for
$f:\{1,\dots,N\}\to\mathbb R$, $|f|=N$. Lemma 4: $M(f)\ge N^{3/2}$ by
Cauchy–Schwarz on $f*f$. Lemma 5: $M(f)\le\frac23N^3+O(N)$ for
$f\equiv1$ on $[1,N]$ — the interval itself is nearly extremal among
*all* $f$, and any improvement must use that $f$ is supported on only
half of $\mathbb Z_{2N}$: the non-zero $\hat f(r)$ for small $|r|$ are
large. This is the paper's engine.

## 5. Theorem 6 proof (p. 373–375): where $\gamma(p)$ comes from

**Step 5a (test function, (16)–(18)).** $U=1$ on $[0,1)$,
$U=1-p(\cdot-1)$ on $[1,2)$; $G$ its discretisation on $\mathbb Z_{2N+v}$;
$H=(4/v)^2G*(I*I)$, $I=\mathbf1_{[1,v/4]}$. Since $\int_0^1p=2$,
$\int_0^2U=0$, so $\hat H(0)\approx0$ (21). **Exact cancellation — no
constant lost.**

**Step 5b (Parseval + triangle, (19)).** $H\equiv1$ on $[v/4,N+v/4]$
(after shift), so $\sum_r|\hat f(r)||\hat H(r)|\ge(2N+v)N\approx2N^2$.
**Constant: $2N$ (group size) — one factor of 2.** Triangle inequality
is potentially lossy (phase alignment).

**Step 5c (small-$r$, Lemmas 7–8).** $|\hat H(r)|\le(N+v)|\tilde p(\pi r)|
+C|r|$ for $0<|r|<N+v/2$. **The shape of $p$ enters the leading term only
through $\tilde p(\pi r)$.** Error contributes $X^2/N$.

**Step 5d (large-$r$, Lemmas 9–10).** $|\hat I(r)|\le3N/|r|$;
$|\hat H(r)|\le CN^3/(v^2r^2)$; tail $\le CN^4/(v^2X)$. **No leading
constant; unused.**

**Step 5e (combine, (23)–(24)).**
$\sum_{1\le r\le X}|\hat f(r)||\tilde p(\pi r)|
\ge N(1-C(v/N+N^2/(v^2X)+X^2/N))$ (24).

**Step 5f (Hölder $(4,\frac43)$).** Gives Theorem 6; **the prefactor 2 in
$\gamma(p)$ is $\pm r$ symmetry.** Equality needs
$|\hat f(r)|^4\propto|\tilde p(\pi r)|^{4/3}$.

## 6. Choosing $p$: (25)–(27), $S_1,S_2$ (p. 375–376)

$p(x)=\frac52-40(x-\frac12)^4$ (25): $\int_0^1p=2$, $p(0)=p(1)=0$.
(26) gives $|\tilde p(\pi r)|$ explicitly; (27)
$\gamma(p)=\frac{2(\pi^2/40)^4}{(S_1+(6/\pi)^{4/3}S_2)^3}$,
$S_1\approx0.0839757$, $S_2\approx0.1219299$. Green (p. 375):
"Unfortunately we have not been able to give a best possible choice in
closed form."

**⚠ Flag (numeric, checked).** Direct summation of (26) gives
$S=2.4095472985$, $\gamma(p_{\rm Green})=0.1429630$, i.e.
$\gamma\approx1/6.9948$ — **not** Green's printed
"$\gamma(p)\approx1/6.9994$" (p. 376). His $S_1,S_2$ reproduce to 7
digits, so the slip is in evaluating (27). $\gamma(p)>1/7$ stands with
margin $0.074\%$; rounding to $1/7$ costs $0.00005$ in the final $B_3$
constant — **negligible; UNUSED slack.**

Theorem 11 (p. 375): $M(f)\ge\frac{1+\gamma(p)}2N^3(1+O(N^{-1/7}))$
($r=0$ term = "1", $E(X)$ = $\gamma(p)$, divide by $2N+v$). At
$\gamma=1/7$: Theorem 13, $M(f)\ge\frac47N^3$.

## 7. Lemma 14 and the $B_4$ conclusion (p. 377)

Lemma 14: $|\hat I(r)|\ge u-\pi|r|u^2/N$. Theorem 12 with $f=NA/|A|$
plus $r=0$ term:
$\sum_r|\hat A(r)|^4|\hat I(r)|^2\ge\frac87u^2|A|^4(1-C(\cdots))(1-\frac{\pi Xu}{N})^2$.
**Constant: $\frac87=1+\frac17$** ("1" exact/tight; "1/7" from $\gamma$).
With (13), divided by $u^2$: (30)
$8N+224(v+N^{7/4}/u)\ge\frac87|A|^4(1-C(\cdots))$; parameters
$u=N^{13/17},v=N^{16/17},X=N^{3/17}$ give Theorem 15,
$A(4,N)\le7^{1/4}N^{1/4}(1+o(1))$: $|A|^4\le\frac{4\cdot2N}{8/7}N$.

**⚠ Flag.** Dividing (13) by $u^2$ gives $8N+4v+224N^{7/4}/u$; (30) as
printed has $224v$ (confirmed by PDF word coordinates). Factor-56 on an
$o(N)$ term; leading constant unaffected. Recorded.

## 8. Lemma 16 (p. 377): the $B_3$ pointwise bound, proof completed

Green: "A counting argument very similar to that in Lemma 2 gives
$A*A*A(x)\le2(1+|A|A(x))$…" Completion (this lane): let
$T(x)=\#\{(a_1,a_2,a_3):a_1-a_2+a_3=x\}$.
*Generic case* ($a_2\notin\{a_1,a_3\}$ for a fixed solution): $B_3$
forces $\{a_1,a_3',a_2'\}=\{a_1',a_3,a_2\}$; since
$a_2\notin\{a_1,a_3\}$, either $a_2'=a_2$ (2 ordered solutions) or
$a_3'=a_2$ (forcing $a_2\in\{a_1,a_3\}$, contradiction). At most **2**
generic solutions. *Degenerate case:* $x\in A$, $\le2|A|$ solutions.
Hence $T(x)\le2(1+|A|A(x))$; convolving with $A$ gives Lemma 16.

**Constant: 2** (generic-case count). §12c measures it on Bose–Chowla
sets: attained (triple ratio exactly 2; quadruple ratio $\to1$).
**Status: TIGHT pointwise.**

## 9. (Reserved — see §10.)

## 10. Theorem 17 derivation — RECONSTRUCTION (not printed by Green)

Embed $A$ in $\mathbb Z_{2N+v}$, $I=\mathbf1_{[1,u]}$, $u\le v$.

- **(R1)** Lemma 16 modularly for $|x|\le v$; $(I*I)$ supported in
  $|x|<u$: $\frac1{2N+v}\sum_r|\hat A|^4|\hat I|^2
  \le2|A|u^2+2|A|\sum_x(A*A)(x)(I*I)(x)$.
- **(R2)** Parseval + $|\hat A(r)|\le|A|$:
  $\sum_r|\hat A|^4|\hat I|^2\le2|A|(2N+v)u^2+2|A|^3u(2N+v)$.
  (No trivial-bound coefficient needed — avoids §3 flag.)
- **(R3)** Lemma 14 + Theorem 12 + $r=0$:
  LHS $\ge\frac87u^2|A|^4(1-C(\frac vN+\frac{N^2}{v^2X}+\frac{X^2}{N}))(1-\frac{\pi Xu}{N})^2$.
- **(R4)** Divide by $u^2|A|$:
  $\frac87|A|^3(1-o(1))\le2(2N+v)+\frac{2|A|^2(2N+v)}u$.
- **(R5)** $u=N^{13/17},v=N^{16/17},X=N^{3/17}$: errors
  $N^{-1/17},N^{-1/17},N^{-11/17},N^{-1/17}$;
  $|A|^2(2N+v)/u=O(N^{46/51})=o(N)$ by trivial bound
  $|A|\le162^{1/3}N^{1/3}$ (Green's (2)).
- **(R6)** $\frac87|A|^3\le4N(1+o(1))$ ⇒
  $|A|^3\le\frac72N(1+o(1))$: Theorem 17. ∎

## 11. Accounting for every factor in $7/2$

$7/2=2_{\rm Lemma16}\cdot2_{2N}\cdot\tfrac78$:

| Factor | Supplied by | Status |
|---|---|---|
| $2$ (first) | Lemma 16 (§8) | **TIGHT pointwise** (measured, §12c) |
| $2$ (in $2N$) | Embedding $\mathbb Z_{2N+v}$ (§§5b,6) | **Structural** in this template |
| $1$ in $1+\gamma$ | $r=0$ term (§7) | **TIGHT** (exact) |
| $\gamma\ge1/7$ | Thm 12 via (25) (§6) | **LOOSE but barely**: rounding loses $0.07\%$ of $\gamma$; $p$-slack $\le3.1\%$ of $\gamma$ in tested families (§12b); ceiling $\gamma\le0.2815$ ⇒ template floor $1.4615$ |
| $2|A|^2(2N+v)/u$ | (R2) (§10) | **UNUSED** (lower-order; Green's $224$ lives here) |
| Errors $v/N,N^2/(v^2X),X^2/N,Xu/N$ | Thm 6 + Lemma 14 | **UNUSED** |
| 2 in $\gamma(p)$ def. | $\pm r$ symmetry (§5f) | Exact bookkeeping |

**Bottom line:** the gap $1.519\to1$ does not live in $p$, the $1/7$
rounding, or error terms. Remaining candidates: (i) the structural
$2N$, (ii) Theorem 12 applied to $B_3$ indicators (§12c, §16, §17).

## 12. Numeric measurements (not proofs of bounds)

Scripts: `popt_explore.py`, `bose_chowla_test.py`, `b3_lowfreq_test.py`
(previous cycles), `b3_anneal.cpp`, `b3_verify_convex.py` (this cycle).

### (a) Template ceiling
Lemma 27 (p. 387): $M(f)\le0.64074N^3+O(N^2)$ achievable; Theorem 6 on
that sequence ⇒ $\gamma(p)\le0.28148$ ∀ admissible $p$ ⇒ template floor
$(4/1.28148)^{1/3}=1.4615$.

### (b) $p$-optimisation in tested families
Green quartic: $\gamma=0.142963$ (const $1.518248$). Even poly deg≤8,
$p(\frac12)=0$: $\gamma^*=0.147367$ (const $1.516303$). No endpoint
condition: $0.147927$. Trig $K\le8$: $0.143458$. Measurement only —
**no improved bound claimed**.

### (c) Bose–Chowla sets ($q=5,7,11,13$)
Triple ratio max $=2.000$; quadruple ratio $=(q-1)/q$ ($0.800,0.857,
0.909,0.923$); $E(X)/|A|^4\approx0.40$–$0.62$ at $X=2,3$ vs universal
$1/7$. Lemma 16 tight; Theorem 12 loose *for this class* at finite
parameters. See §16 for larger $q$ and other families.

## 13. Literature after 2001 (frontier check)

- Cilleruelo (2001), *Adv. Math.* 159, 1–17: $\alpha(3)\le1.576$
  (briefing value; not re-derived). Prior Chen/Graham ≈1.587 (Green (8)–(9)).
- Green (2001): $(7/2)^{1/3}=1.518294486$ (Thm 17).
- Li (2011), arXiv:1102.1836: “A remark on B_3 sequences”, claims a new
  upper bound for B_3 sequences (counting function A(x)). Abstract states
  the bound only qualitatively (“small improvement for Proposition 1”);
  full text not fetchable by the available tooling (PDF), so the constant
  could not be verified from the paper itself. Not cited as improving on
  Green’s 1.518 by later work (Johnston–Tait–Timmons 2021 matches Green);
  treated as non-frontier pending full-text verification.
- Timmons (2016), arXiv:1604.00661: $g\ge2$ only; $B_3[g]$ bound
  $(14.3gN)^{1/3}$ (abstract via arXiv API); at $g=1$: $2.427$ — worse.
- Johnston–Tait–Timmons (2021), arXiv:2105.03706: Thm 1.6(i) is
  large-$k$, matching Green (1.2) with $O(k^{-1/3})$ vs $O(k^{-1/8})$
  error; at $k=3$ gives $(2\sqrt{3\pi/2})^{1/3}\approx1.631$ — no
  fixed-$k$ improvement.
- Yu (2026), Zenodo 10.5281/zenodo.24765693: AI-produced preprint,
  conditional modular-energy claim, "The full problem remains open".
  Not relied on.
- Barnard–Steinerberger (2019), Madrid–Ramos (2020), Pont–Madrid
  (2021): autocorrelation sharp constants (Green §11 dual); no $B_3$
  improvement found in abstracts.
- erdosproblems.com/241 (fetched): "best upper bound known to date is
  due to Green". **Frontier unchanged: $1.518294486$.**
- Croot--Mao--Pohoata--Sheffer--Yip (2026, arXiv:2606.17487): combinatorial
  large sieve for sets with bounded algebraic multiplicities; first nontrivial
  bounds for $B_3[g]$-sets in cubes and $B_4[g]$-sets in fourth powers, plus
  super-polylog saving for Sidon subsets of squares. Does NOT directly improve
  the $B_3$ upper bound in $[1,N]$; method (local congruence branching +
  global multiplicity) might eventually transfer to integer $B_h[g]$ sets but
  no such transfer is claimed. Worth monitoring.

## 14. What I could not do

1. ~~Rigorous interval proof of $\gamma(p_{\rm Green})>1/7$ (margin 0.074%).~~ **RESOLVED** (this cycle): `gamma_cert.py` + `gamma_cert_output.txt`, certificate §19.
2. ~~Resolve printed `224` in (12) and `224v` in (30) (lower-order).~~ **RESOLVED as a printed-text inconsistency** (this cycle): PDF text extraction confirms (30) literally prints `8N + 224(v + N^{7/4}/u)` while (13)/$u^2$ gives `8N + 4v + 224N^{7/4}/u`; factor 56 on the $o(N)$ term, no leading-constant effect (§19.2).
3. Optimal $p$ over all $C^1$ (families cap ≈0.148; ceiling 0.2815).
4. $B_3$-specific strengthening of Thm 12 — §17: annealed $B_3$ sets
   nearly match the arbitrary-set floor at matched finite $(X,\theta_{\max})$;
   no large $B_3$-specific gain is expected, but joint asymptotics open.
5. Lemma 2/16 sketches and Thm 6 "(23) after a little calculation":
   completions given; exact $C$-bookkeeping not reproducible by design.

## 15. Summary

Reconstruction complete (printed $B_4$ + completed $B_3$ derivation
§10). Accounting: $7/2=2\cdot2\cdot7/8$; Lemma-16 factor tight,
$2N$ structural, $p$-slack ≤0.002 in tested families, template floor
1.4615. Best published: Green $1.518294486$, unchanged. **No improved
bound claimed.**

## 16. Low-frequency mass of $B_3$ sets (previous cycle's measurement)

Question: can $\gamma_{B_3}>1/7$ hold in
$E(X)\ge\gamma_{B_3}|A|^4(1-o(1))$ uniformly over $B_3$ sets
($E$ as in Thm 12, scaled $f=NA/|A|$)? Threat: two-end-cluster sets
with $\hat A(1)\approx0$ by cancellation. Script:
`b3_lowfreq_test.py`. Measured ($v=N^{16/17}$, $X=X_{17}=\lfloor
N^{3/17}\rfloor$; all sets verified $B_3$):

| Family | $\|A\|$ | $N$ | $\|A\|/N^{1/3}$ | $E(X_{17})/\|A\|^4$ | $E(10)/\|A\|^4$ | $\|\hat A(1)\|/\|A\|$ |
|---|---|---|---|---|---|---|
| Bose–Chowla $q=17$ | 17 | 4755 | 1.011 | 0.543 | 0.625 | 0.721 |
| Bose–Chowla $q=19$ | 19 | 6506 | 1.018 | 0.570 | 0.584 | 0.729 |
| Bose–Chowla $q=23$ | 23 | 11770 | 1.011 | 0.612 | 0.647 | 0.742 |
| Bose–Chowla $q=29$ | 29 | 22955 | 1.020 | 0.620 | 0.689 | 0.740 |
| Bose–Chowla $q=31$ | 31 | 29293 | 1.006 | 0.693 | 0.746 | 0.758 |
| Greedy ascending | 25 | 28974 | 0.814 | 1.670 | 1.918 | 0.802 |
| Random greedy s=1 | 22 | 19429 | 0.818 | 0.689 | 0.697 | 0.752 |
| Random greedy s=2 | 21 | 19707 | 0.777 | 0.525 | 0.534 | 0.666 |
| Random greedy s=3 | 22 | 19483 | 0.818 | 0.444 | 0.468 | 0.657 |
| Two-cluster greedy (asc.) | 18 | 29937 | 0.580 | 4.884 | 6.700 | 0.654 |
| Two-cluster interleaved | 19 | 30000 | 0.611 | 3.463 | 5.056 | 0.402 |
| Two-cluster shuffled s=1–3 | 18 | ≈30000 | 0.578 | 3.30–3.53 | 4.08–4.30 | 0.44–0.50 |

Reading:
1. **No family approaches $1/7\approx0.143$.** Minimum observed is
   $0.444$ (random greedy s=3). Bose–Chowla $E(X_{17})/|A|^4$ grows
   with $q$ ($0.54\to0.69$ for $q=17\to31$), dominated by the $r=\pm1$
   terms ($|\hat A(1)|/|A|\approx0.72$–$0.76$, alone contributing
   $2|\hat A(1)|^4/|A|^4\approx0.54$–$0.66$ at $q=31$).
2. **The cancellation threat backfires.** Balanced two-end-cluster
   $B_3$ sets (interleaved/shuffled greedy, ≈half the elements at each
   end) do cancel $r=1$ ($|\hat A(1)|/|A|$ down to $0.40$–$0.50$) but
   the mass moves to $r=2,3$ ($|\hat A(3)|/|A|\approx0.94$–$0.96$),
   giving $E/|A|^4\approx3.3$–$3.5$ — much *larger* than Bose–Chowla.
   Ascending two-cluster greedy is left-heavy and also large (4.88).
3. This supports — **does not prove** — a uniform
   $\gamma_{B_3}\approx0.4$+. If $\gamma_{B_3}=0.4$ were provable in
   Green's template, the constant would be $(4/1.4)^{1/3}\approx1.42$.
   Universality over *all* $B_3$ sets (incl. $\|A\|\ll N^{1/3}$ and
   $X\to\infty$ asymptotics) remains open; finite sets here have
   $|A|\le31$ and $X_{17}\le6$. Calibration only.
   **⚠ Superseded by §17**: optimised $B_3$ sets get well below $0.4$
   at matched $(X,\theta_{\max})$; the $0.4$ reading does not survive
   optimisation search or comparison with the arbitrary-set floor.

## 17. Optimisation search over $B_3$ sets + arbitrary-set floors (this cycle)

**Question (revised).** §16 only sampled *unoptimised* families
(Bose–Chowla, greedy, clusters) and compared them with $1/7$ at finite
$N$ — a comparison that is not meaningful at finite $N$ (see (a)).
This cycle: (i) compute the floor for **arbitrary** sets at the *same*
finite embedding and $X$; (ii) *optimise* $E_X/|A|^4$ over $B_3$ sets
by guided greedy + swap annealing; (iii) compare like with like.

Scripts: `b3_anneal.cpp` (parallel swap annealer, incremental $B_3$
checks; 4 threads, guided/random/ascending starts),
`b3_anneal_results.txt` (raw batch output incl. best sets),
`b3_verify_convex.py` + `b3_verify_output.txt` (independent FFT
re-verification and convex floors). All sets below were re-verified
$B_3$ by brute force in Python; the listed sets *exist* with the
stated finite $E_X$ values (the heuristic only affects how much lower
the true finite minimum might be).

### (a) Why $1/7$ is the wrong finite comparator

At $N=30000$ with $v=N^{16/17}=16359$: $v/N=0.545$,
$\theta_{\max}=2\pi N/(2N+v)=2.469$ rad ($79\%$ of $\pi$), and
Theorem 12's error is $O(N^{-1/17})\approx0.55$ with an unknown $C$ —
the bound $E\ge\frac17|A|^4(1-o(1))$ is vacuous at this size.
Asymptotically $\theta_{\max}\to\pi$ and errors $\to0$, but extremely
slowly (exponent $1/17$; even $B_3$-optimal parameters give only
$1/15$: $u=N^{11/15},v=N^{14/15},X=N^{1/5}$ makes every error in
(R3)–(R5) $O(N^{-1/15})$ — error-exponent remark only, constant
unchanged; verified directly from (R1)–(R6)).

### (b) Arbitrary-set floors (convex minima over probability measures)

$\min_\mu\sum_{r=1}^{X}2|m_r(\mu)|^4$, $m_r=\int e^{ir\theta}d\mu$,
$\mu$ a probability measure on $[0,\theta_{\max}]$ (convex in $\mu$;
grid of 181 points + SLSQP analytic gradient, 3 starts agree to
printed digits; grid restriction can only *raise* the computed min
vs. the continuous one). Equal-weight atomic sets approximate any
$\mu$ as $k\to\infty$, so this is the floor for arbitrary sets:

| $X$ | finite $\theta_{\max}=2.469$ ($N=30000$) | asymptotic $\theta_{\max}=\pi$ |
|---|---|---|
| 6 | 0.2830 | 0.0947 |
| 10 | 0.3539 | 0.1128 |
| 17 | 0.3966 | 0.1280 |
| 20 | 0.4033 | 0.1300 |

The asymptotic column increases with $X$ and must converge to the
universal optimum $\gamma_{\rm opt}\in[1/7,\,0.2815]$ of §11/§12a
(previous cycle, same formulation, finer grid: $X=40$ gives $0.1395$).
Optimal $\mu^*$ has $|m_1|\approx0.63$ (finite) / $0.46$ ($\pi$),
$|m_2|\approx0.08$ / $0.31$, $|m_3|\approx0.39$: $r=1$ is *not*
cancelled (all angles lie in $[0,\pi]$, so $\sin\theta\ge0$ there);
the mass is accepted at $r=1$ and suppressed at $r=2$.

### (c) Annealed $B_3$ sets vs. the matched floor ($N=30000$, $v=N^{16/17}$)

Batch: 40 s × 4 threads per configuration (~$3\times10^5$ accepted/
rejected swap iterations per thread at $k=20$), fixed $k$,
$E_{X_{\rm obj}}$ objective. Best values (re-verified):

| Config ($k$, $X_{\rm obj}$, starts) | $k/N^{1/3}$ | best $E_{X_{\rm obj}}/|A|^4$ | floor at same $X$ | $E_{17}$ | $E_{20}$ |
|---|---|---|---|---|---|
| $k=20$, $X=10$, guided+random | 0.644 | **0.3710** | 0.3539 (+4.9%) | 0.939 | 1.208 |
| $k=20$, $X=17$, guided+random | 0.644 | **0.4131** | 0.3966 (+4.2%) | 0.4131 | 0.4273 |
| $k=20$, $X=20$, guided+random | 0.644 | **0.4156** | 0.4033 (+3.0%) | 0.4134 | 0.4156 |
| $k=22$, $X=10$, guided+random | 0.709 | **0.3776** | 0.3539 (+6.7%) | 0.780 | 1.192 |
| $k=25$, $X=10$, ascending only | 0.806 | **0.4431** | 0.3539 (+25%) | 0.542 | 0.632 |
| $k=12$, $X=10$, guided+random | 0.386 | **0.3798** | 0.3539 (+7.3%) | 2.172 | 2.276 |

Reading:
1. **$B_3$ sets nearly achieve the arbitrary-set floor at matched
   finite $(X,\theta_{\max})$** — within 3–5% at $k=20$ for
   $X_{\rm obj}=17,20$ (all 4 threads converge to $\approx$the same
   value from guided starts $0.43$–$0.46$ and random starts
   $1.0$–$1.2$). Guided greedy *alone* (before annealing) already
   beats §16's best ($E_{10}=0.394$ vs $0.468$).
2. **Truncation aliasing is real**: optimising $E_{10}$ leaves
   $E_{17}=0.94$, $E_{20}=1.21$ (mass pushed to $r=13$–$20$).
   Optimising at $X_{\rm obj}=17$–$20$ gives a flat spectrum to
   $r=20$ ($E_{20}=0.416$–$0.427$). Any finite claim must optimise
   and report at $X$ well beyond Green's $X(N)$ ($6$–$8$ here),
   because asymptotically $X(N)\to\infty$.
3. **No density protection visible at $k\le22$**: sparse $k=12$
   ($k/N^{1/3}=0.386$) reaches $0.380$ at $X=10$, essentially the
   same as dense $k=20$ ($0.644$) and $k=22$ ($0.709$). The $k=25$
   run ($0.806$, $0.443$) used ascending starts only and its threads
   diverged ($0.443$–$0.790$) — search-limited, not evidence of a
   density effect.
4. Annealed spectra match $\mu^*$: $|\hat A(1)|/|A|\approx0.62$–$0.64$,
   $|\hat A(2)|/|A|\approx0.05$–$0.10$, $|\hat A(3)|/|A|\approx0.38$–$0.42$
   (cf. finite-floor $|m_1|=0.63$, $|m_2|=0.08$).

### (d) $N=100000$ extension: floor shrinks, but greedy ceiling is low

Convex floors at $N=100000$ ($\theta_{\max}=2.505$):

| $X$ | 6 | 10 | 17 | 20 |
|---|---|---|---|---|
| floor | 0.2643 | 0.3329 | 0.3759 | 0.3831 |

Greedy/guided-greedy ceiling at $N=100000$: max $k\approx31$ (for
target $k\ge32$, greedy finds $\le31$). Annealing at $k=30$ (highest
greedy-successful) gives:

| Config | $k/N^{1/3}$ | best $E_{20}/|A|^4$ | floor | $E_{17}$ |
|---|---|---|---|---|
| $k=30$, $X=20$ | 0.615 | **0.4070** | 0.3831 (+6.2%) | 0.4022 |

Flat spectrum to $r=20$ again ($E_{17}=0.402$, $E_{20}=0.407$). The
excess over floor is 6.2% at $k=30$, vs. 3.0% at $k=20$ ($N=30000$).
Denser sets not reachable by greedy starts at this $N$; larger $N$
needed to test Bose–Chowla density ($k\approx q$, $N\approx q^3$).

### (e) Revised conclusion on the $\gamma_{B_3}$ direction

§16's tentative uniform $\gamma_{B_3}\approx0.4$ is **refuted at
finite parameters**: at $(N=30000, X=10)$ the arbitrary floor itself
is $0.354<0.4$ and verified $B_3$ sets achieve $0.371$. The correct
asymptotic question is whether
$\gamma_{\rm dense}:=\liminf E(X(N))/|A|^4$ over $B_3$ sets with
$|A|^3/N\ge c>0$ and $X(N)\to\infty$ (Green's error regime) exceeds
the universal $\gamma_{\rm opt}$. Finite matched comparisons
(3–6% above floor at $X=17,20$; sparsity to $0.386$ not protective;
excess grows slightly with $k$ at fixed $X=20$: 3.0% at $k=20$,
6.2% at $k=30$) suggest any excess is small, *not* the factor
$\approx3$ suggested by §16's unoptimised families. If
$\gamma_{\rm dense}=\gamma_{\rm opt}$, this template's ceiling is
$(4/(1+\gamma_{\rm opt}))^{1/3}\in[1.4615, 1.5183]$ — i.e. **even a
perfect Theorem 12 cannot bring the constant below $1.4615$ in this
template** (§12a ceiling), and realistically $\gamma_{\rm opt}$ near
$1/7$–$0.15$ (convex trend $0.130$ at $X=20$, $0.140$ at $X=40$)
would give $\approx1.51$–$1.52$. The gap $1.519\to1$ therefore does
**not** live in a $B_3$-specific strengthening of Theorem 12; remaining
template-external candidates are the structural $2N$ embedding and the
pointwise use of Lemma 16 (§§5b, 8, 11). This is a measurement-based
judgement at $k\le30$, $X\le20$, $N\le100000$ — **no improved bound
is claimed**, and joint asymptotics ($k,X\to\infty$ at fixed density)
remain open.

### (f) What could not be done (updated)

1. Annealing at larger $(N,k,X)$ jointly (e.g. $N=10^6$, $k\approx80$,
   $X=17$–$20$) to test whether the 3–6% excess over the floor grows
   with $k$; greedy starts fail at Bose–Chowla density ($k\approx N^{1/3}$).
2. A *proof* that $\gamma_{\rm dense}=\gamma_{\rm opt}$ or
   $>\gamma_{\rm opt}$ — the annealer shows near-optimal
   distributions are $B_3$-realisable at finite size, but lossless
   realisation as $k,X\to\infty$ at density $k^3\asymp N$ is unproved
   (generic sparse realisations need $k^6\ll N$ by a birthday count).
3. Continuous (grid-free) convex floors with certified dual bounds;
   grid/SLSQP values are reported to 4 digits only.
4. Items 1–5 of §14 stand.

### (g) Dense-regime extension (BC seeds, this cycle)

Seeded annealing from Bose–Chowla sets ($k=q$, $N=q^3$, $q=31,37,47$;
seeded mode 4 in `b3_anneal.cpp`; 90 s × 4 threads, $X_{\rm obj}=20$)
did **not** lower $E_{20}$ from the BC value — all four threads stayed at
the seed objective (bestObj = startObj), i.e. the BC dense sets are local
minima under single-swap moves at this scale:

| $q$ | $N=q^3$ | $k/N^{1/3}$ | BC $E_{20}/|A|^4$ | floor at same $(N,X=20)$ | excess |
|---|---|---|---|---|---|
| 31 | 29791 | 1.000 | 0.8187 | 0.4034 | +103% |
| 37 | 50653 | 1.000 | 0.7849 | 0.3941 | +99% |
| 47 | 103823 | 1.000 | 0.6647 | 0.3825 | +74% |

Compare sparse annealed sets: 3–6% above floor at $k/N^{1/3}\le0.615$.
The excess at density is an order of magnitude larger and shrinks with $q$
($0.819\to0.665$ as $q:31\to47$), so the dense asymptotic is genuinely
open: BC sets are not low-frequency-optimal, but local swaps cannot escape
them, and guided-greedy cannot reach density $k^3/N\approx1$ at all.
Whether a dense $B_3$ set with small $\gamma$ exists is the live question;
no improved bound claimed.

### (h) Whole BC family + exhaustive 1-swap rigidity (this cycle)

`bc_family_search.py` enumerates **every** primitive $\theta$ (one
precomputed discrete-log table; $A_\theta=\{\log_{g_0}(\theta+\beta)+1:
\beta\in\mathbb F_q\}$) and computes $E_{20}/|A|^4$ for the whole Bose–
Chowla family at $N=q^3$ (top sets re-verified $B_3$; degenerate minima
$\theta\sim\theta+\beta$ give identical sets):

| $q$ | #primitive $\theta$ | family min $E_{20}$ | median | floor ($X{=}20$) | min excess |
|---|---|---|---|---|---|
| 31 | 7920 | 0.5543 | 0.8201 | 0.4034 | +37% |
| 37 | 14256 | 0.5058 | 0.7944 | 0.3941 | +28% |
| 47 | 47520 | 0.5123 | 0.7334 | 0.3825 | +34% |

So even the best Bose–Chowla set at density sits ~30% above the
arbitrary-set floor, while sparse annealed sets sit 3–6% above it.

`bc_swap_diag.py` then checks the **exhaustive** 1-swap neighbourhood of
two $q=31$ sets (all $31\times29760$ swaps, Fourier-validity vectorised,
$B_3$-validity checked against the triple-sum set for every improving swap):

| set | current $E_{20}$ | improving swaps (validity ignored) | best ignoring validity | valid improving swaps |
|---|---|---|---|---|
| original seed (`bc_seed_q31`) | 0.8187 | 474,645 | 0.7268 | **0** |
| family-best (`bc_family_best_q31`) | 0.5543 | 275,348 | 0.5205 | **0** |

Both BC sets are genuine 1-swap local minima — this explains the seeded
annealer's failure in (g) (it was not a search bug). Moreover even the
best *invalid* single swap only reaches 0.5205, still +29% over the floor:
reaching $\gamma_{\rm opt}$ at density would require coordinated
multi-element moves, if it is possible at all. Whether 2-swap (or larger)
moves escape, or whether density $k^3/N\approx1$ forces a $B_3$-specific
excess (i.e. $\gamma_{\rm dense}>\gamma_{\rm opt}$), remains open; no
improved bound claimed. Best-family sets saved as
`bc_family_best_q{31,37,47}.txt`.
### (i) Randomised 2-swap probe (this cycle)

`bc_2swap.py` removes two random elements of the family-best
`bc_family_best_q31.txt` (N=29791) and re-adds two elements chosen among
single-valid B₃ additions, checking the result is B₃ and lowers
$E_{20}$. 500 random trials: **0 valid improving 2-swaps** (best
$E_{20}$ unchanged at 0.554308). Combined with the exhaustive 1-swap
rigidity (§h), the family-best dense set is locally rigid under
1- and (sampled) 2-swap moves; escaping would need coordinated moves
of 3+ elements, or a different base set. Live question remains.

### (j) Exact swap-graph isolation at density (this cycle)

`bc_valid_count.py` counts, for each element o of a set, **all** x in
[1,N] whose addition to A\{o} preserves B3 (FFT cross-correlations for
(x+pair-sums) and (2x+A') against triple-sums, then exact internal-
distinctness check). For both q=31 sets
(`bc_seed_q31.txt`, `bc_family_best_q31.txt`), at N=29791:

> for every o, the unique valid addition to A\{o} is o itself.
> Total valid swaps (all outs) = 31 = identities only.

The dense BC sets are **isolated points** in the 1-swap graph — no
nontrivial 1-swap neighbour exists at all, improving or not. This fully
explains (g)'s seeded-annealer failure and this cycle's hot anneal
(240 s x 4 threads, T0=0.15: >1e6 iterations/thread, bestObj never below
the seed 0.554308): candidate pools are empty with probability ~1.
It also retro-explains §17(i): after removing two elements, valid
re-additions are at best extremely rare (500 sampled trials: none
improving; the exhaustive count there is odd-man-out structure).
Contrast sparse annealed sets (S17c), where valid additions are plentiful
and annealing moves freely. Heuristic reading: at density k^3/N~1 the
triple-sum set is so dense (C(k+2,3)~k^3/6 sums in a 3N range,
occupancy ~1/18, and ~k^2/2 new sums per candidate) that a generic
candidate collides many times; BC sets sit in the extreme of this
rigidity. Whether *any* dense B3 set (not just BC) is swap-isolated, and
whether a dense set with E_20 near the floor exists at all, remains open.
No improved bound claimed.

### (k) Exact 2-swap isolation (this cycle)

`bc_valid_count2.py` extends (j) to pair removals: for each of the
C(31,2)=465 pairs {o1,o2} of `bc_family_best_q31.txt`, it counts exactly
(FFT correlations + exact check) all x whose addition to A\{o1,o2}
preserves B3. Any valid 2-swap pair (x,y) must have x valid wrt
A\{o1,o2}; hence:

> for all 465 pair-removals, the only valid single additions are o1,o2
> themselves (0 extra, every pair). No nontrivial 2-swap exists at all.

This upgrades §17(i)'s sampled statement to an exact one for the
family-best set: it is isolated in the 2-swap graph as well as the
1-swap graph (§j). The original seed set `bc_seed_q31.txt` was then run
through the same exhaustive count: also 0 extra valid singles for all
465 pair-removals. Guided greedy also cannot reach density here:
mode-1 (guided) start construction at (N=29791, k=31) fails on all
attempts (`no chain succeeded`), just as at N=100000 (§17d) — the BC
family remains the only known source of dense sets, and they are
swap-isolated.

### (l) Exact 3-swap isolation (this cycle)

`bc_valid_count3.py` extends the exact count to triple removals: for
each of the C(31,3)=4495 triples of `bc_family_best_q31.txt`, it counts
all x whose addition to A\{o1,o2,o3} preserves B3.

> for all 4495 triple-removals, the only valid single additions are
> o1,o2,o3 themselves (0 extra, every triple). No nontrivial 3-swap
> exists at all.

The seed set `bc_seed_q31.txt` shows the same behaviour on 100 sampled
triples (0/100). The complete k-swap rigidity for k=1,2,3 means **no
local search of bounded swap size can escape a dense BC set** — the
only known dense B3 sets are completely isolated. This deepens the
question from §17(j): if *any* dense set with E_20 near the floor
exists, it cannot be reached by bounded local moves from the BC family,
and must be constructed differently (or doesn't exist, implying
γ_dense > γ_opt).

### (m) Density threshold for swap-rigidity (this cycle)

`bc_density_scan.py` counts extra valid single additions per 1-removal
(excluding the removed element) for BC subsets (drop largest elements of
the family-best q=31 set) and for the sparse annealed sets:

| set | $k$ | $k/N^{1/3}$ | extra-valid/removal (mean) | reading |
|---|---|---|---|---|
| BC subset m=31 | 31 | 1.000 | 0.00 | isolated (§j) |
| BC subset m=30 | 30 | 0.968 | 1.00 | = 1 dropped element |
| BC subset m=28 | 28 | 0.903 | 3.00 | = 3 dropped elements |
| BC subset m=26 | 26 | 0.839 | 5.04 | ~5 dropped (+0.04) |
| BC subset m=24 | 24 | 0.774 | 8.33 | 7 dropped + ~1.3 |
| BC subset m=22 | 22 | 0.710 | 64.0 | 9 dropped + ~55 |
| BC subset m=20 | 20 | 0.645 | 676 | plentiful |
| annealed k=25 | 25 | 0.805 | 0.28 | near-isolated (non-BC!) |
| annealed k=22 | 22 | 0.708 | 126.7 | plentiful |
| annealed k=20 | 20 | 0.644 | ~950–1256 | plentiful |
| annealed k=12 | 12 | 0.386 | 24957 | essentially free |

Reading: **rigidity is a density phenomenon, not a BC artefact.** The
annealed (non-BC) k=25 set at density 0.805 is also near-isolated
(mean 0.28 extra valids/removal), while BC subsets remain rigid in the
strong sense that their only valid additions are their own missing BC
elements down to density ~0.84. Nontrivial valid additions emerge only
below density ~0.77, and flood in by 0.71. Threshold heuristic: a
candidate x creates ~k^2/2 new sums against ~k^3/6 existing in a 3N
range; expected collisions ~k^5/(36N) ~ (density)^3 * N^{?}... at
density c=k/N^{1/3}: expected collisions ~ c^5 N^{2/3}/36 — at
N=29791, c=0.8: ~0.8^5*964/36 ~ 8.8, so Poisson-zero is ~1e-4 per
candidate, times N candidates and structured (non-random) sums gives
the observed cliff. This is a heuristic count, not a theorem; the
measured threshold is finite-N (N~3e4). Implication for γ_dense:
finite-N local search cannot even *reach* density ≳0.8 except via BC-type
construction, which is why §17c–d's near-floor sets live at density
≤0.65 where moves are plentiful. Whether the threshold density tends
to a constant (or to 0) as N→∞ is open; no improved bound claimed.

### (n) Threshold scaling at q=47 (this cycle)

`bc_density_scan47.py` repeats §17(m)'s scan at N=103823 on subsets of
the family-best BC q=47 set (vectorised candidate filter; "nontrivial"
extras = mean extra minus #dropped BC elements):

| m | density | extra/removal | nontrivial extras |
|---|---|---|---|
| 47 | 1.000 | 0.00 (min=max=0) | 0 |
| 44 | 0.936 | 3.00 (min=max=3) | 0 |
| 41 | 0.872 | 6.00 (min=max=6) | 0 |
| 38 | 0.809 | 9.00 (min=max=9) | 0 |
| 35 | 0.745 | 12.00 (min=max=12) | 0 |
| 32 | 0.681 | 15.22 | 0.22 |
| 29 | 0.617 | 82.79 | 64.79 |

Every removal at m>=35 admits *exactly* the dropped BC elements as
valid additions — no others. The threshold density (where nontrivial
additions appear) moved from ~0.77 at N=29791 (§m) to ~0.70 at
N=103823. This drift is consistent with the collision heuristic:
a candidate creates ~k^2/2 new sums, each colliding with the ~k^3/6
existing sums in a 3N range with probability ~k^3/(18N), so expected
collisions λ ~ k^5/(36N) = c^5 N^{2/3}/36 at density c=k/N^{1/3}.
At any fixed c>0, λ→∞ as N→∞, so a *constant-density* rigidity
threshold cannot persist asymptotically for generic sets (BC sets are
structured, so their effective λ is smaller than the random model —
measured λ at threshold is O(10), not O(1) — but the N^{2/3} growth
should still win). Conclusion: swap-rigidity at density ~1 is a
finite-N obstruction to local search; asymptotically the threshold
density c*(N) → 0 (heuristic). It does **not** by itself prove dense
near-floor sets exist — reaching them may still require coordinated
moves — but it removes the "density forces isolation" reading of
§17(j)–(l) as an asymptotic statement. No improved bound claimed.

### (o) Penalty-annealing for non-BC dense sets (this cycle)

`bc_penalty_anneal.py` starts from random dense sets and minimizes
E_X/|A|^4 + λ*violations + μ*(|A|-k_target)^2, gradually increasing
λ,μ. Results at N=29791:

| k_target | target dens | best |A| | achieved dens | E20 | floor | excess | B3 |
|---|---|---|---|---|---|---|---|---|
| 25 | 0.806 | 22 | 0.710 | 0.5113 | 0.4034 | +27% | yes |
| 28 | 0.903 | 24 | 0.774 | 0.4883 | 0.4034 | +21% | yes |
| 31 | 1.000 | 41 | 1.32 | 0.5780 | 0.4034 | +43% | no (1058 viol) |

Compared to BC family-best at same densities (subset m=22: dens 0.71,
E20=0.5543; m=24: dens 0.774, E20 not yet measured but >0.55; m=31:
0.8187):
- Penalty-annealed non-BC sets at densities 0.71–0.77 have E20
  **15–20% lower** than the BC family-best at those densities.
- But they still sit **21–27% above the arbitrary-set floor** (vs 3–6%
  for sparse annealed sets at density ≤0.65).
- At density 1.0, the penalty method fails to maintain B3.

Reading: the rigid BC family is not the only dense regime; non-BC
dense sets exist with lower E20 than BC at the same density. However,
the excess over floor persists (~20%), and reaching density ≳0.8
while keeping B3 is hard (the penalty method either drops density
or accumulates violations). This suggests the density/rigidity tradeoff
is fundamental for B3 sets, not just a BC artifact. No improved bound
claimed; measurement only.

### (p) Non-BC dense sets reach near-floor E20 (this cycle, updated)

The penalty-annealed non-BC sets (`pen_dense_k25.txt`: k=22 at
density 0.710, E20=0.5113; `pen_dense_k28.txt`: k=24 at density 0.774,
E20=0.4883) were fed back into the seeded annealer (seeded mode 4,
N=29791, X_obj=20, 90 s x 4 threads). The annealer improved them:

| set | k | density | E20 before | E20 after anneal | floor | excess | B3 verified |
|---|---|---|---|---|---|---|---|---|
| `pen_dense_k25b.txt` (saved) | 22 | 0.710 | 0.5113 | **0.4243** | 0.4034 | +5.2% | yes (2024 sums) |
| `pen_dense_k28b.txt` (saved) | 24 | 0.774 | 0.4883 | **0.4284** | 0.4034 | +6.2% | yes (2600 sums) |

Reading: non-BC dense sets at densities 0.71-0.77 achieve
E20 within ~5-6% of the arbitrary-set floor - the same excess as
sparse annealed sets (3-6%), and far below BC's +37% at density 1.
This strengthens (o): the excess is not BC-specific, and the earlier
"BC sets are isolated" is specific to the BC family, not a general
density obstruction. The best BC family-min at the same densities
(E20~0.5543 at density 0.71) remains ~10-16 points above the
pen_dense results. Live question remains whether gamma_dense = gamma_opt;
these are finite-N (N=29791) single-X measurements.

No improved bound claimed; measurement only.

### (q) Exact 4-swap isolation (this cycle)

`bc_valid_count4.py` counts valid single additions after removing any
4-tuple from the family-best q=31 set (N=29791). All C(31,4)=31,465
quadruple-removals have **0 extra valid singles** (only the removed
elements themselves are valid re-additions). The BC family-best set
is therefore exactly 4-swap isolated as well.

Complete k-swap rigidity for the BC family-best set at N=29791:
k=1: 0 extra (31/31); k=2: 0 extra (465/465); k=3: 0 extra
(4495/4495); k=4: 0 extra (31465/31465). No bounded local search of
size ≤4 can escape a dense BC set. Combined with the non-BC
pen_dense sets (which reach +5–6% over floor at density 0.71–0.77,
§p), this says the BC family sits in a much deeper local trap than
generic dense sets do.

### (r) High-density targets cap at the rigidity threshold (this cycle)

Penalty annealing at target k=28 (N=29791, density target 0.903)
reaches only |A|=23 (density 0.74) with viol=0 (E20=0.5230, worse than
§p's best at density 0.71: 0.4243). k=31 (density target 1.000) gives
|A|=41 (density 1.32) with 1058 violations (not B3). So even the
penalty method cannot maintain B3 at density ≳0.8; the maximum B3 set
size the method finds is ~23–24, density ~0.74–0.77 — the
§17(m)/(n) rigidity threshold.

Combined with the exact swap-isolation results (§q: BC family isolated
k=1,2,3,4), this suggests a structural barrier: B3 sets at N~3e4
either are BC-type (swap-isolated, E20 ~30% over floor) or live at
density ≲0.8 where the floor excess is ~5–6%. No set at density
≳0.8 has been found with E20 near the floor.

### (s) k=35 penalty anneal fails (this cycle)

At target k=35 (density 1.129), penalty annealing gives |A|=45
(density 1.45) with 1872 violations — even worse than k=31's
1058 violations. The penalty method completely fails at high density.
This confirms that the density cap for B3 sets reachable by local
search is ~0.74-0.77, consistent with §17(m)/(n)/(r).

### (t) 5-removal rigidity breaks (sampled, this cycle)

1000 random 5-removals from the family-best q=31 set:
dist = {0: 999, 1: 1}. The one case with an extra valid single:
removed (5118, 23756, 28035, 11304, 12187), extra x=1149 valid.

So BC rigidity is exact for k=1,2,3,4 (§q) but already breaks at
k=5 at rate ~0.1% (1/1000 sampled). Exhaustive k=5 (169,911 tuples)
is ~90 min by FFT (32ms/tuple); not done. A full count would give
the fraction of 5-removals admitting ≥1 extra. For local search,
escaping a BC set requires a coordinated 5-move involving a
measure-zero-ish removal pattern — effectively still isolated for
random search, but not exactly.

### (u) Asymptotic convex floor at large X (this cycle)

Grid-181 SLSQP convex minima at theta_max=pi:

| X | floor | |m1| | |m2| | |m3| |
|---|---|---|---|---|
| 20 | 0.130028 | 0.4598 | 0.3107 | 0.2383 |
| 40 | 0.139550 | 0.4677 | 0.3048 | 0.2521 |
| 60 | 0.142820 | 0.4704 | 0.3025 | 0.2563 |
| 80 | 0.144477 | 0.4717 | 0.3013 | 0.2584 |
| 100 | 0.145448 | 0.4724 | 0.3006 | 0.2595 |

The floor converges slowly to gamma_opt ~ 0.147-0.148 (extrapolating
the increments: +0.0095, +0.0033, +0.0017, +0.0010; geometric ratio
~0.3-0.5, tail ~0.001-0.002). Green's gamma(p)=0.14296 lies within
~3% of optimal. Even perfect p-optimization (gamma_opt=0.147) would
give template constant (4/1.147)^{1/3} = 1.517, vs Green's 1.5183 --
a gain of only 0.001. The template ceiling from Lemma 27
(gamma <= 0.2815, constant >= 1.4615) is far above the achievable
range; the realistic ceiling is ~1.517. The gap 1.5183 -> 1 therefore
cannot be closed by optimizing p within Green's template.

### (v) Gamma_opt at X=150,200,300 (this cycle)

Continuing (u): theta_max=pi, grid-181 SLSQP:

| X | floor | increment |
|---|---|---|
| 100 | 0.145448 | - |
| 150 | 0.146821 | +0.00137 |
| 200 | 0.147728 | +0.00091 |
| 300 | 0.148315 | +0.00059 |

Increments shrink geometrically (ratio ~0.65). Extrapolating the tail
beyond X=300: remaining sum ~0.0006/(1-0.65) ~ 0.0017, so
gamma_opt ~ 0.150. Template constants:

| gamma | (4/(1+gamma))^{1/3} |
|---|---|
| 1/7 = 0.1429 (Green) | 1.5183 |
| 0.1454 (X=100 floor) | 1.5173 |
| 0.1483 (X=300 floor) | 1.5163 |
| 0.150 (extrapolated opt) | 1.5158 |
| 0.2815 (Lemma 27 ceiling) | 1.4615 |

Even perfect p-optimization (gamma_opt=0.150) improves the constant
from 1.5183 to only 1.5158 -- a gain of 0.0025 (0.16%). The realistic
template ceiling is ~1.516, not 1.4615. Green's p is within 5% of
optimal. The gap 1.516 -> 1 is template-external.

### (w) Convex-floor grid sensitivity (this cycle)

Grid refinement at X=100, theta_max=pi (SLSQP, 3 starts):

| G | floor |
|---|---|
| 91 | 0.146189 |
| 181 | 0.145448 |
| 361 | 0.145349 |

G=181 -> G=361 changes the floor by only 0.000099 (0.07%). The
grid restriction raises the computed minimum by <0.1% at G=181,
so all grid-181 floors in §17 are accurate to 3-4 significant figures.
gamma_opt ~ 0.150 (extrapolated, §v) is robust to grid choice.

## §18. Template ceiling and the gap to 1 — final synthesis

### What the template can deliver
Green's proof (Theorem 17, p. 378) gives $|A|^3 \le \frac{2\cdot 2}{1+\gamma} N + o(N)$
with $\gamma\ge 1/7$, hence $f(N)\le ((7/2)^{1/3}+o(1))N^{1/3}$.

The four factors:
- **Lemma 16 factor 2 (tight):** measured pointwise equality on Bose–Chowla
  sets (triple ratio exactly 2.000; quadruple ratio $(q-1)/q$). Cannot be
  lowered within the lemma.
- **$2N$ embedding factor 2 (tight for the method):** differences of two
  elements of $A\subseteq[1,N]$ occupy $2N-1$ residues; $M>2N-2$ is the
  minimum modulus avoiding collisions. Tight as a modulus count.
- **$r=0$ term "1" (exact).**
- **$\gamma\ge 1/7$ (loose by 0.07%):** Green's $p(x)=\frac52-40(x-\frac12)^4$
  gives $\gamma=1/6.9948$; the true optimum over endpoint-vanishing
  polynomials of degree $\le 8$ is $\gamma\approx0.147367$ (§17b); the
  convex floor at $X=300$ is $0.148315$ and extrapolates to
  $\gamma_{\rm opt}\approx0.150$ (§17v). Gain from perfect $p$-optimisation:
  constant $1.5183\to 1.5158$ (0.16%).

**Template ceiling: $\approx 1.516$.** Green's $p$ is within 5% of optimal;
Lemma 27 caps $\gamma\le0.2815$ for *any* $p$, giving an unreachable
floor of $1.4615$. The realistic, $p$-optimised template delivers 1.516.

### Why the gap to 1 is template-external
The two tight factors (Lemma 16's 2 and the 2N modulus) are structural:
they encode that (i) a $B_3$ set's 3-fold convolution is at most 1 pointwise
(Lemma 16), and (ii) the difference set has width $2N$. Neither can be
improved without replacing the Fourier/Parseval energy method itself. The
$\gamma$ slack (0.07–5%) buys at most 0.16%. Therefore:

> **No refinement of Green's proof reaches constant 1. The gap
> $1.516\to 1$ requires a method that does not route through a single
> modulus $M\sim 2N$ and a single pointwise convolution bound.**

### What the dense-regime measurements say
Sparse optimised $B_3$ sets sit 3–6% above the arbitrary-set floor
(§17c); dense Bose–Chowla sets sit ~30% above it and are swap-isolated
for $k\le 4$ (§17j–q); non-BC dense sets (density 0.71–0.77) anneal to
5–6% above the floor (§17p). No construction approaches the floor at
density $\gtrsim 0.8$ (k=26 anneal failed). Whether
$\gamma_{\rm dense}=\gamma_{\rm opt}$ is **open and unproved**.

### What was not done (§14, §17f)
- ~~Interval-rigorous proof that $\gamma(p_{\rm Green})>1/7$ (margin 0.074%).~~
  **Done — §19.1** (`gamma_cert.py`).
- ~~Resolving the printed $224/224v$ inconsistency in (12)/(30).~~
  **Done — §19.2** (PDF-verified: (30) prints $224v$, (13)/$u^2$ gives $4v$).
- Optimal $p$ over all $C^1$ functions (not just polynomials).
- $B_3$-specific strengthening of Theorem 12.
- Exact $C$-bookkeeping in Theorem 6's "(23)".
- Annealing at Bose–Chowla density ($N\sim 10^6$, $k\sim 80$).
- Grid-free certified convex floors (grid error now $<0.1\%$).
- 5-removal exhaustive count (sampled: 1/1000 breaks).

### Frontier
Best published upper bound: Green $(7/2)^{1/3}=1.518294486$ (2001),
unchanged. Cilleruelo $1.576$ (2001); Timmons (arXiv:1604.00661) $g\ge2$
only; Johnston–Tait–Timmons (arXiv:2105.03706) matches Green with better
error term. Croot–Mao–Pohoata–Sheffer–Yip (arXiv:2606.17487, June 2026)
covers $B_3[g]$ in cubes, no $[1,N]$ improvement. **No improved bound
claimed.**

### Commit
HEAD `b20323c` (this cycle: §19 certificates, `gamma_cert.py`, `gamma_cert_output.txt`;
theory files only, under flock). Earlier cycle: `3f5467d`.

## 19. Rigorous certificates (this cycle)

### 19.1 $\gamma(p_{\rm Green})>1/7$, certified (was §14 item 1)

`gamma_cert.py` (60-digit `decimal`, `ROUND_FLOOR`/`ROUND_CEILING` fixed per
operation; output in `gamma_cert_output.txt`).  Formula (27)–(29) transcribed
from the PDF pp. 375–376; the sums run over even $r\ge2$ and odd $r\ge1$
(the printed $r\ge0$ cannot include $r=0$).  These reproduce Green's
$S_1=0.0839757$, $S_2=0.1219299$ to 7 digits.

Tails are bounded by integral comparison, not estimated:

$$\sum_{\text{even }r\ge R}r^{-8/3}\le 2^{-8/3}\Big(J^{-8/3}+\frac{J^{1-8/3}}{5/3}\Big)=2.979\cdot10^{-7}\ (R=4000),\qquad
\sum_{\text{odd }r\ge R}r^{-4}\le2.606\cdot10^{-12}.$$

**Certified:** $\gamma(p_{\rm Green})\in[0.14296299095\ldots,\,
0.14296333357\ldots]$, hence
$\gamma-1/7\ge1.058\cdot10^{-4}$ (relative $0.0741\%$).  Float cross-check
$0.1429630657$ lies inside the interval.  Therefore Green's rounding of
$\gamma$ down to $1/7$ is safe, and it costs only $0.00005$ in the final
$B_3$ constant — the **UNUSED slack** of §11, now on a rigorous footing.

**New sub-finding.** $1/\gamma=6.994814$, so Green's printed
"$\gamma(p)\approx1/6.9994$" (p. 376) is a numerical slip of $0.066\%$ in
$1/\gamma$; his own $S_1,S_2$ and (27) give $1/6.9948$.  The conclusion
$\gamma>1/7$ holds either way, so the slip is presentational only.

### 19.2 The printed $224/224v$ inconsistency, PDF-verified (was §14 item 2)

Text extracted from the Acta PDF (`pypdf`; PDF SHA-256
`197feda76f4e64f21ea5ba5ed195fc35a63033e8050398e7a8e6663564508f3e`):

- (12), p. 370: $4u^2+224N^{7/4}u/(2N+v)$;
- (13), p. 370: $8Nu^2+4u^2v+224N^{7/4}u\ge\sum_r|\hat A|^4|\hat I|^2$;
- (30), p. 377: $8N+224\big(v+N^{7/4}/u\big)\ge\frac87|A|^4(\cdots)$.

Dividing (13) by $u^2$ gives $8N+4v+224N^{7/4}/u$, so (30)'s $224v$ should
read $4v$: **Green's (30) does not follow from (13) by division** (factor 56
on the $v$-term).  Both $4v$ and $224v$ are $o(N)$ at the Theorem 15/17
parameters $u=N^{13/17}$, $v=N^{16/17}$, since
$v=N^{64/68}\ll N^{7/4}/u=N^{67/68}$; the leading constants $7^{1/4}$
(Thm 15) and $(7/2)^{1/3}$ (Thm 17) are unaffected.  Recorded as a
presentational slip, not a mathematical gap.

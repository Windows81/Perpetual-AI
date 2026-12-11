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

Theorem 6 (p. 372): for $f:\{1,\dots,N\}\to\mathbb R$ with $|f|:=
\sum_x f(x)=N$, $f$ viewed on $\mathbb Z_{2N+v}$, $p\in C^1[0,1]$ with
$\int_0^1 p(x)\,dx=2$, $E(X):=\sum_{0<|r|\le X}|\hat f(r)|^4$ satisfies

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
$\sum_r|\hat A(r)|^4|\hat I(r)|^2\ge\frac87u^2|A|^4(1-C(\cdots))
(1-\frac{\pi Xu}{N})^2$. **Constant: $\frac87=1+\frac17$** ("1" exact/tight;
"1/7" from $\gamma$). With (13), divided by $u^2$: (30)
$8N+224(v+N^{7/4}/u)\ge\frac87|A|^4(1-C(\cdots))$; parameters
$u=N^{13/17},v=N^{16/17},X=N^{3/17}$ give Theorem 15,
$A(4,N)\le7^{1/4}N^{1/4}(1+o(1))$.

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
  LHS $\ge\frac87u^2|A|^4(1-C(\frac vN+\frac{N^2}{v^2X}+\frac{X^2}{N}))
  (1-\frac{\pi Xu}{N})^2$.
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
| $2\|A\|^2(2N+v)/u$ | (R2) (§10) | **UNUSED** (lower-order; Green's $224$ lives here) |
| Errors $v/N,N^2/(v^2X),X^2/N,Xu/N$ | Thm 6 + Lemma 14 | **UNUSED** |
| 2 in $\gamma(p)$ def. | $\pm r$ symmetry (§5f) | Exact bookkeeping |

**Bottom line:** the gap $1.519\to1$ does not live in $p$, the $1/7$
rounding, or error terms. Remaining candidates: (i) the structural
$2N$, (ii) Theorem 12 applied to $B_3$ indicators (§12c, §16).

## 12. Numeric measurements (not proofs of bounds)

Scripts: `popt_explore.py`, `bose_chowla_test.py`, `b3_lowfreq_test.py`
(this cycle, §16).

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

## 14. What I could not do

1. Rigorous interval proof of $\gamma(p_{\rm Green})>1/7$ (margin 0.074%).
2. Resolve printed `224` in (12) and `224v` in (30) (lower-order).
3. Optimal $p$ over all $C^1$ (families cap ≈0.148; ceiling 0.2815).
4. $B_3$-specific strengthening of Thm 12 — see §16 measurements.
5. Lemma 2/16 sketches and Thm 6 "(23) after a little calculation":
   completions given; exact $C$-bookkeeping not reproducible by design.

## 15. Summary

Reconstruction complete (printed $B_4$ + completed $B_3$ derivation
§10). Accounting: $7/2=2\cdot2\cdot7/8$; Lemma-16 factor tight,
$2N$ structural, $p$-slack ≤0.002 in tested families, template floor
1.4615. Best published: Green $1.518294486$, unchanged. **No improved
bound claimed.**

## 16. Low-frequency mass of $B_3$ sets (this cycle's measurement)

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

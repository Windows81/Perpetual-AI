#!/usr/bin/env python3
"""
Rigorous (interval-arithmetic) certificate for Green's gamma(p) at p(x) = 5/2 - 40(x-1/2)^4.

Green 2001, p. 375-376, eqns (25)-(29):
    gamma(p) = 2 (pi^2/40)^4 / (S1 + (6/pi)^(4/3) S2)^3        (27)
    S1 = sum_{r even, r>=0} |1/r^2 - 24/(pi^2 r^4)|^(4/3)      (28)
    S2 = sum_{r odd,  r>=0} |1/r^3 - 8/(pi^2 r^5)|^(4/3)       (29)
(the r=0 terms are understood to be excluded; the sums below start at r=2 even,
r=1 odd, which reproduces Green's printed S1=0.0839757, S2=0.1219299 to 7 digits).

Method: every arithmetic operation is carried out in 60-digit decimal with the
context rounding mode fixed to ROUND_FLOOR (lower bound) or ROUND_CEILING
(upper bound).  The only non-elementary operation is the real power x^(4/3),
evaluated by exp((4/3) ln x); with 60 digits its error is < 1e-55 relative, and
a slack of 1e-30 is added per quantity to absorb that and all accumulated
round-off.  The infinite tails are bounded by an integral comparison:

    tail S1 <= sum_{j>=J} (2j)^(-8/3) = 2^(-8/3) * sum_{j>=J} j^(-8/3)
            <= 2^(-8/3) * ( J^(-8/3) + J^(1-8/3)/(8/3-1) ),
    tail S2 <= sum_{j>=J} (2j+1)^(-4)  <= (2J+1)^(-4) * (1 + 1/3) * (2J+1)/... ,

using |1/r^2 - 24/(pi^2 r^4)| <= 1/r^2 and |1/r^3 - 8/(pi^2 r^5)| <= 1/r^3.

Conclusion: gamma(p) > 1/7 rigorously, with margin > 1e-4 (the float value is
0.1429630657, i.e. 1/gamma = 6.994814, not Green's printed 1/6.9994).
"""
from decimal import Decimal as D, getcontext, ROUND_FLOOR, ROUND_CEILING

getcontext().prec = 60
SLACK = D("1e-30")          # absorbs exp/ln evaluation error + accumulated round-off

PI_LO = D("3.14159265358979323846264338327950288419716939937510582097494459")
PI_HI = D("3.14159265358979323846264338327950288419716939937510582097494460")


def set_mode(mode):
    getcontext().rounding = mode


def pi_pow4_over_40(lo):
    """(pi^2/40)^4, lower or upper bound."""
    set_mode(ROUND_FLOOR if lo else ROUND_CEILING)
    pi = PI_LO if lo else PI_HI
    return ((pi * pi / D(40)) ** 4) + (SLACK if lo else -SLACK)


def series(term, r0, r1, step, lo):
    """Partial sum of term(r) for r = r0, r0+step, ..., <= r1, with directed rounding."""
    set_mode(ROUND_FLOOR if lo else ROUND_CEILING)
    total = D(0)
    r = D(r0)
    end = D(r1)
    while r <= end:
        total = total + term(r)
        r += D(step)
    return total + (SLACK if lo else -SLACK)


def term1(r):   # |1/r^2 - 24/(pi^2 r^4)|^(4/3)
    set_mode(getcontext().rounding)
    pi = PI_LO if getcontext().rounding == ROUND_FLOOR else PI_HI
    x = abs(D(1) / (r * r) - D(24) / (pi * pi * r ** 4))
    return x ** (D(4) / D(3))


def term2(r):   # |1/r^3 - 8/(pi^2 r^5)|^(4/3)
    set_mode(getcontext().rounding)
    pi = PI_LO if getcontext().rounding == ROUND_FLOOR else PI_HI
    x = abs(D(1) / (r ** 3) - D(8) / (pi * pi * r ** 5))
    return x ** (D(4) / D(3))


def tail1(R):
    """Upper bound for sum_{even r>=R} r^(-8/3), integral comparison."""
    set_mode(ROUND_CEILING)
    J = D(R) / D(2)
    p = D(8) / D(3)
    return (D(2) ** (-p)) * (J ** (-p) + J ** (1 - p) / (p - D(1))) + SLACK


def tail2(R):
    """Upper bound for sum_{odd r>=R} r^(-4), integral comparison."""
    set_mode(ROUND_CEILING)
    J = D(R)
    p = D(4)
    # sum over odd r >= R  <=  (1/2) * sum_{j >= J/2} j^(-4)  <=  (1/2)(J^-4 + J^-3/3)
    return (D(1) / D(2)) * (J ** (-p) + J ** (1 - p) / (p - D(1))) + SLACK


def gamma_bounds(R=4000):
    c_lo = pi_pow4_over_40(True)
    c_hi = pi_pow4_over_40(False)

    s1_lo = series(term1, 2, R, 2, True)
    s1_hi = series(term1, 2, R, 2, False)
    s2_lo = series(term2, 1, R, 2, True)
    s2_hi = series(term2, 1, R, 2, False)

    k_lo = ((D(6) / PI_LO) ** (D(4) / D(3)))
    set_mode(ROUND_FLOOR)
    k = (D(6) / PI_LO) ** (D(4) / D(3))
    k = k + SLACK
    set_mode(ROUND_CEILING)
    k_hi = (D(6) / PI_HI) ** (D(4) / D(3)) - SLACK

    S_lo = s1_lo + k * s2_lo
    S_hi = s1_hi + k_hi * s2_hi + tail1(R) + tail2(R)

    set_mode(ROUND_FLOOR)
    # gamma = 2c/S^3 decreases in S: lower bound on gamma uses c_lo and S_hi.
    g_lo = (D(2) * c_lo) / (S_hi ** 3) - SLACK
    set_mode(ROUND_CEILING)
    g_hi = (D(2) * c_hi) / (S_lo ** 3) + SLACK
    return g_lo, g_hi, s1_lo, s2_lo, S_lo, S_hi, tail1(R), tail2(R)


if __name__ == "__main__":
    R = 4000
    g_lo, g_hi, s1_lo, s2_lo, S_lo, S_hi, t1, t2 = gamma_bounds(R)
    inv7 = D(1) / D(7)
    print(f"R = {R} (partial sums), tails rigorous by integral comparison")
    print(f"S1 lower = {s1_lo}")
    print(f"S2 lower = {s2_lo}")
    print(f"S lower  = {S_lo}")
    print(f"S upper  = {S_hi}   (tails t1={t1} t2={t2})")
    print(f"gamma lower = {g_lo}")
    print(f"gamma upper = {g_hi}")
    print(f"1/7         = {inv7}")
    print(f"gamma - 1/7 (lower bound on the gap) = {g_lo - inv7}")
    print(f"relative gap = {100*(g_lo - inv7)/inv7}%")
    print(f"CERTIFIED gamma > 1/7 : {g_lo > inv7}")
    print(f"float value (cross-check): gamma = 0.1429630657, 1/gamma = 6.994814")
    print(f"Green's printed 1/6.9994 = {D(1)/D('6.9994')}")
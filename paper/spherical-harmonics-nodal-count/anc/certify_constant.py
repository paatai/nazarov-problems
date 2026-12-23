"""Certificate for 0.00108 < c_0 < 0.00109, where

    Phi(x) = int_x^{pi/6} sqrt(1/(4 sin^2 t) - 1) dt,      Phi(theta_*) = log 2,
    c_0    = (1/(14 pi)) int_{arcsin(1/28)}^{theta_*} sqrt(1 - 1/(784 sin^2 t)) dt.

Only integers and fractions are used, and every rounding is directed; no floating point, no library beyond the standard one.
The first integrand is decreasing and the second one is increasing, so sums over the left or right end points of a partition
are upper or lower bounds.  sin t (0 < t < 1) lies between consecutive partial sums of its alternating Taylor series.
"""
from fractions import Fraction as Fr
from math import isqrt

S = 10 ** 30            # fixed-point unit: a real number x is represented by integers near x * S
H = 10 ** 5             # step 1/H of the partitions


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -((-x.numerator) // x.denominator)


def sin_bounds(i):
    """integers lo, hi with lo <= S sin(i/H) <= hi, for 0 < i/H < 1"""
    s, term = Fr(0), Fr(i, H)
    t2 = term * term
    for k in range(1, 9):                       # partial sum with 8 terms (the last one is negative): lower bound
        s += term if k % 2 else -term
        term = term * t2 / ((2 * k) * (2 * k + 1))
    return floor(s * S), ceil((s + term) * S)   # adding the next (positive) term: upper bound


def sqrt_lo(x):         # floor of S sqrt(x) for a fraction x (0 if x < 0)
    return isqrt(floor(x * S * S)) if x > 0 else 0


def sqrt_hi(x):
    return isqrt(ceil(x * S * S)) + 1 if x > 0 else 0


def log2_bounds():      # log 2 = sum 1/(k 2^k); the tail after k = 60 is at most 2^{-60}/61
    s = sum(Fr(1, k * 2 ** k) for k in range(1, 61))
    return s, s + Fr(1, 61 * 2 ** 60)


def arctan_inv(q, terms):       # bounds for arctan(1/q) from the alternating series
    s = Fr(0)
    for k in range(terms):
        a = Fr(1, (2 * k + 1) * q ** (2 * k + 1))
        s += -a if k % 2 else a
    nxt = Fr(1, (2 * terms + 1) * q ** (2 * terms + 1))
    return (s, s + nxt) if terms % 2 == 0 else (s - nxt, s)


def pi_bounds():        # Machin: pi = 16 arctan(1/5) - 4 arctan(1/239)
    a, b = arctan_inv(5, 20), arctan_inv(239, 8)
    return 16 * a[0] - 4 * b[1], 16 * a[1] - 4 * b[0]


log2, pi = log2_bounds(), pi_bounds()
sine = {i: sin_bounds(i) for i in range(3570, 52361)}


def phi_int(i, lower):  # bound for S sqrt(1/(4 sin^2 t) - 1) at t = i/H
    lo, hi = sine[i]
    return sqrt_lo(Fr(S * S, 4 * hi * hi) - 1) if lower else sqrt_hi(Fr(S * S, 4 * lo * lo) - 1)


def gap_int(i, lower):  # bound for S sqrt(1 - 1/(784 sin^2 t)) at t = i/H
    lo, hi = sine[i]
    return sqrt_lo(1 - Fr(S * S, 784 * lo * lo)) if lower else sqrt_hi(1 - Fr(S * S, 784 * hi * hi))


def show(name, ok, value):
    print(f'{name:58s} {value:.8f}   {"TRUE" if ok else "FALSE"}')
    assert ok


# 1. arcsin(1/28) lies in (0.0357, 0.0358), and 0.5235 < pi/6 < 0.5236
show('sin 0.0357 < 1/28', sine[3570][1] * 28 < S, sine[3570][1] / S)
show('sin 0.0358 > 1/28', sine[3580][0] * 28 > S, sine[3580][0] / S)
show('0.5235 < pi/6', Fr(5235, 10000) < pi[0] / 6, float(pi[0] / 6))
show('pi/6 < 0.5236', pi[1] / 6 < Fr(5236, 10000), float(pi[1] / 6))
# 2. Phi(0.0970) > log 2 > Phi(0.0972); so 0.0970 < theta_* < 0.0972
low = Fr(sum(phi_int(i, True) for i in range(9701, 52351)), S * H)          # right end points on [0.0970, 0.5235]
upp = Fr(sum(phi_int(i, False) for i in range(9720, 52360)), S * H)         # left end points on [0.0972, 0.5236]
show('Phi(0.0970) > log 2: lower bound for Phi', low > log2[1], float(low))
show('Phi(0.0972) < log 2: upper bound for Phi', upp < log2[0], float(upp))
# 3. the integral in c_0
low = Fr(sum(gap_int(i, True) for i in range(3580, 9700)), S * H)           # left end points on [0.0358, 0.0970]
upp = Fr(sum(gap_int(i, False) for i in range(3571, 9721)), S * H)          # right end points on [0.0357, 0.0972]
show('c_0 > 0.00108: lower bound for c_0', low / (14 * pi[1]) > Fr(108, 100000), float(low / (14 * pi[1])))
show('c_0 < 0.00109: upper bound for c_0', upp / (14 * pi[0]) < Fr(109, 100000), float(upp / (14 * pi[0])))
print('certified: 0.00108 < c_0 < 0.00109')

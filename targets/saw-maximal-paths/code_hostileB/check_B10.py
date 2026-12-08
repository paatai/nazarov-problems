"""Numerical check of the estimates in the proof of Theorem B10 (constructor B).
Exponent of the S5 bound: E1(n) = t ln2 + ln(sum_{j<=s} C(n+1,j)) + s ln(1/p1)   (exact binomial sum, s = floor(s_n) allowed sizes),
compared with the claimed bound s_n ln(e(n+1)/s_n) and with sqrt(n)/2.  The proof needs E1(n) + ln 2 - 3 sqrt(n) <= -2 sqrt(n),
the B2 tail 1.64 l0 x*^l0 <= e^{-3 sqrt n}, e^{-delta_1 n} <= e^{-3 sqrt n}, and 40^{-floor t} <= e^{-3t}/2.
"""
from mpmath import mp, mpf, log, sqrt, binomial, e, ceil, floor, exp
mp.dps = 40


def binsum(N, s):
    tot = mpf(0)
    for j in range(int(floor(s)) + 1):
        tot += binomial(N, j)
    return tot


def report(n, cT=mpf(1), p1=mpf('0.99'), delta1=mpf(1) / 2000):
    n = mpf(n)
    t = cT * sqrt(n) / log(n)
    s = (t + 1) / cT
    claimed = s * log(e * (n + 1) / s)
    exact = log(binsum(int(n) + 1, s)) if n < 2e6 else None
    E1 = t * log(2) + (exact if exact is not None else claimed) + s * log(1 / p1)
    need = E1 + log(2) - 3 * sqrt(n) <= -2 * sqrt(n)
    x = 8 * e * (1 - p1)
    l0 = ceil(2 * sqrt(n + 1))
    b2 = log(mpf('1.64') * l0) - log(1 / x) * l0 <= -3 * sqrt(n)
    dl = -delta1 * n <= -3 * sqrt(n)
    s14 = -floor(t) * log(40) <= -3 * t - log(2)
    ex = f"{float(exact):10.2f}" if exact is not None else "       n/a"
    print(f"n={float(n):10.3g}  t_n={float(t):7.2f}  s_n={float(s):7.2f}  sqrt(n)/2={float(sqrt(n)/2):9.2f}  "
          f"claimed s ln(e(n+1)/s)={float(claimed):9.2f}  exact ln binsum={ex}  ratio claimed/(sqrt n/2)={float(claimed/(sqrt(n)/2)):5.2f}  "
          f"S5-step ok={need}  B2-tail ok={b2}  e^(-d1 n) ok={dl}  S14 ok={s14}")


if __name__ == '__main__':
    for n in [10**3, 10**4, 10**5, 10**6, 10**7, 3.6 * 10**7, 10**8, 10**10, 10**14, 10**20]:
        report(n)

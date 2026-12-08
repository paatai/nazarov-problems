"""Constant in the one-scale inequality N(p,rho) <= Lam(a) N(p,2rho) of H4.

Lam(a) = log((2+a)/(1-a)) / log((4-a)/(2+a)), where a*rho = |x_1 - p| is the
height of the star-shapedness centre above the boundary point.
Lemma S (blind_reconstruction.md, H4) needs a > 8 tau/(1+2 tau); the variant
that applies the star-shapedness lemma in the whole ball B(p,17 rho) has a = 17 tau.
"""
from mpmath import mp, mpf, log

mp.dps = 30


def lam(a):
    return log((2 + a) / (1 - a)) / log((4 - a) / (2 + a))


def worst(a_of_tau, n=4000):
    best = mpf(0)
    arg = None
    for i in range(1, n + 1):
        tau = mpf(i) / n / 64
        val = (lam(a_of_tau(tau)) - 1) / tau
        if val > best:
            best, arg = val, tau
    return best, arg


for name, f in [("a = 8tau/(1+2tau)", lambda t: 8 * t / (1 + 2 * t)),
                ("a = 8tau", lambda t: 8 * t),
                ("a = 16tau", lambda t: 16 * t),
                ("a = 17tau", lambda t: 17 * t)]:
    c, t = worst(f)
    print(f"{name:20s}  sup_(tau<1/64) (Lam-1)/tau = {mp.nstr(c, 8)}  at tau = {mp.nstr(t, 6)}")

# rigorous elementary bound used in the text, for 0 < a <= 0.1213:
a_max = mpf("0.1213")
A_coef = mpf(1) / 2 + 1 / (1 - a_max)
B_coef = (mpf(1) / 4) / (1 - a_max / 4) + mpf(1) / 2
den = log(2) - B_coef * a_max
print("A_coef", mp.nstr(A_coef, 8), "B_coef", mp.nstr(B_coef, 8),
      "(Lam-1)/a <=", mp.nstr((A_coef + B_coef) / den, 8),
      " => (Lam-1)/tau <=", mp.nstr(8 * (A_coef + B_coef) / den, 8))

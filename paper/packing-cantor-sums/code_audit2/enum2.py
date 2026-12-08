"""Audit 2: independent pruned enumeration of P(|c + sum of digits| <= rho).

Digits come from families (S, q): S(1-q)q^j, j >= 0, each with sign -1, 0, +1 with probabilities 1/4, 1/2, 1/4.
The unprocessed digits of family (S, q) from index J on sum in modulus to at most S q^J.
Digits are processed in decreasing size; partial sums x with |x| > rho + (remaining tail) + EPS are dropped.
Returns a rigorous bracket [P(|x| <= rho - tau - EPS), P(|x| <= rho + tau + EPS)] for the final tail tau,
up to float64 rounding, which is covered by EPS (values have modulus <= 2, at most ~300 additions).
"""
import numpy as np

EPS = 1e-13


def bracket(c, fams, rho, rel_tau=1e-3, max_states=6_000_000):
    idx = [0] * len(fams)

    def tail():
        return sum(S * q ** j for (S, q), j in zip(fams, idx))

    x = np.array([float(c)])
    p = np.array([1.0])
    while True:
        tau = tail()
        if tau <= rel_tau * rho:
            break
        sizes = [S * (1 - q) * q ** j for (S, q), j in zip(fams, idx)]
        i = int(np.argmax(sizes))
        dig = sizes[i]
        idx[i] += 1
        R = tail()
        xn = np.concatenate((x - dig, x, x + dig))
        pn = np.concatenate((0.25 * p, 0.5 * p, 0.25 * p))
        keep = np.abs(xn) <= rho + R + EPS
        x, p = xn[keep], pn[keep]
        if x.size > max_states:
            tau = R
            break
    ax = np.abs(x)
    lo = float(p[ax <= rho - tau - EPS].sum())
    hi = float(p[ax <= rho + tau + EPS].sum())
    return lo, hi, tau, x.size


def E_bracket(a, b, r, lam=1.0, s=None, **kw):
    import math
    if s is None:
        s = math.log(2) / math.log(1 / a) + math.log(2) / math.log(1 / b)
    lo, hi, tau, n = bracket(0.0, [(1.0, a), (lam, b)], r, **kw)
    return lo / r ** s, hi / r ** s, tau, n

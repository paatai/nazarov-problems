"""Evaluates the explicit constants of Theorem 3 (M2) in constructor_C.md for a few p > 2.

  C_LT <= c_1(p) C_B1^{2/(p-2)} (1+kappa)^{9/8},  eps = 1/8,  a = 3/(2(p-2)),  t = 8r'/7,
  c_1(p) = (32r')^{r'} 3^{r'-1} [4^{r'} + 2^{r'} (2A_{r'})^{r'} c_p + 2^{r'+1} c_eps c_{p,eps} A_t^{r'} k_{p,a}].
Usage: python3 constants.py
"""
import math
import numpy as np


def gamma_t(t):
    return sum((k ** t - (k - 1) ** t) * 2.0 ** (-k / 2) for k in range(1, 20000))


def A_t(t):
    return 4 + 2 * gamma_t(t) ** (1 / t) * (3 + 1 / (1 - 2 ** (-1 / (2 * t))))


def ell(s, p):
    return 2 + (np.log2(1 / s) + 2) / (p - 2)


def sup_s(f):
    s = np.logspace(-300, 0, 200001)
    return float(np.max(f(s)))


def c1(p, eps=1 / 8):
    r, rp, pp = p / 2, p / (p - 2), p / (p - 1)
    a = 2 * (1 - 2 * eps) / (p - 2)
    d = a - 1 / (p - 1)
    t = rp / (1 - eps)
    cp = sup_s(lambda s: s ** (2 / (p - 2)) * ell(s, p) ** rp)
    cpe = sup_s(lambda s: s ** (2 * eps / (p - 2)) * ell(s, p) ** rp)
    ce = (1 - 2 ** (-eps * r)) ** (1 - rp)
    kpa = 2 / ((1 - 2 ** (-pp)) * (1 - 2 ** (-d)))
    br = 4 ** rp + 2 ** rp * (2 * A_t(rp)) ** rp * cp + 2 ** (rp + 1) * ce * cpe * A_t(t) ** rp * kpa
    return (32 * rp) ** rp * 3 ** (rp - 1) * br, dict(a=a, d=d, A_r=A_t(rp), A_t=A_t(t), c_p=cp, c_pe=cpe,
                                                      c_e=ce, k_pa=kpa)


if __name__ == "__main__":
    for p in (2.5, 3.0, 4.0, 6.0, 10.0):
        val, parts = c1(p)
        print(f"p={p}: c_1 = {val:.3e};  " + ", ".join(f"{k}={v:.4g}" for k, v in parts.items()))

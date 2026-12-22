"""
Curated by Paata Ivanisvili

Consistency check of Theorem 1 with a functional whose variance is known: F = nodal length L(u) of {u = 0}
on the unit sphere.  L is an invariant functional.  Published (I. Wigman, Comm. Math. Phys. 298 (2010)):
Var L(f_n) = (1/32) log n + O(1).

The shift D_L(s) = E L(f_n + s P_n(e.x)) - E L(f_n) is explicit by the one-point Kac-Rice formula:

  E L(f_n + w) = int_{S^2} phi(w(x)) E|G + grad w(x)| dsigma(x),   G ~ N(0, n(n+1)/2 * Id_2),

and E|G + m| is the mean of a Rice variable.  Theorem 1 says D_L(s)^2 / I_n(s) <= Var L(f_n) for every s.
If the constant s^8/(16 pi^2) in Theorem 2 were wrong by a factor < 1, the quotient below would exceed
(1/32) log n for large n.

Run:  OPENBLAS_NUM_THREADS=1 nice -n 10 python3 check_nodal_length.py
"""
import math

import numpy as np
from scipy.special import eval_legendre, i0e, i1e

from check_denominator import composite_nodes, kernel


def rice_mean(m, sigma):
    """E|sigma*xi + m| for a standard Gaussian vector xi of the plane, m = |shift|."""
    z = m * m / (2 * sigma * sigma)
    return sigma * math.sqrt(math.pi / 2) * ((1 + z) * i0e(z / 2) + z * i1e(z / 2))


def tables(n):
    th, wt = composite_nodes(n, per=16)
    t = np.cos(th)
    P = eval_legendre(n, t)
    Pm = eval_legendre(n - 1, t)
    dP = n * (Pm - t * P) / np.sin(th)          # = |d/dtheta P_n(cos theta)| up to sign
    return th, wt, P, dP


def shift_and_denominator(n, s, tab):
    th, wt, P, dP = tab
    sigma = math.sqrt(n * (n + 1) / 2)
    phi = np.exp(-(s * P) ** 2 / 2) / math.sqrt(2 * math.pi)
    dens = phi * rice_mean(np.abs(s * dP), sigma) - sigma / 2
    D = 4 * math.pi * float(np.sum(wt * np.sin(th) * dens))   # both hemispheres
    I = float(np.sum(wt * np.sin(th) * kernel(s * s * P)))
    return D, I


def main():
    print("   n      log(n)/32  |  D_L(s)^2/I_n(s) for s = 0.3, 0.6, 1, 1.5, 2, 3   |  n D_L(1)/log n   (-1/(16 sqrt2 pi) = "
          f"{-1/(16*math.sqrt(2)*math.pi):.6f})")
    prev = None
    for n in (2, 3, 5, 10, 30, 100, 300, 1000, 3000, 10000):
        tab = tables(n)
        q = []
        for s in (0.3, 0.6, 1.0, 1.5, 2.0, 3.0):
            D, I = shift_and_denominator(n, s, tab)
            q.append(D * D / I)
        D1, _ = shift_and_denominator(n, 1.0, tab)
        slope = ""
        if prev is not None:
            slope = "   slope in log n: " + " ".join(f"{(a-b)/(math.log(n)-prev[1]):.5f}" for a, b in zip(q, prev[0]))
        print(f"{n:6d}   {math.log(n)/32:8.5f}   |  " + "  ".join(f"{v:8.5f}" for v in q)
              + f"   |  {n*D1/math.log(n):9.6f}" + slope)
        prev = (q, math.log(n))
    print("   (1/32 = 0.03125)")


if __name__ == "__main__":
    main()

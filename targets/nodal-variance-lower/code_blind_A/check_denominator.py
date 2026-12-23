"""
Curated by Paata Ivanisvili

Deterministic checks for Theorem 2.

I_n(s) = int_{SO(3)} (cosh<Z_s,gZ_s> - 1 - <Z_s,gZ_s>^2/2) dg
       = int_0^1 (cosh(s^2 P_n(t)) - 1 - s^4 P_n(t)^2 / 2) dt.

(1) M4(n) = int_0^1 P_n^4 dt:  n^2 M4 - (3/(2 pi^2)) log n must stay bounded;
(2) for fixed s:  n^2 I_n(s) - s^8 log n/(16 pi^2) must stay bounded;
(3) sup over n >= 2 and s > 0 of  I_n(s) n^2 / (s^8 e^{s^2} log n)  must be finite (Theorem 2 with an absolute C);
(4) the representation P_n(cos th) = A_n (sin th)^{-1/2} (cos((n+1/2)th - pi/4) + r_n(th)),
    A_n = sqrt(2)/pi * B(n+1,1/2),  |r_n(th)| <= 1/((2n+3) sin th).

Run:  OPENBLAS_NUM_THREADS=1 nice -n 10 python3 check_denominator.py
"""
import math

import numpy as np
from scipy.special import betaln, eval_legendre


def composite_nodes(n, per=24):
    """Gauss-Legendre panels in theta on [0, pi/2] adapted to the oscillation of P_n(cos theta)."""
    x, w = np.polynomial.legendre.leggauss(per)
    edges = np.linspace(0.0, math.pi / 2, max(8, n) + 1)
    a, b = edges[:-1, None], edges[1:, None]
    th = (a + b) / 2 + (b - a) / 2 * x[None, :]
    wt = (b - a) / 2 * w[None, :]
    return th.ravel(), wt.ravel()


def kernel(x):
    """cosh x - 1 - x^2/2 without cancellation."""
    x = np.abs(x)
    small = x < 1.0
    out = np.empty_like(x)
    y = x[small]
    out[small] = y ** 4 / 24 * (1 + y ** 2 / 30 * (1 + y ** 2 / 56 * (1 + y ** 2 / 90 * (1 + y ** 2 / 132 * (1 + y ** 2 / 182)))))
    z = x[~small]
    out[~small] = np.cosh(z) - 1 - z ** 2 / 2
    return out


def kernel_scaled(x, shift):
    """(cosh x - 1 - x^2/2) * exp(-shift), usable for large arguments."""
    x = np.abs(x)
    out = np.where(x < 1.0, 0.0, 0.5 * np.exp(x - shift) + 0.5 * np.exp(-x - shift) - (1 + x ** 2 / 2) * math.exp(-min(shift, 700)))
    small = x < 1.0
    out[small] = kernel(x[small]) * math.exp(-min(shift, 700))
    return out


def main():
    c4 = 3 / (2 * math.pi ** 2)
    print("(1),(2)  fourth moment and I_n(s) for fixed s")
    print("     n     n^2 M4     n^2 M4 - c4 log n   |  n^2 I_n(s) - s^8 log n/(16 pi^2)  for s = 0.5, 1, 1.5, 2   | ratio I_n/(leading term), s = 0.5, 1")
    for n in (2, 3, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000):
        th, wt = composite_nodes(n)
        P = eval_legendre(n, np.cos(th))
        dm = wt * np.sin(th)
        M4 = float(np.sum(dm * P ** 4))
        d = []
        lead = []
        for s in (0.5, 1.0, 1.5, 2.0):
            I = float(np.sum(dm * kernel(s * s * P)))
            L = s ** 8 * math.log(n) / (16 * math.pi ** 2)
            d.append(n * n * I - L)
            lead.append(n * n * I / L)
        print(f"{n:6d}  {n*n*M4:9.5f}   {n*n*M4 - c4*math.log(n):9.5f}           |  "
              + "  ".join(f"{v:9.5f}" for v in d) + f"   | {lead[0]:.4f} {lead[1]:.4f}")

    print("(3)  sup of I_n(s) n^2/(s^8 e^{s^2} log n)")
    best = (0.0, None)
    ns = list(range(2, 41)) + [50, 64, 100, 150, 200, 300, 500, 1000, 2000]
    svals = np.concatenate([np.linspace(0.05, 4, 80), np.linspace(4.2, 26, 60)])
    for n in ns:
        th, wt = composite_nodes(n, per=40)
        P = eval_legendre(n, np.cos(th))
        dm = wt * np.sin(th)
        for s in svals:
            # integral times e^{-s^2}; the panels resolve the peak at theta ~ 1/(s n) for these s
            I = float(np.sum(dm * kernel_scaled(s * s * P, s * s)))
            r = I * n * n / (s ** 8 * math.log(n))
            if r > best[0]:
                best = (r, (n, float(s)))
    print(f"   largest value found: {best[0]:.5f} at (n, s) = {best[1]};  "
          f"proved upper bound (1/24)(1/(2 log 2) + 8/pi^2) = {(1/(2*math.log(2)) + 8/math.pi**2)/24:.5f}")

    print("(4)  sup over theta of |r_n(theta)| (2n+3) sin(theta)   (must be <= 1)")
    for n in (0, 1, 2, 3, 5, 10, 50, 200, 1000, 5000):
        th = np.linspace(1e-6, math.pi - 1e-6, 400001)
        P = eval_legendre(n, np.cos(th))
        A = math.sqrt(2) / math.pi * math.exp(betaln(n + 1, 0.5))
        r = P * np.sqrt(np.sin(th)) / A - np.cos((n + 0.5) * th - math.pi / 4)
        print(f"   n={n:5d}  {np.max(np.abs(r) * (2*n+3) * np.sin(th)):.5f}    A_n^2 pi n/2 = {A*A*math.pi*n/2:.6f}")


if __name__ == "__main__":
    main()

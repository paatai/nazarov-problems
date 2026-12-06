r"""1D: split ||M chi_E||_p^p/|E| - p/(p-1) = int (v^p - u^p)_+ / |E| into
  far  = int over the right outer half-line of v^p  (v^p - u^p there, u = 0),
  int  = interior excess  int_{interior gaps} (max(u,v)^p - u^p).
(The left outer half-line has v = 0 and contributes nothing to the excess.)
Uses midpoint-type quadrature on Chebyshev nodes (u, v are monotone on gaps).
"""
import numpy as np
from swiss import build
from max1d import u_on_gaps


def split(E, p, s=400, T_fac=1e7):
    P = len(E)
    Em = float(E.sum())
    T_out = T_fac * P
    t = (1 - np.cos(np.pi * np.arange(s + 1) / s)) / 2
    U = u_on_gaps(E, t, T_out)
    V = u_on_gaps(E[::-1], t, T_out)
    R = len(U)
    inter = 0.0
    for j in range(1, R):
        z, u = U[j]
        zr, vr = V[R - j]
        v = vr[::-1]
        dz = np.diff(z)
        Mp = np.maximum(u, v) ** p - u ** p
        inter += np.sum(0.5 * (Mp[1:] + Mp[:-1]) * dz)
    zr, vr = V[0]
    far = np.sum(0.5 * (vr[1:] ** p + vr[:-1] ** p) * np.diff(zr))
    far += Em ** p * T_out ** (1 - p) / (p - 1)
    return far / Em, inter / Em


if __name__ == '__main__':
    p = 2.0
    print(f"p = {p}")
    for m, N in [(2, [1, 4]), (2, [1, 16]), (2, [1, 64]), (2, [1, 256]),
                 (4, [1, 4, 4]), (4, [1, 16, 16]), (4, [1, 64, 64]),
                 (2, [1, 8, 8, 8, 8]), (2, [1, 4, 4, 4, 4, 4, 4])]:
        S = build(1, m, N)
        far, inter = split(S['E'], p)
        Em = S['E'].mean()
        print(f"  m={m} N={N} |E|={Em:.4f}: far-tail excess {far:.4f} "
              f"[|E|^(p-1)/(p-1) = {Em ** (p - 1) / (p - 1):.4f}], interior excess {inter:.4f}")

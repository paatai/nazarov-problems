"""LP design of a loop-saddle configuration for U(z) = log|z| - |z|^2/2 + sum_k beta_k Re(z^k)   (design tool only).

Geometry (all real-symmetric):
  zero a = 0, inner max near m = rho, saddle s = 2 rho on the real axis,
  'moat' circle |z - rho| = rho (passes through 0 and s): U <= c - t (1-cos th)/2 on it,
  outer circle |z - rho| = lam*rho:  U >= c + t,
  U(rho) >= c + t,  U(s) = c,  U_x(s) = 0,  U_xx(s) >= t   (s is a saddle with vertical descending direction).
Maximise t subject to |beta_k| <= bmax.
"""
import sys
import numpy as np
from scipy.optimize import linprog


def design(rho, lam, K, bmax, nth=181, extra_ring=None):
    ks = np.arange(1, K + 1)
    # variables: beta_1..beta_K, c, t
    nv = K + 2
    A_ub, b_ub, A_eq, b_eq = [], [], [], []

    def base(z):
        return np.log(np.abs(z)) - 0.5 * np.abs(z) ** 2

    def harm(z):
        return np.real(z[None] ** ks[:, None]) if np.ndim(z) else np.real(z ** ks)

    th = np.linspace(0, 2 * np.pi, nth, endpoint=False)[1:]
    # moat: U(z) <= c - t (1-cos th)/2, skip points too close to the zero (U=-inf there anyway)
    for t_ in th:
        z = rho + rho * np.exp(1j * t_)
        if abs(z) < 0.05 * rho:
            continue
        row = np.zeros(nv)
        row[:K] = np.real(z ** ks)
        row[K] = -1.0
        row[K + 1] = (1 - np.cos(t_)) / 2
        A_ub.append(row); b_ub.append(-base(z))
    # outer circle: U(z) >= c + t   <=>  -harm.beta + c + t <= base(z)
    for t_ in np.linspace(0, 2 * np.pi, 2 * nth, endpoint=False):
        z = rho + lam * rho * np.exp(1j * t_)
        row = np.zeros(nv)
        row[:K] = -np.real(z ** ks)
        row[K] = 1.0
        row[K + 1] = 1.0
        A_ub.append(row); b_ub.append(base(z))
    # inner max region: U(rho) >= c + t
    z = rho
    row = np.zeros(nv); row[:K] = -np.real(z ** ks); row[K] = 1; row[K + 1] = 1
    A_ub.append(row); b_ub.append(base(z))
    # saddle at s = 2 rho: U(s) = c ; U_x(s) = 0 ; U_xx(s) >= t
    s = 2 * rho
    row = np.zeros(nv); row[:K] = s ** ks; row[K] = -1
    A_eq.append(row); b_eq.append(-base(s))
    row = np.zeros(nv); row[:K] = ks * s ** (ks - 1)
    A_eq.append(row); b_eq.append(-(1 / s - s))
    row = np.zeros(nv); row[:K] = -(ks * (ks - 1) * s ** (ks - 2.0)); row[K + 1] = 1
    A_ub.append(row); b_ub.append(-(1 / s ** 2 + 1))   # U_xx = -1/s^2 - 1 + sum k(k-1) b s^{k-2} >= t
    bounds = [(-bmax, bmax)] * K + [(None, None), (None, 1.0)]
    cobj = np.zeros(nv); cobj[K + 1] = -1
    res = linprog(cobj, A_ub=np.array(A_ub), b_ub=np.array(b_ub), A_eq=np.array(A_eq), b_eq=np.array(b_eq),
                  bounds=bounds, method="highs")
    return res


if __name__ == "__main__":
    rho, lam, K, bmax = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    res = design(rho, lam, K, bmax)
    print(res.status, res.message)
    if res.status == 0:
        x = res.x
        print("t =", x[-1], " c =", x[-2])
        print("beta =", np.array2string(x[:-2], precision=5, separator=", "))

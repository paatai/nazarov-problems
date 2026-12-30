# Curated by Paata Ivanisvili
"""Theorem C: A = (y(4-y^2))^{2k}, p_n = 1, q_n = t [ f(tn) + (-1)^n g(tn) ], f = eta cos(mu X) chi(X).
Prints t^{-(2k+1)} H_A (scattering side) and t^{-(2k+1)} N_b, N_b = ||b(S)x||_2^2 + ||x||_{2k+2}^{2k+2},
b = ((z^2+1)(z^2-1)^2)^k, and their quotient; for k = 1 the quotient stays bounded, for k >= 2 it grows with mu."""
import numpy as np
from numpy.polynomial import polynomial as P
from line_lib import F_A, matrices


def bump(x):
    y = np.zeros_like(x)
    i = np.abs(x) < 1
    y[i] = np.exp(1 - 1 / (1 - x[i] ** 2))
    return y


def logabs_a2(q, y):
    """log|a|^2 for p=1 (transfer matrices), y in (-2,2)."""
    phi = np.arccos(y / 2)
    n = len(q)
    up = np.exp(-1j * (n) * phi)      # u_n
    uc = np.exp(-1j * (n - 1) * phi)  # u_{n-1}
    lognorm = np.zeros_like(y)
    for i in range(n - 1, -1, -1):
        um = (y - q[i]) * uc - up
        up, uc = uc, um
    # up = u_0, uc = u_{-1}; u_j = a e^{-i j phi} + b e^{i j phi}
    a = (up - uc * np.exp(-1j * phi)) / (1 - np.exp(-2j * phi)) * 1.0
    # check: up = a + b, uc = a e^{i phi} + b e^{-i phi} -> up - e^{i phi}... solve directly
    det = np.exp(-1j * phi) - np.exp(1j * phi)
    a = (up * np.exp(-1j * phi) - uc) / det
    return np.log(np.maximum(np.abs(a) ** 2, 1.0))


def run(k, mu, t, eta=1.0, gam=1.0):
    X = 1.5
    n = np.arange(-int(X / t) // 2 * 2 - 2, int(X / t) // 2 * 2 + 3)
    s = t * n
    chi = np.where(np.abs(s) <= 1, 1.0, 0) + np.where((np.abs(s) > 1) & (np.abs(s) < 1.5), 0, 0)
    # smooth cutoff equal to 1 on [-1,1]
    r = np.clip((np.abs(s) - 1) / 0.5, 0, 1)
    with np.errstate(divide="ignore", over="ignore"):
        e1 = np.where(r < 1, np.exp(-1 / np.maximum(1 - r, 1e-300)), 0)
        e2 = np.where(r > 0, np.exp(-1 / np.maximum(r, 1e-300)), 0)
    chi = e1 / (e1 + e2)
    f = eta * np.cos(mu * s) * chi
    g = gam * bump(s)
    q = t * (f + (-1.0) ** n * g)
    A = np.array([1.0])
    for _ in range(2 * k):
        A = P.polymul(A, [0.0, 4.0, 0.0, -1.0])
    # scattering integral: fine grid near 0 (scale t) and coarse elsewhere
    tot = 0
    for lo, hi, m in [(-2 + 1e-9, -40 * t if 40 * t < 1 else -1, 6000), (-40 * t if 40 * t < 1 else -1, 40 * t if 40 * t < 1 else 1, 12001), (40 * t if 40 * t < 1 else 1, 2 - 1e-9, 6000)]:
        y = np.linspace(lo, hi, m)
        v = logabs_a2(q, y) * P.polyval(y, A) * np.sqrt(np.maximum(4 - y * y, 0))
        tot += np.trapezoid(v, y)
    HA = tot / (2 * np.pi)
    pad = 300
    qq = np.concatenate([np.zeros(pad), q, np.zeros(pad)])
    from scipy.linalg import eigvalsh_tridiagonal
    ev = eigvalsh_tridiagonal(qq, np.ones(len(qq) - 1))
    HA += sum(F_A(e, A) for e in ev if abs(e) > 2 + 1e-12)
    z = qq.copy()
    for _ in range(k):
        z = z[1:] + z[:-1]
    for _ in range(2 * k):
        z = z[1:] - z[:-1]
    N = np.sum(z ** 2) + np.sum(np.abs(qq) ** (2 * k + 2))
    return HA / t ** (2 * k + 1), N / t ** (2 * k + 1)


if __name__ == "__main__":
    for k in [1, 2, 3]:
        print("k=%d" % k)
        for mu in [0, 4, 8, 16, 32]:
            t = min(0.02, 0.08 / max(mu, 1)) if k < 3 else min(0.02, 0.1 / max(mu, 1))
            h, N = run(k, mu, t)
            print("  mu=%2d t=%.4f  H_A/t^(2k+1)=%.5g  N/t^(2k+1)=%.5g  quotient %.4g" % (mu, t, h, N, h / N), flush=True)

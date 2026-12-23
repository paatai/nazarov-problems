# Curated by Paata Ivanisvili
"""Numerical evidence for the quartic resonant energy (P2, P3) and for the circle case (P4).

Jacobi: x_j = lam cos(th j + tau) - corr * (lam^2/8)(cot^2(th/2) + (-1)^j tan^2(th/2)) sin^2(th j + tau).
The mean energy density of H_A is computed from the diagonal of Phi(J) in the bulk.
"""
import numpy as np
from numpy.polynomial import polynomial as P
from check_cubic import d_coeffs


def density(A, xfun, n=60000):
    """mean over n sites of -a0 log p + <(Phi(J)-Phi(J0)) e,e> (banded recursion, periodic wrap ignored)"""
    dd = d_coeffs(A)
    m = (len(dd) - 1) // 2
    pad = m + 2
    s = np.arange(-pad, n + pad)
    p = 1 + xfun(2 * s) / 2
    q = xfun(2 * s + 1)
    N = len(s)
    # T_k(J) stored by diagonals: T[d][i] = entry (i, i+d), symmetric
    def mul(T, k):
        # returns J*T for T polynomial in J of degree k (symmetric banded), diagonals 0..k+1
        out = np.zeros((k + 2, N))
        get = lambda d: T[d] if 0 <= d <= k else np.zeros(N)
        for d in range(0, k + 2):
            # (J T)_{i,i+d} = q_i T_{i,i+d} + p_i T_{i-1,i+d} + p_{i+1} T_{i+1,i+d}
            v = q * get(d)
            t = np.roll(get(d + 1), 1) if d + 1 <= k else np.zeros(N)
            v = v + p * t
            if d - 1 >= 0:
                v = v + np.roll(p, -1) * np.roll(get(d - 1), -1)
            else:
                # T_{i+1,i} = T[1][i]
                v = v + np.roll(p, -1) * (get(1) if k >= 1 else 0)
            out[d] = v
        return out

    T0 = np.zeros((1, N)); T0[0] = 2.0
    T1 = np.zeros((2, N)); T1[0] = q; T1[1] = np.roll(p, -1)
    val = np.zeros(N)
    val += dd[m + 1] * T1[0]
    Tkm1, Tk = T0, T1
    for k in range(2, m + 1):
        new = mul(Tk, k - 1)
        new[: k - 1] -= Tkm1
        Tkm1, Tk = Tk, new
        c0 = 0.0
        val += dd[m + k] / k * (Tk[0] - c0)
    val += dd[m] * np.log(p)
    v = val[pad:-pad]
    u = (np.arange(len(v)) + 0.5) / len(v)
    w = np.sin(np.pi * u) ** 8  # smooth weight: suppresses telescoping and oscillating terms
    return np.sum(w * v) / np.sum(w)


def wave(lam, th, tau, corr):
    c2, t2 = 1 / np.tan(th / 2) ** 2, np.tan(th / 2) ** 2

    def f(j):
        s = np.where(j % 2 == 0, 1.0, -1.0)
        return lam * np.cos(th * j + tau) - corr * lam ** 2 / 8 * (c2 + s * t2) * np.sin(th * j + tau) ** 2

    return f


if __name__ == "__main__":
    th = 1.1
    x0 = 2 * np.cos(th)
    lin = np.array([-x0, 1.0])
    A2 = P.polymul(lin, lin)
    A4 = P.polymul(A2, A2)
    for name, A in (("double zero", A2), ("quadruple zero", A4)):
        for corr in (0, 1):
            r = [density(A, wave(l, th, 0.3, corr)) / l ** 4 for l in (0.2, 0.1, 0.05)]
            print(name, "corrected" if corr else "pure wave", "density/lam^4:", ["%.6f" % v for v in r])
    th = np.pi / 2
    lin = np.array([0.0, 1.0])
    A4 = P.polymul(P.polymul(lin, lin), P.polymul(lin, lin))
    for tau in (0.0, np.pi / 2, 0.7):
        r = [density(A4, wave(l, th, tau, 0), n=40000) / l ** 4 for l in (0.2, 0.1, 0.05)]
        print("theta=pi/2, quadruple zero at 0, pure wave, tau=%.3f:" % tau, ["%.6f" % v for v in r])

# Curated by Paata Ivanisvili
"""Numerical sanity checks (evidence only) for constructor_A.md.

H_A(J) = -s_0 sum log p_n - (1/2) sum_{k>=1} (s_k/k) tr(T_k(J)-T_k(J_0)),
where A(2cos f) 4 sin^2 f = sum_k s_k cos(k f), T_k(2cos f) = 2cos(k f).

(1) limit of eps^{-3} H_A(x^eps) for modulated perturbations at a double zero;
(2) Theorem 3: logarithmic growth of H_A(x^{(n)}) for x_j = (j+1)^(-1/4) cos(theta j + tau0) and A = (x-x0)^4,
    compared with the coefficient (1/2) L_4(zeta), L_4 = sum_w a(w)|b_w(zeta)|^2 (F = 0 was observed in check_quartic.py).
"""
import numpy as np
from numpy.polynomial import polynomial as P


def cos_coeffs(Apoly):
    """A given by ascending coefficients in x. Return s_k with A(2cos f)4sin^2 f = sum s_k cos kf."""
    deg = len(Apoly) - 1
    K = deg + 2
    M = 4 * (K + 2)
    f = 2 * np.pi * np.arange(M) / M
    val = P.polyval(2 * np.cos(f), Apoly) * 4 * np.sin(f) ** 2
    s = np.array([2.0 / M * np.sum(val * np.cos(k * f)) for k in range(K + 1)])
    s[0] /= 2
    return s


def H(dp, dq, s):
    """dp[n], dq[n], n=0..N-1 : p_n=1+dp_n edge between n-1 and n; two-sided matrix, padded by zeros."""
    K = len(s) - 1
    pad = K + 3
    N = len(dq)
    p = np.concatenate([np.ones(pad), 1 + dp, np.ones(pad + 1)])
    q = np.concatenate([np.zeros(pad), dq, np.zeros(pad + 1)])
    L = len(q)
    # banded storage of T_k(J): dict diagonal offset d -> vector of entries (n, n+d)
    def zero():
        return np.zeros((2 * K + 3, L))
    off = K + 1

    def mulJ(X):
        # (J X)_{n,n+d} = p_n X_{n-1,n+d} + q_n X_{n,n+d} + p_{n+1} X_{n+1,n+d}
        Y = zero()
        for d in range(-K - 1, K + 2):
            i = d + off
            Y[i] += q * X[i]
            if i + 1 < 2 * K + 3:
                Y[i, 1:] += p[1:] * X[i + 1, :-1]
            if i - 1 >= 0:
                Y[i, :-1] += p[1:] * X[i - 1, 1:]
        return Y

    T0 = zero(); T0[off] = 2.0
    T1 = zero(); T1[off] = q; T1[off + 1, :-1] = p[1:]; T1[off - 1, 1:] = p[1:]
    tau = [0.0, np.sum(q)]
    A, B = T0, T1
    lo, hi = pad - 1, L - pad + 1
    for k in range(2, K + 1):
        C = mulJ(B) - A
        # diagonal of T_k(J_0) is zero for k>=1 (two-sided)
        lo2, hi2 = K // 2 + 1, L - K // 2 - 1
        tau.append(np.sum(C[off, lo2:hi2]))
        A, B = B, C
    val = -s[0] * np.sum(np.log(p))
    for k in range(1, K + 1):
        val -= 0.5 * s[k] / k * tau[k]
    return val


def Q(dp, dq, Apoly):
    """(1/2)<A(J_0)dj,dj>."""
    N = len(dq)
    dj = np.zeros(2 * N + 2)
    dj[0:2 * N:2] = 2 * dp
    dj[1:2 * N:2] = dq
    M = 8 * len(dj)
    F = np.fft.fft(dj, M)
    f = 2 * np.pi * np.arange(M) / M
    return 0.5 * np.mean(P.polyval(2 * np.cos(f), Apoly) * np.abs(F) ** 2)


def bump(t):
    r = np.zeros_like(t)
    m = np.abs(t) < 1
    r[m] = np.exp(1 - 1 / (1 - t[m] ** 2))
    return r


if __name__ == "__main__":
    # sanity: Killip-Simon A=1
    rng = np.random.default_rng(1)
    dp = 0.1 * rng.standard_normal(20); dq = 0.1 * rng.standard_normal(20)
    s = cos_coeffs([1.0])
    ks = 0.5 * np.sum(dq ** 2) + np.sum((1 + dp) ** 2 - 1 - 2 * np.log(1 + dp))
    print("KS check", H(dp, dq, s), ks)

    print("--- (1) limit at a double zero, even A=(x^2-x1^2)^2, dq only")
    th = 1.0
    x1 = 2 * np.cos(th)
    B = np.array([-x1 ** 2, 0, 1.0])
    A = P.polymul(B, B)
    s = cos_coeffs(A)
    A1 = 0.5 * P.polyval(x1, P.polyder(A, 2)) * 4 * np.sin(th) ** 2
    for eps in [0.04, 0.02, 0.01, 0.005]:
        n = np.arange(-int(1 / eps) - 2, int(1 / eps) + 3)
        t = eps * n
        zeta = 1.7 * bump(t) * np.exp(1j * (0.7 * t + 1.1 * t ** 2))
        h = 1e-5
        g = lambda t: 1.7 * bump(t) * np.exp(1j * (0.7 * t + 1.1 * t ** 2))
        tt = np.linspace(-1, 1, 20001)
        dz = (g(tt + h) - g(tt - h)) / (2 * h)
        pred = A1 / 4 * np.trapezoid(np.abs(dz) ** 2 + np.abs(g(tt)) ** 4 / (4 * np.sin(th) ** 2), tt)
        X = eps * 2 * np.real(zeta * np.exp(2j * th * n))
        # second-order optimal correction: dp_n = -V_{n-1/2}^2/2, V_{n+1/2}-V_{n-1/2} = q_n
        # V_{n-1/2} = Im(zeta e^{2 i th (n-1/2)})/sin(th)  (up to derivatives of zeta)
        V = np.imag(zeta * np.exp(2j * th * (n - 0.5))) / np.sin(th)
        v = -0.5 * V ** 2
        val = H(eps ** 2 * v, X, s) / eps ** 3
        val0 = H(np.zeros(len(n)), X, s) / eps ** 3
        print(f"eps={eps}: H/eps^3 with v_* {val:.5f}, without {val0:.5f}, predicted limit (with v_*) {pred:.5f}")

    print("--- (2) Theorem 3: A=(x-x0)^4, slope of H_A(x^{(n)}) in log n")
    for th, tau0 in ((1.0, 0.0), (2.3, 0.0), (np.pi / 3, 0.0), (np.pi / 4, 0.0), (np.pi / 2, np.pi / 4)):
        x0 = 2 * np.cos(th)
        A = np.array([1.0])
        for _ in range(4):
            A = P.polymul(A, [-x0, 1.0])
        s = cos_coeffs(A)
        a = lambda f: P.polyval(2 * np.cos(f), A)
        zeta = 0.5 * np.exp(1j * tau0)
        fr = {}
        for w1, z1 in ((th, zeta), (-th, np.conj(zeta))):
            for w2, z2 in ((th, zeta), (-th, np.conj(zeta))):
                for sig in (0, np.pi):
                    k = (lambda u: 1 / np.tan(u / 2)) if sig == 0 else (lambda u: np.tan(u / 2))
                    key = int(round(((w1 + w2 + sig) % (2 * np.pi)) * 1e6)) % int(round(2 * np.pi * 1e6))
                    fr[key] = fr.get(key, 0) - k(w1) * k(w2) * z1 * z2 / 8
        L4 = sum(a(w / 1e6) * abs(b) ** 2 for w, b in fr.items())
        vals = []
        for n in (4000, 16000, 64000, 256000):
            j = np.arange(2 * n)
            x = (j + 1.0) ** -0.25 * np.cos(th * j + tau0)
            x[:2] = 0
            vals.append(H(x[0::2] / 2, x[1::2], s))
        sl = np.diff(vals) / np.log(4)
        print(f"theta={th:.4f}: H = {np.round(vals, 4)}, slopes {np.round(sl, 5)}, predicted (1/2)L_4 = {L4 / 2:.5f}")

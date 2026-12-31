# Curated by Paata Ivanisvili
# Tests of the inequalities (1.7), (1.9), (1.10), of the asymptotics quoted in
# Section 1.3 (i), and of the numbers in Section 6 (a).
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh, eigvalsh
import mpmath as mp


def lam_line(intervals, b, m=60):
    """largest eigenvalue of P_E P_Sigma P_E, E = union of intervals, |Sigma| = b"""
    x, w = [], []
    g, gw = leggauss(m)
    for a, c in intervals:
        x.append((a + c) / 2 + (c - a) / 2 * g)
        w.append((c - a) / 2 * gw)
    x = np.concatenate(x); w = np.concatenate(w)
    K = b * np.sinc(b * (x[:, None] - x[None, :]))
    s = np.sqrt(w)
    return eigvalsh(s[:, None] * K * s[None, :])[-1]


def one_minus_lam0(c, dps=60, m=None):
    """1 - lambda_0(c) with high precision (Legendre expansion of the prolate operator)."""
    mp.mp.dps = dps
    # eigenfunction psi_0 of d/dx((1-x^2) d/dx) - c^2 x^2 in normalized Legendre polynomials
    # lambda_0 = (2c/pi) R^2-type formula: int_{-1}^1 e^{icxt} psi(t) dt = mu psi(x), lambda = c |mu|^2/(2 pi)
    M = 60 + int(2 * c)
    A = mp.zeros(M, M)
    for i in range(M):
        k = 2 * i
        A[i, i] = k * (k + 1) + c * c * mp.mpf(2 * k * (k + 1) - 1) / ((2 * k + 3) * (2 * k - 1))
        if i + 1 < M:
            val = c * c * mp.mpf((k + 2) * (k + 1)) / ((2 * k + 3) * mp.sqrt(mp.mpf(2 * k + 1) * (2 * k + 5)))
            A[i, i + 1] = val; A[i + 1, i] = val
    # inverse iteration for the smallest eigenvalue
    v = mp.matrix([mp.mpf(1) / (1 + i * i) for i in range(M)])
    lam = mp.mpf(0)
    ev = np.linalg.eigvalsh(np.array(A.tolist(), dtype=float))
    shift = mp.mpf(ev[0]) - mp.mpf('1e-3')
    B = A - shift * mp.eye(M)
    LU = mp.lu_solve
    for _ in range(25):
        v = LU(B, v)
        v = v / mp.norm(v)
    # psi(0), psi values: psi = sum v_i sqrt((2k+1)/2) P_k ; int psi = v_0 sqrt 2
    psi0 = mp.fsum(v[i] * mp.sqrt(mp.mpf(4 * i + 1) / 2) * mp.legendre(2 * i, 0) for i in range(M))
    mu = v[0] * mp.sqrt(2) / psi0
    return 1 - c * mu ** 2 / (2 * mp.pi)


def gram(arcs, zs, npt=4000):
    """Gram matrices of 1/prod(1-conj z_j w) * w^k on the arcs and on the circle"""
    n = len(zs)
    g, gw = leggauss(160)
    def mat(arcs_):
        G = np.zeros((n, n), complex)
        for a, b in arcs_:
            L = max(1, int((b - a) / 0.5))
            for i in range(L):
                a1 = a + (b - a) * i / L; b1 = a + (b - a) * (i + 1) / L
                th = (a1 + b1) / 2 + (b1 - a1) / 2 * g
                w = np.exp(1j * th)
                d = np.ones_like(w)
                for z in zs:
                    d = d / (1 - np.conj(z) * w)
                V = np.array([w ** k * d for k in range(n)])
                G += (V.conj() * ((b1 - a1) / 2 * gw)) @ V.T / (2 * np.pi)
        return G
    return mat(arcs), mat([(0, 2 * np.pi)])


def omega(z, arcs):
    """harmonic measure of a union of arcs, by the angle formula for each arc"""
    tot = 0.0
    g, gw = leggauss(200)
    for a, b in arcs:
        L = max(1, int((b - a) / 0.2))
        for i in range(L):
            a1 = a + (b - a) * i / L; b1 = a + (b - a) * (i + 1) / L
            th = (a1 + b1) / 2 + (b1 - a1) / 2 * g
            tot += np.sum((1 - abs(z) ** 2) / abs(np.exp(1j * th) - z) ** 2 * gw) * (b1 - a1) / 2 / (2 * np.pi)
    return tot


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    print("== (1.7): largest value of lambda/tanh(pi b |E|/2) for random unions of intervals")
    for N in (1, 2, 3, 5):
        best = 0
        for _ in range(1500):
            ln = rng.exponential(1, N); gaps = rng.exponential(rng.choice([0.02, 0.1, 0.5, 2.0]), N)
            tot = rng.uniform(0.05, 5.0)
            ln = ln / ln.sum() * tot
            iv = []; x = 0
            for l, gp in zip(ln, gaps):
                iv.append((x, x + l)); x += l + gp
            lam = lam_line(iv, 1.0, 40)
            best = max(best, lam / np.tanh(np.pi * tot / 2))
        print("   N =", N, " max ratio", best)
    print("== 1-lambda_0(c), tanh bound, asymptotics 4 sqrt(pi c) e^{-2c}, abstract of 1985")
    for c in (0.5, 1, 2, 4, 8, 12, 16):
        d = one_minus_lam0(mp.mpf(c))
        t = 2 / (1 + mp.e ** (2 * mp.mpf(c)))
        a = 4 * mp.sqrt(mp.pi * c) * mp.e ** (-2 * mp.mpf(c))
        T = mp.mpf(c)
        bl = (1 + 2 / mp.pi * mp.quad(lambda th: mp.e ** (-2 * T * mp.sin(th)), [0, mp.pi / 2])) / (1 + mp.besseli(0, 2 * T))
        print("   c =", c, " 1-lam0 =", mp.nstr(d, 10), " /tanh-bound", mp.nstr(d / t, 6), " /asympt.", mp.nstr(d / a, 6), " /(1985 bound)", mp.nstr(d / bl, 6))
    mp.mp.dps = 15

    print("== (1.9) and (1.10): largest value of (best constant)/(bound)")
    for (n, N) in ((1, 1), (2, 1), (3, 1), (3, 2), (5, 2), (5, 3), (7, 3)):
        worst = 0; worst0 = 0
        for _ in range(200):
            e = np.sort(rng.uniform(0, 2 * np.pi, 2 * N)); r0 = rng.uniform(0, 2 * np.pi)
            arcs = [(e[2 * i] + r0, e[2 * i + 1] + r0) for i in range(N)]
            for poles in (0, 1):
                zs = np.zeros(n, complex) if poles == 0 else np.sqrt(rng.uniform(0, 0.8, n)) * np.exp(2j * np.pi * rng.uniform(0, 1, n))
                GA, GT = gram(arcs, zs)
                try:
                    mu = eigh(GA, GT, eigvals_only=True)[0]
                except Exception:
                    continue
                if mu < 1e-9:
                    continue
                bound = 0.5 * (1 + np.prod([1 / np.tan(np.pi * omega(z, arcs) / 4) ** 2 for z in zs]))
                if poles:
                    worst = max(worst, 1 / mu / bound)
                else:
                    worst0 = max(worst0, 1 / mu / bound)
        print("   n =", n, " arcs", N, " poles:", worst, "  polynomials:", worst0, flush=True)

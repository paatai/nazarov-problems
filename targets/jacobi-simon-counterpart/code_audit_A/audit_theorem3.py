# Curated by Paata Ivanisvili
"""Independent test of Theorem 3 (a),(b) and Theorems 1, 2 through the half-line series sum_k h_k (NPVY (11)), long truncations.
H_A^+(J(n)) is computed from the diagonal entries of T_k(J), k <= K, by a local-window recursion that is vectorised in the site index."""
import numpy as np
from numpy.polynomial import polynomial as P

def svec(A):
    m = len(A) - 1; K = m + 2; M = 4 * K + 8; f = 2 * np.pi * np.arange(M) / M
    c = np.fft.fft(4 * np.sin(f) ** 2 * P.polyval(2 * np.cos(f), A)).real / M
    s = np.zeros(K + 1); s[0] = c[0]; s[1:] = 2 * c[1:K + 1]; return s

def density(A, x, nmax):
    """h_k(J), k=0..nmax-1, for the half-line matrix with x_{2n}=2(p_n-1) (n>=1), x_{2n+1}=q_n; x given for 0<=j<len"""
    s = svec(A); K = len(s) - 1; n = np.arange(nmax); W = K + 1
    X = np.zeros(2 * (nmax + 2 * W + 4)); L = min(len(x), len(X)); X[:L] = x[:L]
    p = np.concatenate([np.zeros(W + 1), 1 + X[2::2][:nmax + W + 2] / 2]); q = np.concatenate([np.zeros(W), X[1::2][:nmax + W + 2]])
    # index shift: site k <-> k+W ; p_k multiplies (k-1,k); p_k=0 for k<=0 decouples the half line
    pk = lambda k: p[k + W]; qk = lambda k: q[k + W]
    def J(v):                                               # v[d][n] = <., e_{n+d}>
        out = {}
        for d, a in v.items():
            k = n + d
            for e, co in ((d - 1, pk(np.maximum(k, -W))), (d, qk(k)), (d + 1, pk(k + 1))):
                out[e] = out.get(e, 0) + co * a
        return out
    a = {0: 2 * np.ones(nmax)}; b = J({0: np.ones(nmax)}); h = -s[0] * np.log(pk(n + 1)) - 0.5 * s[1] * b.get(0, 0)
    X0 = X * 0
    for k in range(2, K + 1):
        c = J(b)
        for d, v in a.items(): c[d] = c.get(d, 0) - v
        a, b = b, c
        h = h - 0.5 * s[k] / k * b[0]
    return h
def H(A, x, n):                                             # truncation J(n): x_j = 0 for j >= 2n ; subtract J_0
    K = len(A) + 1; y = x.copy(); y[2 * n:] = 0; nm = n + K + 3
    return np.sum(density(A, y, nm) - density(A, 0 * y, nm))

def pz(zs, ex=(1.0,)):
    c = np.array([1.0])
    for z, m in zs:
        for _ in range(m): c = np.convolve(c, [-z, 1.0])
    return np.convolve(c, ex)

if __name__ == "__main__":
    # sanity: A=1 : H = sum (p^2-1-2log p) + 1/2 sum q^2 up to the boundary term
    rng = np.random.default_rng(0); x = np.zeros(400); x[2:60] = 0.3 * rng.normal(size=58).clip(-2, 2)
    pn = 1 + x[2::2] / 2; qn = x[1::2]
    print("A=1:", H(np.array([1.0]), x, 100), "KS:", np.sum(pn ** 2 - 1 - 2 * np.log(pn)) + 0.5 * np.sum(qn ** 2))
    Ns = [10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6]
    for th, zs, name in ((1.0, None, "(x-x0)^4"), (np.pi / 3, None, "(x-x0)^4"), (np.pi / 4, None, "(x-x0)^4"), (np.pi / 2, None, "x^4"), (2 * np.pi / 3, None, "(x-x0)^4"),
                         (1.0, "extra", "(x-x0)^4 (x-0.3)^2"), (1.0, "six", "(x-x0)^6"), (1.0, "two", "(x-x0)^2")):
        x0 = 2 * np.cos(th); m = {None: 4, "extra": 4, "six": 6, "two": 2}[zs]
        A = pz([(x0, m)] + ([(0.3, 2)] if zs == "extra" else [])); A = A / P.polyval(2.0, A)
        j = np.arange(2 * Ns[-1] + 50, dtype=float); rho = (j + 1) ** -0.25; tau = np.pi / 4 if abs(x0) < 1e-12 else 0.0
        z0 = 0.5 * np.exp(1j * tau); x = rho * np.cos(th * j + tau); x[0] = 0
        # correction -rho^2 sum_w b_w e^{iwj}
        V = 0
        for w1, z1 in ((th, z0), (-th, np.conj(z0))):
            for w2, z2 in ((th, z0), (-th, np.conj(z0))):
                for sg in (0, 1):
                    k = (lambda f: 1 / np.tan(f / 2)) if sg == 0 else (lambda f: np.tan(f / 2))
                    V = V + (-1 / 8) * k(w1) * k(w2) * z1 * z2 * np.exp(1j * ((w1 + w2 + sg * np.pi) * j))
        y = x - rho ** 2 * V.real; y[:60] = 0
        Hx = [H(A, x, n) for n in Ns]; Hy = [H(A, y, n) for n in Ns]
        print("%-20s th/pi=%.4f  pure wave H:" % (name, th / np.pi), np.round(Hx, 4), " slope/log n:", np.round(np.diff(Hx) / np.log(10), 4), " corrected H:", np.round(Hy, 4))

"""Theorem U step by step for J = (-1,2), double precision (illustration, not part of the proof).

H = H(Z), Z a finite multiset of real or complex numbers.  An orthonormal basis q_1, q_2, ... of H in L^2(J) is built
from nested D-invariant spaces: q_{j+1} comes from the solution of -i f' - zeta_{j+1} f = -i q_j by orthogonalization
(stable, works with multiplicities).  In this basis D = -i d/dx is upper triangular with diagonal zeta_j, and
D_{lk} = -i (q_k(b) conj q_l(b) - q_k(a) conj q_l(a)) for l < k, because D - D* = -i (Q_b - Q_a).

Checked:
  id     int (x-a)|K(x,a)|^2 + int (b-x)|K(x,b)|^2 = N                                    (Lemma 1.2(b), relative error)
  cross  the (i+2)-nd eigenvalue of A_0 is >= the i-th eigenvalue of A_1                    (Lemma 1.3)
  ode    e^{-i lam x} v(x) - e^{-i lam y} v(y) = -i int_y^x e^{-i lam t} R(t) dt             (1.2), largest error
  F/N    (1/N) int F d lam; the proof gives <= C_H                                           (1.4)
  mF     (1/N) average over s of sum_j m_j(s) F(lam_j(s)); proof: <= 2 int F / N             (Lemma 1.3)
  ptw    sup d|v|^2 <= 4 sum_S |S||v(y_S)|^2 + 20 m F(lam) for all computed eigenfunctions   (1.5)
  E      (1/N) sum_j sup_J d|v_j(s)|^2: average over s, minimum, maximum over s
  E_I    the same with sup over I = [0,1] and without d: average over s
  final  sup_J d^{1/2}|u_j| and sup_I |u_j| for the final basis (best s, then the absorption matrix)
"""
import numpy as np

a, b = -1.0, 2.0


def legendre_table(t, n):
    P = np.zeros((n + 1, len(t)))
    P[0] = 1
    P[1] = t
    for k in range(2, n + 1):
        P[k] = ((2 * k - 1) * t * P[k - 1] - (k - 1) * P[k - 2]) / k
    return P


class Grid:
    def __init__(self, M):
        t, w = np.polynomial.legendre.leggauss(M)
        self.M, self.h, self.c = M, (b - a) / 2, (a + b) / 2
        self.x, self.w = self.c + self.h * t, self.h * w
        P = legendre_table(t, M)
        self.coef = (P[:M] * w) * ((2 * np.arange(M) + 1) / 2)[:, None]    # values at the nodes -> Legendre coefficients
        ant = np.zeros((M, M))
        ant[0] = t + 1
        for k in range(1, M):
            ant[k] = (P[k + 1] - P[k - 1]) / (2 * k + 1)
        self.S = self.h * ant.T @ self.coef                                # antiderivative vanishing at a

    def evaluate(self, x):
        return legendre_table((np.asarray(x, float) - self.c) / self.h, self.M - 1).T @ self.coef


def onb(g, z):
    N = len(z)
    Q = np.zeros((g.M, N), complex)
    for j in range(N):
        e = np.exp(1j * z[j] * (g.x - g.c))
        f = e if j == 0 else e * (g.S @ (Q[:, j - 1] / e))
        for _ in range(3):
            f = f - Q[:, :j] @ (Q[:, :j].conj().T @ (g.w * f))
        Q[:, j] = f / np.sqrt((g.w * abs(f) ** 2).sum())
    return Q


def haar(m):
    n = 2 ** m
    H = np.zeros((n, n))
    H[:, 0] = n ** -0.5
    c = 1
    for s in range(m):
        L = n >> s
        for l in range(2 ** s):
            H[l * L:l * L + L // 2, c] = (2.0 ** s / n) ** 0.5
            H[l * L + L // 2:(l + 1) * L, c] = -(2.0 ** s / n) ** 0.5
            c += 1
    return H


def absorption_matrix(M):
    """Lemma L1 of part A."""
    M = np.asarray(M, float)
    D = len(M)
    A0 = np.sqrt(np.mean(M ** 2))
    O = np.eye(D)
    good = [j for j in range(D) if M[j] <= 2 * A0]
    pos = 0
    for j in [j for j in range(D) if M[j] > 2 * A0]:
        x = M[j] ** 2 / (4 * A0 ** 2)
        m = int(np.ceil(np.log2(x))) - 1
        while 2 ** m >= x:
            m -= 1
        while 2 ** m < x / 2:
            m += 1
        idx = [j] + good[pos:pos + 2 ** m - 1]
        pos += 2 ** m - 1
        O[np.ix_(idx, idx)] = haar(m)
    return O


def run(name, z, ns=9):
    z = np.array(sorted(z, key=lambda t: (complex(t).real, complex(t).imag)), complex)
    z = z - (z.real.max() + z.real.min()) / 2
    N = len(z)
    W = 2 * np.abs(z.real).max()
    size = int(max(200, 1.3 * W + 4 * N + 120))
    for stage in (0, 1):                       # the second grid resolves e^{-i lam x} for all eigenvalues lam
        g = Grid(size)
        x, w = g.x, g.w
        Q = onb(g, z)
        qa, qb = g.evaluate([a, b]) @ Q
        D = np.diag(z)
        for k in range(N):
            D[:k, k] = -1j * (qb[k] * np.conj(qb[:k]) - qa[k] * np.conj(qa[:k]))
        H0 = (D + D.conj().T) / 2
        B = np.outer(np.conj(qa), qa) + np.outer(np.conj(qb), qb)
        mu0, mu1 = np.linalg.eigvalsh(H0), np.linalg.eigvalsh(H0 + B)
        L = 1.3 * max(abs(mu0).max(), abs(mu1).max()) + 60
        size = max(size, int(1.25 * g.h * L + 60))
    ka, kb = Q @ np.conj(qa), Q @ np.conj(qb)                      # K(x,a), K(x,b)
    Kxx = (np.abs(Q) ** 2).sum(1)
    ident = ((w * (x - a) * abs(ka) ** 2).sum() + (w * (b - x) * abs(kb) ** 2).sum()) / N - 1
    d = np.minimum(x - a, b - x)
    inI = (x >= 0) & (x <= 1)
    # shells; the last ones near the end points contain no node and are dropped
    ell = b - a
    shells = []
    for k in range(1, 40):
        for lo, hi in ((a + ell * 2.0 ** (-k - 1), a + ell * 2.0 ** -k), (b - ell * 2.0 ** -k, b - ell * 2.0 ** (-k - 1))):
            idx = np.nonzero((x >= lo) & (x <= hi))[0]
            if len(idx):
                y = idx[np.argmin(Kxx[idx])]
                shells.append((hi - lo, idx, y))

    def F_of(lam):
        """F(lam) = sum_S |S| (C_{a,S}^2 + C_{b,S}^2)"""
        out = np.zeros(len(lam))
        for i0 in range(0, len(lam), 512):
            la = lam[i0:i0 + 512]
            E = np.exp(-1j * np.outer(x, la))
            for kp in (ka, kb):
                c = g.S @ (E * kp[:, None])
                for size, idx, y in shells:
                    out[i0:i0 + 512] += size * (np.abs(c[idx] - c[idx[0]]).max(0)) ** 2
        return out

    cross = bool(N < 3 or (mu1[:-2] <= mu0[2:] + 1e-7 * (1 + abs(mu0[2:]))).all())
    ts, tw = np.polynomial.legendre.leggauss(ns)
    ss, sw = (ts + 1) / 2, tw / 2
    E, EI, S2, ode, ptw, best = [], [], [], 0.0, True, None
    for s in ss:
        lam, U = np.linalg.eigh(H0 + s * B)
        V = Q @ U
        va, vb = qa @ U, qb @ U
        m = abs(va) ** 2 + abs(vb) ** 2
        Fl = F_of(lam)
        S2.append((m * Fl).sum() / N)
        sup = (d[:, None] * abs(V) ** 2).max(0)
        bound = 4 * sum(size * abs(V[y]) ** 2 for size, idx, y in shells) + 20 * m * Fl
        ptw &= bool((sup <= bound * 1.001 + 1e-9).all())
        E.append(sup.mean())
        EI.append((abs(V[inI]) ** 2).max(0).mean())
        if best is None or E[-1] < best[0]:
            best = (E[-1], V, sup)
        for j in range(0, N, max(1, N // 6)):
            R = (s + 0.5j) * vb[j] * kb + (s - 0.5j) * va[j] * ka
            c = np.exp(-1j * lam[j] * x) * V[:, j] + 1j * (g.S @ (np.exp(-1j * lam[j] * x) * R))
            ode = max(ode, np.abs(c - c[g.M // 2]).max())
    grid = np.arange(-L, L, 0.5)
    intF = F_of(grid).sum() * 0.5 / N
    O = absorption_matrix(np.sqrt(best[2]))
    u = best[1] @ O.T
    fin = (np.sqrt(d)[:, None] * abs(u)).max(), abs(u[inI]).max()
    E, EI, S2 = np.array(E), np.array(EI), np.array(S2)
    print(f"{name:30s} N={N:3d} id {ident:+.0e} cross {cross} ode {ode:.0e} F/N {intF:5.2f} mF {(sw * S2).sum():5.2f} ptw {ptw} "
          f"E {(sw * E).sum():.2f} [{E.min():.2f},{E.max():.2f}] E_I {(sw * EI).sum():.2f} final {fin[0]:.2f} {fin[1]:.2f}", flush=True)
    return (sw * E).sum()


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    run("one point", [0.0])
    run("one point, multiplicity 12", [0.0] * 12)
    run("one point, multiplicity 32", [0.0] * 32)
    run("two clusters 20+20, D=30", [0.0] * 20 + [30.0] * 20)
    run("two clusters 24+24, D=36", [0.0] * 24 + [36.0] * 24)
    run("AP, step 2 pi/3 (orthogonal)", [2 * np.pi / 3 * j for j in range(40)])
    run("AP, step 1", [1.0 * j for j in range(40)])
    run("AP, step 3.8", [3.8 * j for j in range(50)])
    run("AP, step 2.05", [2.05 * j for j in range(60)])
    run("cluster 24 + AP step 2 pi", [0.0] * 24 + [2 * np.pi * (j + 1) for j in range(24)])
    run("AP of double points, step 5", [5.0 * j for j in range(25) for _ in range(2)])
    run("2^j, j<9", [2.0 ** j for j in range(9)])
    run("+-2^j with mult. 2^j/4", [s * 2.0 ** j for j in range(2, 7) for s in (1, -1) for _ in range(2 ** (j - 2))])
    for t in range(4):
        k = 10
        P = rng.uniform(-120, 120, k)
        m = np.minimum(18, np.ceil(rng.pareto(0.8, k))).astype(int)
        run(f"random clusters {t}", [p for p, q in zip(P, m) for _ in range(q)])
    run("random singles, density .3", list(rng.uniform(-100, 100, 60)))
    run("complex, strip |Im| < 2", list(rng.uniform(-40, 40, 30) + 1j * rng.uniform(-2, 2, 30)))
    run("complex, 3 clusters", [0.0] * 8 + [6 + 2j] * 6 + [-5 - 3j] * 6)
    run("real exponentials e^{kx}", [1j * t for t in np.linspace(-6, 6, 9)])
    run("e^{8x} times polynomials", [-8j] * 12)

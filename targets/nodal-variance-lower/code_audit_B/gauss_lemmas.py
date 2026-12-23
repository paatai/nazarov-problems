# Curated by Paata Ivanisvili
"""Lemmas 6.1 and 6.2 on correlation matrices P_n(p.q) of random points and on random projections."""
import numpy as np
from numpy.polynomial import legendre
from scipy.special import ndtr
from scipy.integrate import quad


def phi(x):
    return np.exp(-x * x / 2) / np.sqrt(2 * np.pi)


GL = np.polynomial.legendre.leggauss(40)


def cov_ind(b, c, r):
    """Cov(1{g>b},1{h>c}) for correlation r (Plackett): int_0^r phi_2(b,c;t) dt, vectorised"""
    t = np.arcsin(np.clip(r, -1, 1))[..., None] * (GL[0] + 1) / 2
    w = np.arcsin(np.clip(r, -1, 1))[..., None] * GL[1] / 2
    s = np.sin(t); q = np.cos(t) ** 2
    b = b[..., None]; c = c[..., None]
    return np.sum(w * np.exp(-(b * b - 2 * s * b * c + c * c) / (2 * q)) / (2 * np.pi), -1)


def cov_matrix(V, b):
    """V covariance of G; covariance matrix of the indicators 1{G_i>b_i}"""
    v = np.sqrt(np.diag(V)); bb = b / v
    R = V / np.outer(v, v)
    np.fill_diagonal(R, 0)
    C = cov_ind(np.broadcast_to(bb[:, None], R.shape), np.broadcast_to(bb[None], R.shape), R)
    C[np.diag_indices(len(b))] = ndtr(bb) * ndtr(-bb)
    return C


def min_signs(C, rng, tries=60):
    """local search for the signs with the smallest variance eps^T C eps"""
    m = len(C); best = np.inf
    w, U = np.linalg.eigh(C)
    for t in range(tries):
        e = np.sign(U[:, t % m] + 0.3 * rng.standard_normal(m) * (t >= m)) if t % 2 == 0 else rng.choice((-1.0, 1.0), m)
        e[e == 0] = 1
        while True:
            g = C @ e
            d = -4 * e * g + 4 * np.diag(C)       # change of the form when e_i is flipped
            i = np.argmin(d)
            if d[i] >= -1e-12:
                break
            e[i] *= -1
        best = min(best, e @ C @ e)
    return best, w[0] * m


rng = np.random.default_rng(5)
print("Lemma 6.1: smallest eigenvalue of S - (1-Q)/2 and tr Q against 4 E")
for n in (20, 60):
    for m in (8, 20, 45, 80):
        x = rng.standard_normal((m, 3)); x /= np.linalg.norm(x, axis=1)[:, None]
        if m > 20:           # some close pairs
            x[1::4] = x[0::4][: len(x[1::4])] + 0.5 / n * rng.standard_normal((len(x[1::4]), 3))
            x /= np.linalg.norm(x, axis=1)[:, None]
        G = legendre.legval(np.clip(x @ x.T, -1, 1), [0] * n + [1]); np.fill_diagonal(G, 1)
        E = (G ** 2).sum() - m
        worst = np.inf; rat = 0
        for _ in range(20):
            I = np.sort(rng.choice(m, m // 2, replace=False)); J = np.setdiff1d(np.arange(m), I)
            w, U = np.linalg.eigh(G)
            B = U[:, w < 0.5]
            P = B[I]
            uu, sv, _ = np.linalg.svd(P, full_matrices=False) if P.shape[1] else (np.zeros((len(I), 0)), np.zeros(0), None)
            uu = uu[:, sv > 1e-10]
            Q = uu @ uu.T
            S = G[np.ix_(I, I)] - G[np.ix_(I, J)] @ np.linalg.pinv(G[np.ix_(J, J)], rcond=1e-12) @ G[np.ix_(J, I)]
            worst = min(worst, np.linalg.eigvalsh(S - (np.eye(len(I)) - Q) / 2)[0])
            rat = max(rat, np.trace(Q) / (4 * E))
        print("  n=%d m=%d: E=%.2f, dim B=%d, min eig %.2e, max trQ/(4E)=%.3f" % (n, m, E, B.shape[1], worst, rat))

print("Lemma 6.2: smallest variance found over signs, lower bound by the smallest eigenvalue, c2 #I* - 2 trQ")
for m in (40, 80):
    for t in (1, 3, 6, 10, 15):
        for kind in ("spread", "concentrated"):
            A = rng.standard_normal((m, t))
            if kind == "concentrated":
                A *= np.exp(-3 * np.arange(m) / m)[:, None] * 3
            q, _ = np.linalg.qr(A)
            Q = q @ q.T
            b = rng.uniform(-1, 1, m)
            C = cov_matrix(np.eye(m) - Q, b)
            v, lam = min_signs(C, rng)
            Is = (np.abs(b) <= 1) & (np.diag(Q) <= 0.5)
            c2 = min(ndtr(z) * ndtr(-z) - phi(z) ** 2 for z in np.linspace(0, np.sqrt(2), 50))
            second = sum(ndtr(z) * ndtr(-z) - phi(z) ** 2 for z in (b / np.sqrt(1 - np.diag(Q)))[Is])
            print("  m=%d trQ=%d %-12s  min var %.2f  (eig bound %.2f)  sum of parts of order>=2: %.2f   c2#I*-2trQ = %.2f" % (
                m, t, kind, v, lam, second, c2 * Is.sum() - 2 * t))
z = np.sqrt(2) * 3 * np.sqrt(2)
print("c2(3 sqrt 2) = Phi(6)Phi(-6)-phi(6)^2 = %.3e" % (ndtr(z) * ndtr(-z) - phi(z) ** 2))
# the lemma needs the order >= 2 part: with one constraint sum G_i = 0 and b=0, all signs +, the first chaos cancels
m = 200; Q = np.ones((m, m)) / m; C = cov_matrix(np.eye(m) - Q, np.zeros(m))
print("one constraint, b=0, equal signs: Var/m = %.4f; 1/4 - 1/(2 pi) = %.4f" % (C.sum() / m, 0.25 - 1 / (2 * np.pi)))

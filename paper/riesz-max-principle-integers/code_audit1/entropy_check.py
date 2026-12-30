# Curated by Paata Ivanisvili
# Paper audit 1 of riesz-max-principle-integers (N047): tests of the algebra of Section 2 (Theorem 3).
# (a) (2.6): h'(t) = -E|m_t|^2 = D(t)-d for a law without density in R^2;
# (b) the identity in the proof of Lemma 2.2 for an arbitrary symmetric matrix field Q;
# (c) Section 2.2 (ii): tr_L DK_s(v) >= 0 for planes L of dimension m >= s+1, and (i): number of small eigenvalues;
# (d) Section 2.7: the field of Lebesgue measure on a ball of an m-plane is |S^{m-1}|u/m inside (kernel K_{m-1}).
import numpy as np
from math import gamma, pi

rng = np.random.default_rng(3)
d = 2
N = 9
X = rng.uniform(-1, 1, (N, d)) * np.array([1, .2])
w = rng.uniform(.2, 1, N)
w /= w.sum()
Q = []
for i in range(N):
    A = rng.normal(size=(d, d))
    Q.append(A @ A.T / 4)
Q = np.array(Q)


def quantities(t):
    r = np.exp(-t)
    H = r / 12
    ax = np.arange(-1 - 7 * r, 1 + 7 * r, H)
    P = np.stack(np.meshgrid(ax, ax, indexing="ij"), -1).reshape(-1, d)
    g = np.exp(-((P[:, None] - X[None]) ** 2).sum(-1) / (2 * r * r)) / (2 * pi * r * r) * w[None]
    p = g.sum(1)
    ok = p > 1e-290
    P, g, p = P[ok], g[ok], p[ok]
    post = g / p[:, None]
    Z = (P[:, None] - X[None]) / r
    m = np.einsum("pi,pia->pa", post, Z)
    h = -(p * np.log(p)).sum() * H ** d
    Em2 = (p * (m ** 2).sum(1)).sum() * H ** d
    Qs = np.einsum("pi,iab->pab", post, Q)
    lhs = (p * np.einsum("pa,pab,pb->p", m, Qs, m)).sum() * H ** d
    S = np.einsum("pi,pia,pib->pab", post, Z, Z)
    first = (p * np.einsum("pab,pba->p", Qs, S)).sum() * H ** d
    second = (p * np.einsum("pab,pba->p", Qs, S - np.einsum("pa,pb->pab", m, m))).sum() * H ** d  # = 1/2 E (Z-Z').Q''(Z-Z')
    return h, Em2, lhs, first - second


for t in (0.3, 1.0, 1.8, 2.6):
    e = 1e-3
    dh = (quantities(t + e)[0] - quantities(t - e)[0]) / (2 * e)
    h, Em2, lhs, rhs = quantities(t)
    print("(a) t=%.1f: h'=%.6f, -E|m_t|^2=%.6f   (b) E m.Q_*m=%.6f = %.6f" % (t, dh, -Em2, lhs, rhs))

worst = 1e9
cnt = 0
for _ in range(20000):
    dd = rng.integers(3, 9)
    s = rng.uniform(1, dd - 1.0001)
    m = int(np.floor(s + 1))
    mm = rng.integers(int(np.ceil(s + 1)), dd + 1) if np.ceil(s + 1) <= dd else dd
    v = rng.normal(size=dd)
    v /= np.linalg.norm(v)
    U, _ = np.linalg.qr(rng.normal(size=(dd, mm)))
    if mm >= s + 1:
        worst = min(worst, mm - (s + 1) * ((U.T @ v) ** 2).sum())
    # (i): A = E I-(s+1)M, eta_0 with (s+1)/(m+1) = 1-2 eta_0
    eta0 = (1 - (s + 1) / (m + 1)) / 2
    K = rng.integers(1, 6)
    vs = rng.normal(size=(K, dd)) * rng.uniform(0, 1, dd) ** 3
    vs /= np.linalg.norm(vs, axis=1)[:, None]
    ww = rng.uniform(0, 1, K)
    M = (vs.T * ww) @ vs
    E = ww.sum()
    lam = np.linalg.eigvalsh(E * np.eye(dd) - (s + 1) * M)
    cnt += (np.abs(lam) <= eta0 * E).sum() > m
print("(c) min of m-(s+1)|P_L v|^2 over 20000 random cases: %.2e (>=0); violations of (i): %d" % (worst, cnt))

for m in (2, 3):
    Nn = 1.0
    n = 700 if m == 2 else 130
    H = 2 * Nn / n
    ax = -Nn + H / 2 + H * np.arange(n)
    G = np.stack(np.meshgrid(*([ax] * m), indexing="ij"), -1).reshape(-1, m)
    G = G[(G ** 2).sum(1) < Nn ** 2]
    u = np.zeros(m)
    u[0] = round(0.4 / H) * H  # a corner/centre symmetric position of the grid
    u[1] = round(0.2 / H) * H
    D = u - G
    R = np.sqrt((D ** 2).sum(1))
    F = (D / R[:, None] ** m).sum(0) * H ** m
    print("(d) m=%d: field %s, |S^{m-1}|u/m = %s" % (m, np.round(F, 4), np.round(2 * pi ** (m / 2) / gamma(m / 2) / m * u, 4)))

# Curated by Paata Ivanisvili
# Second check of Supplement B (one weight, Hilbert transform alone): independent Galerkin computation.
# Weights: sigma = 8^N on the last generation, 8^k/kap on Z_I minus J_I, 8^k*eta/B on J_I, 1/kap off [0,1); w = 1/sigma.
# (kap, B) = (N^2, N^3): parameters of the auditor;  (kap, B) = (N, N^2): sharp version.
# Also printed: the norms of the pieces H: gamma->lambda, rho->lambda (claim: <= C N^(1/2) in the sharp version),
# rho->v, and the lower bounds for the sparse operator and for M.  Floating point, evidence only.
import sys
import numpy as np


def F(t):
    a = np.abs(t)
    return np.where(a > 0, t * np.log(np.where(a > 0, a, 1.0)), 0.0)


def double_integral(a, b):
    """D_ij = int_{E_i} int_{E_j} dy dx / (x - y), E_i = (a_i, b_i)"""
    c, h = (a + b) / 2, (b - a)
    d = c[:, None] - c[None]
    mx = np.maximum(h[:, None], h[None])
    far = np.abs(d) > 30 * mx
    dd = np.where(far, d, 1.0)
    ser = h[:, None] * h[None] / dd * (1 + (h[:, None] ** 2 + h[None] ** 2) / (12 * dd ** 2))
    s = mx
    A, B, D = h[:, None] / 2 / s, h[None] / 2 / s, d / s
    ex = s * (F(D + A + B) - F(D - A + B) - F(D + A - B) + F(D - A - B))
    return np.where(far, ser, ex)


def cuts(p, q, m):
    """m subintervals of (p,q), graded towards both ends"""
    t = (1 - np.cos(np.pi * np.arange(m + 1) / m)) / 2
    return p + (q - p) * t


def build(N, kap, B, eta, sub):
    lev = [[(0.0, 1.0)]]
    for k in range(N):
        lev.append([c for p, l in lev[-1] for c in ((p + l / 4, l / 16), (p + 3 * l / 4, l / 16))])
    P = np.array(lev[N])
    c, h, dens = P[:, 0] + P[:, 1] / 2, P[0, 1], 8.0 ** N

    def Hg(x):
        return dens * np.sum(np.log(np.abs((x - c + h / 2) / (x - c - h / 2))))

    pieces = []  # (a, b, sigma, gamma, rho, lam, v, w3)
    for p, l in lev[N]:
        pieces.append((p, p + l, dens, dens, 0, 0, 0, 1 / dens))
    zmax = 0
    for k in range(N):
        s = 8.0 ** k
        for p, l in lev[k]:
            a, b = p + 3 * l / 8, p + 5 * l / 8
            assert Hg(a) > 0 > Hg(b)
            for _ in range(70):
                m = (a + b) / 2
                if Hg(m) > 0:
                    a = m
                else:
                    b = m
            z, e = (a + b) / 2, eta * l
            zmax = max(zmax, abs(Hg(z + e)) / s / eta, abs(Hg(z - e)) / s / eta)
            for u, v in ((p, p + l / 4), (p + 5 * l / 16, z - e), (z + e, p + 3 * l / 4), (p + 13 * l / 16, p + l)):
                pieces.append((u, v, s / kap, 0, s, 0, 1 / s, 0))
            pieces.append((z - e, z + e, s * eta / B, 0, s, 1 / (eta * s), 1 / s, 0))
    for j in range(12):
        for sg in (-1, 1):
            u, v = (2.0 ** j - 1), (2.0 ** (j + 1) - 1)
            pieces.append((-v, -u, 1 / kap, 0, 1, 0, 1, 0) if sg < 0 else (1 + u, 1 + v, 1 / kap, 0, 1, 0, 1, 0))
    pieces.sort()
    a, b, rest = [], [], []
    for q in pieces:
        t = cuts(q[0], q[1], sub)
        a += list(t[:-1])
        b += list(t[1:])
        rest += [q[2:]] * sub
    return lev, np.array(a), np.array(b), np.array(rest), zmax


def opnorm(M, it=200):
    x = np.random.default_rng(3).standard_normal(M.shape[1])
    lam = 0
    for _ in range(it):
        y = M @ (x / np.linalg.norm(x))
        lam = np.linalg.norm(y)
        x = M.T @ y
    return lam


for name, ek, eB in (("kap=N^2, B=N^3", 2, 3), ("kap=N, B=N^2", 1, 2)):
    print(name)
    print(" N sub |  [w]_A2/B   |H|_w/B^.5   sparse/(B N)^.5   M/(B N)^.5  sparse/|H| | g->lam   rho->lam/N^.5   rho->v/N   g->v/N^.5 | max |H gamma|/(eta 8^k) on dJ")
    for N, sub in ((2, 6), (3, 6), (4, 6), (5, 5), (6, 4), (7, 3)):
        kap, B, eta = float(N) ** ek, float(N) ** eB, 1 / (32 * np.sqrt(N))
        lev, a, b, R, zm = build(N, kap, B, eta, sub)
        h = b - a
        sig, gam, rho, lam, v, w3 = R.T
        w = 1 / sig
        D = double_integral(a, b) / np.sqrt(h[:, None] * h[None])
        nr = lambda s1, w1: opnorm(np.sqrt(w1)[:, None] * D * np.sqrt(s1)[None])
        nH = nr(sig, w)
        n1, n2, n3, n4 = nr(gam, lam), nr(rho, lam), nr(rho, v), nr(gam, v)
        # A_2 over unions of consecutive pieces
        S, W = np.concatenate([[0], np.cumsum(sig * h)]), np.concatenate([[0], np.cumsum(w * h)])
        X = np.concatenate([a, [b[-1]]])
        A2 = max(np.max((S[i + 1:] - S[i]) * (W[i + 1:] - W[i]) / (X[i + 1:] - X[i]) ** 2) for i in range(len(a)))
        mid = (a + b) / 2
        inn = (mid > 0) & (mid < 1)
        A, Mx = np.zeros(len(a)), np.zeros(len(a))
        for k in range(N):
            for p, l in lev[k]:
                i = (mid > p) & (mid < p + l)
                av = np.sum(sig[i] * h[i]) / l
                A += i * av
                Mx = np.maximum(Mx, i * av)
        tot = np.sum((sig * h)[inn])
        sp, mx = np.sqrt(np.sum(A ** 2 * w * h) / tot), np.sqrt(np.sum(Mx ** 2 * w * h) / tot)
        print(" %d  %d  | %8.3f %10.3f %14.3f %12.3f %11.3f | %6.3f %10.3f %12.3f %10.3f | %.2f"
              % (N, sub, A2 / B, nH / B ** .5, sp / (B * N) ** .5, mx / (B * N) ** .5, sp / nH, n1, n2 / N ** .5, n3 / N, n4 / N ** .5, zm))
        sys.stdout.flush()

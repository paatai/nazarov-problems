"""Sanity checks for the two examples (numerical, not used in the proofs).
Curated by Paata Ivanisvili

Point-cloud models, p = 2, m = 2, r = 4: the weights are replaced by point masses
(one point per block), the diagonal (local) part of the operators is omitted.
form(f1,f2,g) = sum_{x,y1,y2} K(x,y1,y2) f1(y1) sigma(y1) f2(y2) sigma(y2) g(x) w(x),
norms: f_j in l^4(sigma), g in l^2(w).  The norm is estimated from below by alternating
maximization from several random starts.

Model 1 (Section 6, n = 2): core of w at 0, w-mass 1/J on each annulus, sigma-peaks at -2^{-i}e_2.
Model 2 (Section 7, n = 1): w-core = 2^J leaves of a Cantor tree with ratio lam, sigma-peaks at the centres.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

rng = np.random.default_rng(1)


def norm_form(K, s, w, starts=6, iters=60):
    """K[x,y1,y2]; returns a lower bound for the norm on l^4(s) x l^4(s) x l^2(w)."""
    nx, n1, n2 = K.shape
    best = 0.0
    A = K * w[:, None, None] * s[None, :, None] * s[None, None, :]
    for t in range(starts):
        f1 = np.abs(rng.normal(size=n1)) if t % 2 == 0 else rng.normal(size=n1)
        f2 = np.abs(rng.normal(size=n2)) if t % 2 == 0 else rng.normal(size=n2)
        f1 = f1 / s ** 0.25
        f2 = f2 / s ** 0.25
        f1 /= (np.sum(np.abs(f1) ** 4 * s)) ** 0.25
        f2 /= (np.sum(np.abs(f2) ** 4 * s)) ** 0.25
        val = 0.0
        for _ in range(iters):
            B = np.tensordot(A, f2, axes=([2], [0]))        # x,y1
            v = B @ f1
            g = v / w
            ng = np.sqrt(np.sum(g ** 2 * w))
            g = g / ng
            u = g @ B                                        # y1
            h = u / s
            f1 = np.sign(h) * np.abs(h) ** (1 / 3)
            f1 /= (np.sum(np.abs(f1) ** 4 * s)) ** 0.25
            C = np.tensordot(g, A, axes=([0], [0]))          # y1,y2
            u = f1 @ C
            h = u / s
            f2 = np.sign(h) * np.abs(h) ** (1 / 3)
            f2 /= (np.sum(np.abs(f2) ** 4 * s)) ** 0.25
            val = float(np.sum(u * f2))
        best = max(best, abs(val))
    return best


def model1(J, L0=2):
    n, r = 2, 4
    ang = np.pi * np.arange(6) / 3.0            # no point near the direction -e_2 of the peaks
    X, w, s, lab = [np.zeros(2)], [1.0], [2.0 ** (-J * n * r / (r - 1))], [-1]
    for l in range(J):
        for a in ang:
            X.append(0.75 * 2.0 ** (-l) * np.array([np.cos(a), np.sin(a)]))
            m = 1.0 / (6 * J)
            w.append(m)
            s.append((m * 2.0 ** (l * n)) ** (-1.0 / (r - 1)) * 2.0 ** (-l * n) / 6)
            lab.append(l)
    core_and_annuli = len(X)
    for i in range(1, J - L0):
        X.append(-2.0 ** (-i) * np.array([0.0, 1.0]))
        w.append(1e-12)
        s.append(J ** ((r + 1) / (r - 1)) * 2.0 ** (-i * n * r / (r - 1)))
        lab.append(100 + i)
    X, w, s = np.array(X), np.array(w), np.array(s)
    d = X[:, None, :] - X[None, :, :]
    sq = np.sum(d ** 2, axis=2)
    den = (sq[:, :, None] + sq[:, None, :]) ** 2.5
    ok = (sq[:, :, None] > 0) & (sq[:, None, :] > 0)
    den[~ok] = np.inf
    out = []
    for coord in (0, 1):
        K1 = d[:, :, None, coord] / den
        K2 = d[:, None, :, coord] / den
        out.append(max(norm_form(K1, s, w), norm_form(K2, s, w)))
    # sparse form: cubes = balls of radius 2^{1-i}, i = 1..J-L0-1, test function of Section 6.3
    pk = np.arange(core_and_annuli, len(X))
    f = np.zeros(len(X))
    f[pk] = (len(pk) * s[pk]) ** (-0.25)
    tot = 0.0
    for i in range(1, J - L0):
        inside = np.sqrt(np.sum(X ** 2, axis=1)) <= 2.0 ** (-i) * 1.0001
        tot += (np.sum((f * s)[inside]) / 2.0 ** (-i * n)) ** 2
    return out[0], out[1], tot * np.sqrt(w[0])


def model2(J, lam=1.0 / 64):
    r = 4
    chi = np.sqrt(J)
    centres = [np.array([0.0])]
    for k in range(J):
        c, ell = centres[-1], lam ** k
        centres.append(np.concatenate([c - ell / 4, c + ell / 4]))
    x = centres[J]
    w = np.full(len(x), 2.0 ** (-J))
    y, s, lev = [], [], []
    for k in range(J):
        ell = lam ** k
        y.append(centres[k])
        s.append(np.full(2 ** k, (2.0 ** (k / r) * ell * J ** (1 / r) * chi) ** (r / (r - 1))))
        lev.append(np.full(2 ** k, k))
    y, s, lev = np.concatenate(y), np.concatenate(s), np.concatenate(lev)
    d = x[:, None] - y[None, :]
    den = (d[:, :, None] ** 2 + d[:, None, :] ** 2) ** 1.5
    N = max(norm_form(d[:, :, None] / den, s, w), norm_form(d[:, None, :] / den, s, w))
    # sparse form with the test function of 7.7
    f = (2.0 ** (-lev) / (J * s)) ** 0.25
    val = np.zeros(len(x))
    for k in range(J):
        idx = np.where(lev == k)[0]
        near = np.abs(x[:, None] - y[idx][None, :]) <= lam ** k / 2
        val += near @ ((f[idx] * s[idx] / lam ** k) ** 2)
    A = np.sqrt(np.sum(val ** 2 * w))
    return N, A


if __name__ == "__main__":
    print("Model 1: n=2, m=2, p=2;  J, |R_1|/J^2, |R_2|/J^3, sparse/J^3")
    for J in (6, 9, 12, 16, 22, 30, 40):
        a, b, c = model1(J)
        print(J, round(a / J ** 2, 3), round(b / J ** 3, 4), round(c / J ** 3, 4), flush=True)
    print("Model 2: n=1, m=2, p=2;  J, |R|, |R|/J^1.5, sparse/J^2, sparse/|R|")
    for J in (2, 3, 4, 5, 6, 7):
        N, A = model2(J)
        print(J, round(N, 3), round(N / J ** 1.5, 3), round(A / J ** 2, 3), round(A / N, 3), flush=True)

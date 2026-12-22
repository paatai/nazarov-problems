"""Curated by Paata Ivanisvili
Independent test of Section 9.1 (Theorem 1.9) of version 2: Lemmas 9.3, 9.4 and the L^2 step of Proposition 9.5. Evidence only.
Phi is computed from its DEFINITION (two reciprocal Gamma functions times the product over the zeros), not from formula (9.5).
All junctions are multiples of 1/1024, so the cosets are exact in floating point arithmetic. kappa = 1."""
import sys, time
import numpy as np
from scipy.special import gammaln
rng = np.random.default_rng(20261222)
RHO = 2 ** .25


def zeros_between(q, g):
    """points of Z in [q_1, q_n)"""
    out = []
    for i in range(len(q) - 1):
        L = q[i + 1] - g[i + 1] - q[i]; assert L == round(L) and L >= 0 and q[i + 1] - q[i] >= 1, (i, L)
        out.append(q[i] + np.arange(int(L) + 1))
    return np.concatenate(out) if out else np.zeros(0)


def logPhi(y, q, g, mid, skip=None):
    """log|Phi(y)|; with skip: log|Phi'(y)| at zeros y (the vanishing factor is left out)"""
    y = np.asarray(y, float); r = np.empty(len(y))
    for c in np.array_split(np.arange(len(y)), max(1, len(y) * max(1, len(mid)) // 2 ** 24)):
        D = np.abs(y[c, None] - mid[None, :])
        if skip is not None: D[D == 0] = 1.
        with np.errstate(divide='ignore'): r[c] = np.log(D).sum(1)
    a, b = y - q[0] + g[0], q[-1] - y                                       # arguments of h
    with np.errstate(all='ignore'):
        la, lb = -gammaln(a), -gammaln(b)
    if skip is not None:                                                    # |h'(-l)| = l!
        for x, l in ((a, la), (b, lb)):
            z = (x <= 0) & (x == np.round(x)); l[z] = gammaln(-x[z] + 1)
    return r + la + lb


def dist(y, q, g, mid):
    lo, hi = min(y.min(), q[0]) - 3, max(y.max(), q[-1]) + 3
    Z = np.concatenate([(q[0] - g[0] - np.arange(0, q[0] - g[0] - lo + 2))[::-1], mid, q[-1] + np.arange(0, hi - q[-1] + 2)])
    i = np.clip(np.searchsorted(Z, y), 1, len(Z) - 1); return np.minimum(np.abs(y - Z[i - 1]), np.abs(Z[i] - y)), Z


def lemma92(trials):
    worst = 0
    for _ in range(trials):
        n = int(rng.integers(1, 9)); g = rng.integers(256, 1537, n) / 1024.; q = [rng.integers(-2000, 2000) / 1024.]
        for i in range(1, n):
            L = int(rng.choice([0, 0, 1, 2, 5, 30, 200])); d = L + g[i]
            q.append(q[-1] + (d if d >= 1 else d + 1))                      # q_{i+1}-q_i >= 1
        q = np.array(q); mid = zeros_between(q, g)
        y = np.concatenate([rng.uniform(q[0] - 40, q[-1] + 40, 1500), (q[:, None] + rng.uniform(-2, 2, (n, 60))).ravel(), (q[:, None] - rng.uniform(0, 1, (n, 60))).ravel()])
        d, _ = dist(y, q, g, mid); ok = d > 1e-7; y, d = y[ok], d[ok]
        r = logPhi(y, q, g, mid) - np.log(d) - ((1 - g) * np.log1p(np.abs(y[:, None] - q))).sum(1)
        S = max((1 / (1 + np.abs(y[:, None] - q))).sum(1).max(), 1); worst = max(worst, np.abs(r).max() / S)
    return worst


def chain(jumps, k0, first=0.):
    """positive junctions p_2..p_s with g_i in (1/4,5/4]; runs double their starting point; jumps = g_i mod 1 in 1/1024"""
    p = [2. ** k0 + first]; g = []
    for u in jumps:
        gi = u if u > .25 else u + 1.; start = np.ceil(2 * p[-1] - (p[-1] + gi)) + p[-1] + gi; p.append(start); g.append(gi)
    return p, g


def junctions(p, g, k):
    t = [(x, -(1 - gi) / 2) for a, gi in zip(p[1:], g) for x in (a / RHO, a * RHO)]
    tau = next(lo for lo in (2. ** k, RHO * 2. ** k) if not any(lo <= x < RHO * lo for x, _ in t))
    t = sorted(t + [(tau * RHO ** (l / 9), -.25) for l in range(1, 9)]); q, G = list(p[1:]), list(g)
    right = p[1] - g[0] if g else p[0]                                      # a point of the coset of the first run
    for x, s in t:
        nt = right - np.ceil(right + x); assert x <= -nt < x + 1, (x, nt)   # -t' in right+Z with t' in [x,x+1)
        q.insert(0, nt); G.insert(0, 1 - s); right = nt - (1 - s)
    # multiples of 1/2048 up to rounding: snap
    return np.array(q), np.array(G)


def size(y, q, g, k, mid):
    A = np.abs(y[:, None] - q); i = A.argmin(1); d = 1 + np.minimum(np.abs(y), A[np.arange(len(y)), i]); w = (d / (1 + np.abs(y))) ** (1 - g)[i]
    return w, w / (1 + 2. ** -k * np.abs(y)) ** 2


def block(p, g, k):
    q, G = junctions(p, g, k); mid = zeros_between(q, G); lk = k * np.log(4)
    y = np.concatenate([rng.uniform(-2. ** (k + 3), 2. ** (k + 3), 1200), rng.uniform(1.5 * q[0], 1.5 * max(q[-1], 2. ** (k + 2)), 600), (q[:, None] + np.array([-300, -40.3, -6.2, -1.4, -.6, -.1, .1, .7, 5.3, 33.1, 290])).ravel()])
    d, Z = dist(y, q, G, mid); ok = d > 1e-6; y, d = y[ok], d[ok]; r = logPhi(y, q, G, mid) + lk - np.log(d) - np.log(size(y, q, G, k, mid)[1])
    res = []; edge = p + [np.inf]
    for i in range(len(p)):
        lam = Z[(Z >= 2. ** k) & (Z < 2. ** (k + 1)) & (Z >= edge[i]) & (Z < edge[i + 1])]
        if i == 0: lam = Z[(Z >= 2. ** k) & (Z < 2. ** (k + 1)) & (Z < edge[1])]
        if not len(lam): continue
        assert np.all((lam - lam[0]) == np.round(lam - lam[0]))
        ld = logPhi(lam, q, G, mid, True) + lk; x = np.arange(np.floor(2. ** (k - 1)), 2. ** (k + 2)) + lam[0] % 1.; x = x[(x >= 2. ** (k - 1)) & (x < 2. ** (k + 2))]
        x = x[dist(x, q, G, mid)[0] > 0]                                    # points of the coset of the run in H that are not zeros of Phi
        far = np.concatenate([np.arange(-2. ** (k + 4), 2. ** (k - 1)), np.arange(2. ** (k + 2), 2. ** (k + 4))]) + lam[0] % 1.; far = far[(far < 2. ** (k - 1)) | (far >= 2. ** (k + 2))]
        far = far[dist(far, q, G, mid)[0] > 0]; lf = logPhi(far, q, G, mid) + lk; Vf = np.zeros(len(far))
        for c in np.array_split(np.arange(len(far)), max(1, len(far) * len(lam) // 2 ** 24)): Vf[c] = (np.exp(lf[c, None] - ld[None, :]) / np.abs(far[c, None] - lam[None, :])).sum(1)
        Af = 2. ** -k * (Vf ** 2).sum()
        if not len(x): res.append((0., len(lam), 0, 0., Af)); continue
        lx = logPhi(x, q, G, mid) + lk; V = np.zeros(len(x))
        for c in np.array_split(np.arange(len(x)), max(1, len(x) * len(lam) // 2 ** 24)): V[c] = (np.exp(lx[c, None] - ld[None, :]) / np.abs(x[c, None] - lam[None, :])).sum(1)
        w = size(x, q, G, k, mid)[0]; near = [a for a in (edge[i] if i else None, edge[i + 1]) if a not in (None, np.inf)]
        v = 1 + np.min([np.abs(x - a) for a in near], 0); bound = w + (2. ** k / v) ** .25
        res.append((2. ** -k * (V ** 2).sum(), len(lam), len(x), (V / bound).max(), Af))     # 2^k * sum over y of (2^-k sum_lambda |..|)^2
    return r.min(), r.max(), res


if __name__ == '__main__':
    t0 = time.time(); print('Lemma 9.3: max |log(|Phi|/(dist prod))| / max(1, sup sum) over 400 random junction sets: %.2f' % lemma92(400), flush=True)
    print('Lemma 9.4 and (9.14). A = 2^k sum_{y in x+Z, y in H, Phi(y)!=0} (2^-k sum_lambda |Phi(y)/(Phi\'(lambda)(y-lambda))|)^2, absolute values as in the proof; q = max of the quotient in (9.14); far = the same sum over the y outside H, |y| < 2^(k+4)')
    k0 = 6; name = {'1/2': .5, '.26': 266 / 1024, '.25': .25, '.75': .75, '0': 0.}
    for lab in ('1/2', '.26', '.25', '.75', 'alternating .26/.74', 'random'):
        for s in (3, 5, 7, 9):
            for k in (7, 8, 9, 10):
                if lab == 'random': j = rng.integers(0, 1024, s - 1) / 1024.
                elif lab[0] == 'a': j = np.array([(266, 758)[i % 2] / 1024 for i in range(s - 1)])
                else: j = np.full(s - 1, name[lab])
                lo, hi, res = block(*chain(j, k0), k); print(f'jump {lab:20s} s={s} k={k:2d}  log-quotient Lemma 9.4 in [{lo:6.2f},{hi:6.2f}]  ' + '  '.join('A=%.3g q=%.3g far=%.3g (|P|=%d)' % (a, e, f, m) for a, m, n, e, f in res), flush=True)
    print('time %.0f s' % (time.time() - t0))

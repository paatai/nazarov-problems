# Curated by Paata Ivanisvili
# Exact cost of a head K for the weight e^{2L chi_F}: cost(K) = 1/dist(e_0, span{(d_k,...,d_0)}), d = coefficients of exp(L(Psi - nu)).
import numpy as np, math, sys, time
from flint import acb, arb, acb_series, acb_mat, ctx
ctx.prec = 1000

def threshold_intervals(ks, phases, beta, weights=None, grid=2**17):
    # F^c = {S > tau}, |F^c| = beta, S = sum w cos(2 pi k x + phase)
    x = (np.arange(grid) + 0.5) / grid
    w = np.ones(len(ks)) if weights is None else np.asarray(weights)
    S = np.zeros(grid)
    for k, p, c in zip(ks, phases, w):
        S += c * np.cos(2 * np.pi * k * x + p)
    tau = np.quantile(S, 1 - beta)
    def f(t):
        return sum(c * np.cos(2 * np.pi * k * t + p) for k, p, c in zip(ks, phases, w)) - tau
    g = S - tau
    sign = g > 0
    idx = np.nonzero(sign != np.roll(sign, -1))[0]
    cross = []
    for i in idx:
        a = x[i]; b = a + 1.0 / grid
        fa = f(a)
        for _ in range(40):
            m = 0.5 * (a + b)
            fm = f(m)
            if (fa > 0) == (fm > 0):
                a, fa = m, fm
            else:
                b = m
        cross.append(0.5 * (a + b))
    cross = np.sort(np.array(cross))
    up = f(cross + 1e-9) > 0
    ints = []
    n = len(cross)
    for i in range(n):
        if up[i]:
            ints.append((cross[i], cross[(i + 1) % n] + (1.0 if i + 1 == n else 0.0)))
    return ints                                       # intervals of F^c

def psi_minus_nu(comp, Q):
    # comp = intervals of F^c; chi_F = 1 - chi_{F^c}
    beta = sum(b - a for a, b in comp)
    pi = arb.pi()
    s = [acb(0)] * (Q + 1)
    A = [arb(float(a)) for a, b in comp]
    B = [arb(float(b)) for a, b in comp]
    for m in range(1, Q + 1):
        z = acb(0)
        for a, b in zip(A, B):
            z += (acb(0, -2 * m) * pi * a).exp() - (acb(0, -2 * m) * pi * b).exp()
        chat = z / (acb(0, 2 * m) * pi)               # hat chi_{F^c}(m)
        s[m] = -2 * chat
    return beta, s

def delta_series(s, L, Q):
    # exp(L*s) mod z^(Q+1); ctx.cap (default 10) bounds the length of every series operation, so it must be raised
    old = ctx.cap; ctx.cap = max(old, Q + 1)
    e = acb_series([acb(L) * c for c in s], Q + 1).exp()
    out = [e[i] for i in range(Q + 1)]
    ctx.cap = old
    return out

def cost(delta, K):
    K = sorted(K)
    n = len(K)
    G = acb_mat(n, n)
    for i, k in enumerate(K):
        for j, l in enumerate(K):
            if l < k:
                continue
            t = acb(0)
            for p in range(1, k + 1):
                t += delta[k - p] * delta[l - p].conjugate()
            G[i, j] = t
            G[j, i] = t.conjugate()
    b = acb_mat(n, 1, [delta[k] for k in K])
    x = G.solve(acb_mat(n, 1, [delta[k] for k in K]))
    val = acb(1)
    for i in range(n):
        val += b[i, 0].conjugate() * x[i, 0]
    return math.sqrt(float(val.real))                  # cost(K), >= 1

def single(delta, k):
    a = sum(abs(delta[q]) ** 2 for q in range(k))
    return math.sqrt(float(1 + abs(delta[k]) ** 2 / a))

def growth(delta, k):
    return math.sqrt(float(sum(abs(delta[q]) ** 2 for q in range(k + 1))))

def greedy(delta, blocks):
    # v_0 = 1; for each block B (sorted), W = minimal-norm correction with frequencies in (kappa, max B]
    v = {0: acb(1)}; kappa = 0
    for B in blocks:
        B = sorted(B); top = B[-1]; m = len(B)
        R = []
        for k in B:
            t = acb(0)
            for f, c in v.items():
                if f <= k:
                    t += c * delta[k - f]
            R.append(t)
        G = acb_mat(m, m)
        for i, k in enumerate(B):
            for j, l in enumerate(B):
                t = acb(0)
                for f in range(kappa + 1, min(k, l) + 1):
                    t += delta[k - f] * delta[l - f].conjugate()
                G[i, j] = t
        y = G.solve(acb_mat(m, 1, [-r for r in R]))
        for f in range(kappa + 1, top + 1):
            t = acb(0)
            for i, k in enumerate(B):
                if f <= k:
                    t += delta[k - f].conjugate() * y[i, 0]
            v[f] = t
        kappa = top
    return math.sqrt(float(sum((abs(c) ** 2 for c in v.values()), arb(0)).mid()))

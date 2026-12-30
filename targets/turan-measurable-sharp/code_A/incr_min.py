# Curated by Paata Ivanisvili
# Test: is min over the removed frequency of the increment K_Lambda - K_{Lambda minus lambda_j} at x at most the
# polynomial increment (2n-1) P_{n-1}(2T/delta-1)^2/delta ?  Also: the same for the better of the two extreme frequencies.
import sys, numpy as np
from flint import acb, arb, acb_mat, ctx
from scipy.optimize import minimize
ctx.prec = 200

def gram(lam, ivs, x):
    n = len(lam)
    L = [arb(float(v)) for v in lam]
    G = acb_mat(n, n)
    for i in range(n):
        for j in range(i, n):
            if i == j:
                s = sum((arb(b) - arb(a) for a, b in ivs), arb(0))
                G[i, i] = acb(s)
                continue
            d = L[j] - L[i]
            s = acb(0)
            for (a, b) in ivs:
                m = (arb(a) + arb(b)) / 2 - arb(x)
                h = (arb(b) - arb(a)) / 2
                s += acb(0, d * m).exp() * 2 * (d * h).sin() / d
            G[i, j] = s
            G[j, i] = s.conjugate()
    return G

def Kfromgram(G):
    n = G.nrows()
    r = G.solve(acb_mat(n, 1, [acb(1)] * n))
    s = acb(0)
    for i in range(n):
        s += r[i, 0]
    return s.real

def sub(G, idx):
    m = len(idx)
    H = acb_mat(m, m)
    for a, i in enumerate(idx):
        for b, j in enumerate(idx):
            H[a, b] = G[i, j]
    return H

def leg(n, x):
    p0, p1 = arb(1), arb(x)
    if n == 0:
        return p0
    for k in range(1, n):
        p0, p1 = p1, ((2 * k + 1) * arb(x) * p1 - k * p0) / (k + 1)
    return p1

def incs(lam, ivs, x):
    G = gram(lam, ivs, x)
    n = len(lam)
    K = Kfromgram(G)
    out = []
    for j in range(n):
        idx = [i for i in range(n) if i != j]
        out.append(float((K - Kfromgram(sub(G, idx))).mid()))
    return float(K.mid()), out

def polinc(n, delta, T=1.0):
    return float(((2 * n - 1) * leg(n - 1, arb(2 * T) / arb(delta) - 1) ** 2 / arb(delta)).mid())

def decode(z, n, m, delta):
    gaps = np.abs(z[:n - 1]) + 1e-3
    lam = np.concatenate([[0.0], np.cumsum(gaps)])
    w = np.exp(np.clip(z[n - 1:n - 1 + m], -8, 8)); w = w / w.sum() * delta
    g = np.exp(np.clip(z[n - 1 + m:n - 1 + 2 * m], -8, 8)); g = g / g.sum() * (1 - delta)
    ivs = []; x = 0.0
    for i in range(m):   # last interval may leave a gap before 1 only if m+1 gaps were used; here E starts anywhere, x=1 is the far point
        ivs.append((x, x + w[i])); x += w[i] + g[i]
    return lam, ivs

def run(n, m, delta, kind, tries, seed):
    rng = np.random.default_rng(seed)
    base = polinc(n, delta)
    def f(z):
        lam, ivs = decode(z, n, m, delta)
        try:
            K, inc = incs(lam, ivs, 1.0)
        except Exception:
            return 0.0
        if kind == 'min':
            v = min(inc)
        elif kind == 'ext':
            v = min(inc[0], inc[-1])
        elif kind == 'max':
            v = max(inc)
        elif kind == 'top':
            v = inc[-1]
        if not np.isfinite(v) or v <= 0:
            return 0.0
        return -np.log(v / base)
    best = (-1e9, None)
    for t in range(tries):
        z = np.concatenate([rng.uniform(0.05, 10, size=n - 1) * rng.choice([0.1, 0.5, 1, 2]), rng.normal(size=2 * m)])
        r = minimize(f, z, method='Nelder-Mead', options=dict(maxiter=350, xatol=1e-3, fatol=1e-6))
        if -r.fun > best[0]:
            best = (-r.fun, r.x)
    lam, ivs = decode(best[1], n, m, delta)
    print(kind, 'n', n, 'm', m, 'delta', delta, 'max log ratio %.5f' % best[0], 'lam', np.round(lam, 3), 'E', [tuple(np.round(v, 3)) for v in ivs])
    sys.stdout.flush()

if __name__ == '__main__':
    for kind in ('min', 'ext', 'top', 'max'):
        for n in (3, 4):
            for delta in (0.9, 0.5, 0.15):
                for m in (1, 2):
                    run(n, m, delta, kind, 4, 100 * n + m)

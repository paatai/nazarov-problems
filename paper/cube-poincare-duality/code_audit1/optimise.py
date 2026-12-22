# Curated by Paata Ivanisvili
"""Audit 1.  Adversarial numerical optimisation (evidence only).

Q-problem:  maximise  rho_q(g) = (|E g|^q + E|Tg|^q) / E|g|^q       (Theorem 2: <= 1 for 2<=q<=4)
P-problem:  maximise  rho_p(f) = (E|f|^p - |E f|^p) / E|grad f|^p   (Theorem 1: <= 1 for 4/3<=p<=2)
L-BFGS with exact gradients from random and structured starts.
"""
import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"
import sys, itertools, time
import numpy as np
from scipy.optimize import minimize


def setup(n):
    X = np.array(list(itertools.product((1, -1), repeat=n)))
    N = 1 << n
    subs = [c for k in range(n + 1) for c in itertools.combinations(range(n), k)]
    W = np.array([[np.prod(x[list(S)]) if S else 1 for S in subs] for x in X], float)   # N x 2^n
    sz = np.array([len(S) for S in subs])
    D = [W @ np.diag([1.0 if j in S else 0.0 for S in subs]) @ W.T / N for j in range(n)]
    T = [W @ np.diag([1.0 / len(S) if j in S else 0.0 for S in subs]) @ W.T / N for j in range(n)]
    return X, W, sz, np.array(D), np.array(T)


def rho_q(g, T, q):
    N = len(g)
    m = g.mean()
    h = T @ g                                    # n x N
    r2 = (h ** 2).sum(0)
    r = np.sqrt(r2)
    A = abs(m) ** q + (r ** q).mean()
    B = (np.abs(g) ** q).mean()
    dA = q * abs(m) ** (q - 1) * np.sign(m) / N * np.ones(N)
    w = q * r ** (q - 2) / N
    dA = dA + np.einsum("jx,jxy->y", h * w, T)
    dB = q * np.abs(g) ** (q - 1) * np.sign(g) / N
    return A / B, dA / B - A * dB / B ** 2


def rho_p(f, D, p, eps=0.0):
    N = len(f)
    m = f.mean()
    h = D @ f
    r2 = (h ** 2).sum(0) + 1e-300
    r = np.sqrt(r2)
    A = (np.abs(f) ** p).mean() - abs(m) ** p
    B = (r ** p).mean()
    dA = p * np.abs(f) ** (p - 1) * np.sign(f) / N - p * abs(m) ** (p - 1) * np.sign(m) / N
    w = p * r ** (p - 2) / N
    w[r < 1e-140] = 0
    dB = np.einsum("jx,jxy->y", h * w, D)
    return A / B, dA / B - A * dB / B ** 2


def starts(n, X, W, sz, rng, count):
    N = len(X)
    out = []
    s = X.sum(1)
    out += [np.sign(s + 0.5), np.abs(s) - 0.3, s ** 2 - n, (X[:, 0] + 1) / 2, np.prod((X + 1) / 2, 1), np.prod((X + 1) / 2, 1) - 0.5 ** n]
    for k in range(count):
        t = k % 8
        if t == 0:
            g = rng.standard_normal(N)
        elif t == 1:
            g = W @ (rng.standard_normal(N) * np.exp(-rng.uniform(0, 3) * sz))
        elif t == 2:
            g = X[:, 0] + 10.0 ** (-rng.uniform(0, 3)) * rng.standard_normal(N)
        elif t == 3:
            g = 1 + 10.0 ** (-rng.uniform(0, 3)) * rng.standard_normal(N)
        elif t == 4:
            g = rng.standard_cauchy(N)
        elif t == 5:
            g = (rng.random(N) < rng.uniform(0.05, 0.95)).astype(float) + rng.uniform(-1, 1)
        elif t == 6:
            c = np.zeros(N)
            idx = rng.choice(N, size=min(N, rng.integers(2, 6)), replace=False)
            c[idx] = rng.standard_normal(len(idx))
            g = W @ c
        else:
            c = rng.standard_normal(n + 1)
            g = c[0] + X @ c[1:] + 10.0 ** (-rng.uniform(0, 3)) * rng.standard_normal(N)
        out.append(g)
    return out


def classify(g, W, sz):
    c = W.T @ g / len(g)
    c2 = c ** 2 / (c ** 2).sum()
    return c2.max(), sz[c2.argmax()], c2[sz >= 2].sum()


def main(mode, ns, exps, count, seed):
    rng = np.random.default_rng(seed)
    for n in ns:
        X, W, sz, D, T = setup(n)
        for e in exps:
            t0 = time.time()
            best, bestnontriv, vals = -1, -1, []
            fun = (lambda z: rho_q(z, T, e)) if mode == "q" else (lambda z: rho_p(z, D, e))
            for g in starts(n, X, W, sz, rng, count):
                g = g / np.sqrt((g ** 2).mean())
                v0 = fun(g)[0]
                best = max(best, v0)
                res = minimize(lambda z: tuple(-u for u in fun(z)), g, jac=True, method="L-BFGS-B",
                               options=dict(maxiter=3000, maxfun=6000, ftol=1e-16, gtol=1e-11))
                val = -res.fun
                cm, lev, hi = classify(res.x, W, sz)
                best = max(best, val)
                vals.append((val, cm, lev, hi))
                if not (cm > 1 - 1e-5 and lev <= 1):
                    bestnontriv = max(bestnontriv, val)
            vals.sort(reverse=True)
            triv = sum(1 for v in vals if v[1] > 1 - 1e-5 and v[2] <= 1)
            print("%s=%.4f n=%d runs=%d  max=1%+.2e  converged to const/c*x_j: %d  best value elsewhere: %.9f   (%.0fs)"
                  % (mode, e, n, len(vals), best - 1, triv, bestnontriv, time.time() - t0), flush=True)


if __name__ == "__main__":
    mode = sys.argv[1]
    ns = [int(x) for x in sys.argv[2].split(",")]
    exps = [float(eval(x)) for x in sys.argv[3].split(",")]
    main(mode, ns, exps, int(sys.argv[4]), int(sys.argv[5]))

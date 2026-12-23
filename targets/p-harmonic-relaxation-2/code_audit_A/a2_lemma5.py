# Audit A, test 2: adversarial search for the constant C_5(p) in Lemma 5 as r -> infinity.
# Neighbour types (b_j, c_j, multiplicity m_j) with sum m_j phi(b_j) = 0 (definition of m = MF(u)); delta = 1.
# y solves sum m_j phi(b_j + y - c_j) = 0; ratio = y^r sum m_j k_j / sum m_j k_j c_j^r, k_j=(|b_j|+1/r)^(p-2).
# Multiplicities are real numbers (limits of huge degrees). Evidence only.
import numpy as np, sys, time
rng = np.random.default_rng(7)

def phi(x, p): return np.sign(x) * np.abs(x) ** (p - 1)

def solve_y(b, c, lm, p):
    w = np.exp(lm - lm.max())
    lo, hi = 0.0, 1.0
    f = lambda y: np.sum(w * phi(b + y - c, p))
    if f(0.0) >= 0: return 0.0
    if f(1.0) <= 0: return 1.0
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        if f(mid) > 0: hi = mid
        else: lo = mid
    return 0.5 * (lo + hi)

def ratio(par, p, r, J):
    # par: J-1 free (logb,signs fixed), last b balances
    lb, s, dc, lm = par
    b = s * np.exp(np.clip(lb, -40, 40)) / r
    w = np.exp(lm - lm.max())
    # balance: rescale multiplicities of negative side so that sum w phi(b) = 0
    pos = np.sum(w[b > 0] * np.abs(b[b > 0]) ** (p - 1)); neg = np.sum(w[b < 0] * np.abs(b[b < 0]) ** (p - 1))
    if pos == 0 or neg == 0: return -np.inf
    lm2 = lm.copy(); lm2[b < 0] += np.log(pos / neg)
    c = np.clip(1 - np.exp(np.clip(dc, -30, 30)) / r, 0, 1)
    y = solve_y(b, c, lm2, p)
    if y < 0.125: return -np.inf
    lk = lm2 + (p - 2) * np.log(np.abs(b) + 1 / r)
    with np.errstate(divide="ignore"):
        lc = np.where(c > 0, np.log(np.maximum(c, 1e-300)), -1e30)
    num = r * np.log(y) + np.logaddexp.reduce(lk)
    den = np.logaddexp.reduce(lk + r * lc)
    return num - den

def search(p, r, J=4, restarts=60, iters=2500):
    best = -np.inf; bp = None
    for _ in range(restarts):
        s = rng.choice([-1.0, 1.0], J); s[0] = 1; s[1] = -1
        par = [rng.uniform(-4, np.log(r) + 1, J), s, rng.uniform(-3, np.log(r), J), rng.uniform(-20, 0, J)]
        v = ratio(par, p, r, J); step = 1.0
        for it in range(iters):
            q = [a.copy() for a in par]
            k = rng.integers(0, 3); j = rng.integers(0, J)
            q[[0, 2, 3][k]][j] += step * rng.standard_normal() * (3 if rng.random() < .2 else 1)
            if rng.random() < 0.03: q[1][j] *= -1
            vq = ratio(q, p, r, J)
            if vq > v: par, v = q, vq
            elif it % 400 == 399: step *= 0.6
        if v > best: best, bp = v, par
    return best, bp

t0 = time.time()
print("p, r, sup found of y^r sum k / sum k c^r")
for p in (1.1, 1.3, 1.7, 2.0, 2.5, 3.0, 5.0, 6.0):
    row = []
    for r in (16, 100, 1000, 10000):
        v, par = search(p, r, J=4, restarts=8, iters=1500)
        row.append(np.exp(v))
    print(f"p={p}: " + "  ".join(f"r={r}: {x:8.3f}" for r, x in zip((16, 100, 1000, 10000), row)), f"  [{time.time()-t0:.0f}s]", flush=True)

# Curated by Paata Ivanisvili
# For given Sigma (two intervals) search the best set S of measure s by the level-set iteration.
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys
def run(sig, s, iters=60, X=None, h=0.02, seed=0, start=None):
    # sig: list of intervals; grid of cells of width h on [-X,X]
    tot = sum(b - a for a, b in sig)
    if X is None: X = 2.5 * s
    x = np.arange(-X, X, h) + h / 2
    ctr = 0.5 * (sig[0][0] + sig[-1][1])
    def ker(d):
        out = np.zeros_like(d, dtype=complex)
        for a, b in sig:
            m = (a + b) / 2 - ctr; l = b - a
            out += np.exp(2j * np.pi * m * d) * l * np.sinc(l * d)
        return out
    K = ker(x[:, None] - x[None, :]) * h
    # correct aliasing: cell average factor ignored (h small)
    n = int(round(s / h))
    rng = np.random.default_rng(seed)
    if start is None:
        idx = np.argsort(np.abs(x))[:n]
    else:
        idx = start(x, n, rng)
    best = (0, None)
    for it in range(iters):
        idx = np.sort(idx)
        A = K[np.ix_(idx, idx)]
        w, v = np.linalg.eigh(A)
        lam = w[-1]; f = v[:, -1]
        L = -np.log(max(1 - lam, 1e-16))
        F = np.abs(K[:, idx] @ f)
        new = np.sort(np.argsort(-F)[:n])
        if L > best[0] + 1e-9: best = (L, idx.copy())
        if len(new) == len(idx) and np.all(new == idx): break
        idx = new
    return best[0], best[1], x
def comps(idx, x, h):
    c = []; st = x[idx[0]] - h/2; pr = idx[0]
    for i in idx[1:]:
        if i != pr + 1:
            c.append((round(st, 3), round(x[pr] + h/2, 3))); st = x[i] - h/2
        pr = i
    c.append((round(st, 3), round(x[pr] + h/2, 3)))
    return c
if __name__ == "__main__":
    s = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
    h = 0.025
    L0, _, _ = run([(0, 1.5)], s, h=h)
    print("one interval of length 1.5: L", round(L0, 3), "pi*area", round(np.pi * 1.5 * s, 3))
    for g in [0.05, 0.1, 0.2, 0.3, 0.5, 1.0]:
        sig = [(0, 1.0), (1.0 + g, 1.5 + g)]
        Ls = []
        L, idx, x = run(sig, s, h=h); Ls.append((L, comps(idx, x, h)))
        for sd in range(4):
            def st(x, n, rng):
                m = rng.integers(2, 5); c = rng.uniform(-s, s, size=m)
                d = np.min(np.abs(x[:, None] - c[None, :]), axis=1)
                return np.argsort(d)[:n]
            L, idx, x = run(sig, s, h=h, seed=sd, start=st); Ls.append((L, comps(idx, x, h)))
        Ls.sort(key=lambda t: -t[0])
        print("g", g, "best L", round(Ls[0][0], 3), "ratio to interval", round(Ls[0][0] / L0, 3), "others", [round(t[0], 2) for t in Ls[1:]], "S", Ls[0][1][:8])

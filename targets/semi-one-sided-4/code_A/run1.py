# Curated by Paata Ivanisvili
import sys, math, time
sys.path.insert(0, '.')
from cost import *
rng = np.random.default_rng(1)

def heads(kind, n):
    if kind == 'fib':
        a, b = 3, 5
        out = []
        for _ in range(n):
            out.append(a); a, b = b, a + b
        return out
    if kind == '1.5':
        return [int(4 * 1.5 ** (s + 1)) for s in range(n)]
    if kind == 'dyadic':
        return [2 ** (s + 1) for s in range(n)]
    if kind == 'dense':
        return list(range(1, n + 1))

t0 = time.time()
beta = 0.25
for kind in ('fib', '1.5', 'dyadic', 'dense'):
    for A in (2.0, 4.0):
        row = []
        for n in (2, 4, 6, 8, 10):
            K = heads(kind, n)
            best = (0.0, 0.0, 0.0)
            for trial in range(3):
                ph = np.zeros(n) if trial == 0 else rng.uniform(0, 2 * np.pi, n)
                comp = threshold_intervals(K, ph, beta)
                bt, s = psi_minus_nu(comp, max(K))
                L = A * n
                d = delta_series(s, L, max(K))
                c = cost(d, K)
                sc = sum(math.log(single(d, k)) for k in K)
                best = max(best, (math.log(c) / n, sc / n, math.log(growth(d, max(K))) / n))
            row.append("n=%d: %.3f (singles %.3f, growth %.3f)" % ((n,) + best))
        print(kind, "A=%g beta=%g (upper limit nu*A=%.2f):" % (A, beta, (1 - beta) * A), " | ".join(row), "[%.0fs]" % (time.time() - t0), flush=True)

# Curated by Paata Ivanisvili
# Heads made of blocks of s consecutive integers at lacunary distances k_i = b^i (not covered by Theorem 2 for large s).
# Exact cost (Gram formula, 400 bits) and the cost of the block-by-block construction (each correction in the gap before the block).
# Weight: |D| = e^l on F, 1 off F, l = log(1/rho) = A*n.  Prints log(cost)/n, so (L*) for these heads would need it bounded.
import sys, math, time
sys.path.insert(0, '.')
import numpy as np
from cost import psi_minus_nu, delta_series, cost, threshold_intervals
from flint import acb, acb_mat, arb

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

rng = np.random.default_rng(11)
A = float(sys.argv[1]) if len(sys.argv) > 1 else 6.0
base = int(sys.argv[2]) if len(sys.argv) > 2 else 3
beta = 0.15
TR = int(sys.argv[3]) if len(sys.argv) > 3 else 4
for s in (1, 2, 3, 4):
    for q in (1, 2, 3, 4, 5):
        ks = [base ** i for i in range(1, q + 1)]
        blocks = [list(range(k, k + s)) for k in ks]
        K = sorted({x for B in blocks for x in B})
        n = len(K)
        if K[-1] > 260:
            break
        best = None; rat = (0.0, 0.0)
        for trial in range(TR):
            if trial % 4 == 0:
                comp = threshold_intervals(K, rng.uniform(0, 6.3, n), beta)
            elif trial % 4 == 1:
                comp = threshold_intervals(ks, rng.uniform(0, 6.3, q), beta)
            elif trial % 4 == 2:
                c0 = rng.uniform(0, 1); m = 8 * q
                cen = np.sort((c0 + 0.1 * rng.uniform(0, 1, m)) % 1.0); w = rng.dirichlet(np.ones(m)) * beta * 0.6
                comp = [(a, a + l) for a, l in zip(cen, w)]
                comp = [(a, min(b, comp[i + 1][0] - 1e-6)) if i + 1 < m else (a, b) for i, (a, b) in enumerate(comp)]
            else:
                cen = np.sort(rng.uniform(0, 1, 8 * q)); w = rng.dirichlet(np.ones(8 * q)) * beta
                comp = [(a, a + l) for a, l in zip(cen, w)]
            l = A * n
            bt, sm = psi_minus_nu(comp, max(K))
            d = delta_series(sm, l, max(K))
            ex = cost(d, K)
            gr = greedy(d, blocks)
            Pn = math.sqrt(float(sum((abs(z) ** 2 for z in d), arb(0)).mid()))
            rec = (math.log(ex) / n, math.log(gr) / n, math.log(Pn) / n, trial)
            rat = (max(rat[0], math.log(ex) / math.log(Pn)), max(rat[1], math.log(gr) / math.log(Pn)))
            if best is None or rec[0] > best[0]:
                best = rec
        print("A=%g base=%d s=%d q=%d n=%d: max log(cost)/n %.3f (greedy %.3f, log P/n %.3f, set %d); max log cost/log P %.3f, max log greedy/log P %.3f" % (
            A, base, s, q, n, best[0], best[1], best[2], best[3], rat[0], rat[1]), flush=True)

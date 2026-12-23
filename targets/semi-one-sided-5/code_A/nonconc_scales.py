# Curated by Paata Ivanisvili
# Non-concentration NC = int_E |v|^2 / |v|^2 for heads with s consecutive terms in each of q scales (the case left open by the paper):
# K = union_j {X_j, ..., X_j + s - 1}, X_j = round(X_0 theta^j), and mu = l chi_E dm, E = union of J arcs with |E| = beta, l in [n, 4n].
# For each head: hill climbing over the arcs and l; output max NC and log cost / l (trivial bound 1 - beta). Double precision, best case rechecked
# with 300-bit balls. Usage: nonconc_scales.py seconds_per_head seed beta
import sys, time, math
import numpy as np
from nonconc import values, minimizer_arcs_hp

if __name__ == "__main__":
    T, seed, beta = float(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); rng = np.random.default_rng(seed)
    heads = [(s, q, X0, th) for (s, q, X0, th) in [(1, 6, 1, 2.0), (2, 4, 1, 3.0), (2, 6, 1, 2.0), (3, 4, 1, 3.0), (4, 3, 1, 4.0), (3, 5, 2, 2.0), (2, 5, 4, 2.0)]]
    def norm(ls): ls = np.maximum(ls, 1e-4); return ls * beta / ls.sum()
    print("NC = int_E|v|^2/|v|^2 for multi-scale heads, mu = l chi_E dm, |E| = %g, l in [n, 4n] (seed %d, %g s per head; trivial bound NC <= 1, log cost/l <= %g)" % (beta, seed, T, 1 - beta))
    for s, q, X0, th in heads:
        X = [int(round(X0 * th ** j)) for j in range(q)]; K = sorted({x + i for x in X for i in range(s)}); n = len(K); t0 = time.time(); best = (-1, None)
        while time.time() - t0 < T:
            J = int(rng.integers(1, 10)); cs = rng.uniform(0, 1, J); ls = norm(rng.exponential(1, J)); l = float(rng.uniform(n, 4 * n))
            def ev(cs, ls, l):
                try: c, nc = values(list(zip(cs, ls)), l, K)
                except (np.linalg.LinAlgError, ValueError, OverflowError, ZeroDivisionError): return -1
                return nc if np.isfinite(c) and 1 - 1e-6 < c < 1e13 else -1
            cur = ev(cs, ls, l); step = 0.2
            for it in range(150):
                cs2, ls2, l2 = cs.copy(), ls.copy(), l; u = rng.random()
                if u < 0.45: cs2 = (cs + step * rng.standard_normal(J) * (rng.random(J) < 0.5)) % 1
                elif u < 0.8: ls2 = norm(ls * np.exp(2 * step * rng.standard_normal(J)))
                else: l2 = min(4 * n, max(n, l * math.exp(step * rng.standard_normal())))
                v = ev(cs2, ls2, l2)
                if v > cur: cs, ls, l, cur = cs2, ls2, l2, v
                elif it % 25 == 24: step *= 0.7
            if cur > best[0]: best = (cur, (list(zip([round(float(a), 4) for a in cs], [round(float(b), 4) for b in ls])), l))
        arcs, l = best[1]; n2, nc = minimizer_arcs_hp(arcs, l, K)
        print("  s = %d, q = %d, K = %s (n = %d): max NC = %.4f (300 bits %.4f) at l = %.2f, log cost/l = %.4f, arcs %s" % (s, q, K, n, best[0], nc, l, 0.5 * math.log(n2) / l, arcs), flush=True)

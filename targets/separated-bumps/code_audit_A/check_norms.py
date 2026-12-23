# Curated by Paata Ivanisvili
# Hostile audit A: Lemma 7.1 (testing => strong / weak type) and Proposition 7.2 on small random trees.
# p = 2: exact operator norm (largest singular value); weak type constant bounded below by a search over sets E
# (dual form: lam^p v{A_S(fu)>lam} <= B ||f||^p  is equivalent, up to p', to ||A_S(1_E v)||_{L^p'(u)} <= B^{1/p} v(E)^{1/p'}).
# usage: nice -n 10 python3 check_norms.py [number of trees] [seed]
import sys
import numpy as np
from tree_lib import Tree, luxemburg, best_v, phi_loglog, phi_exp, phi_vanish, phi_stairs
from check_lemmas import random_tree


def kernel(t):
    """matrix of f -> A_S f on the leaves (constant functions on leaves): A_S f(x) = sum_y K(x,y) f(y) |y|"""
    N = len(t.order)
    K = np.zeros((N, N))
    for q in range(t.n):
        if t.inS[q]:
            K[t.lo[q]:t.hi[q], t.lo[q]:t.hi[q]] += 1 / t.meas[q]
    return K


def testing(t, a, b, p):
    """max_R int_R (sum_{Q in S, Q in R} <a>_Q 1_Q)^p b / a(R)"""
    aQ, bQ = t.integral(a), t.integral(b)
    best = 0.0
    for R in range(t.n):
        if not t.inS[R] or aQ[R] <= 0 or bQ[R] <= 0:
            continue
        F = np.zeros(len(t.order))
        for q in range(R, t.n):
            if t.inS[q] and t.lo[q] >= t.lo[R] and t.hi[q] <= t.hi[R]:
                F[t.lo[q]:t.hi[q]] += aQ[q] / t.meas[q]
        best = max(best, np.dot(F ** p * b, t.mleaf) / aQ[R])
    return best


if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 5)
    worst = {}
    for name, Phi in {'loglog(0.1)': phi_loglog(0.1), 'exp': phi_exp, 'vanish': phi_vanish, 'stairs': phi_stairs(2.0)}.items():
        r1 = r2 = r3 = r4 = low = 0.0
        for k in range(N):
            t, u = random_tree(rng, int(rng.integers(3, 6)), rng.choice([0.1, 0.5, 1.0]), 0.7)
            if len(t.order) > 420:
                continue
            u = u * np.exp(rng.normal(0, 0.7, len(u)))
            if rng.random() < 0.5:
                u = u + 0.05 * rng.random()
            lux = luxemburg(t, u, Phi)
            cap = np.where(lux > 0, t.meas / np.where(lux > 0, lux, 1), 1e6 * t.meas)
            s = t.sum_up(np.where(t.inS, t.integral(u) / t.meas, 0.0))
            H = s[t.order]
            v = best_v(t, H ** 2 * np.exp(rng.normal(0, 0.5, len(H))), cap)
            uQ, vQ = t.integral(u), t.integral(v)
            K1 = max(lux[q] * vQ[q] / t.meas[q] for q in range(t.n))
            lv = luxemburg(t, v, Phi)
            K2 = max(lv[q] * uQ[q] / t.meas[q] for q in range(t.n))
            B1, B2 = testing(t, u, v, 2), testing(t, v, u, 2)
            K = kernel(t)
            Mx = np.sqrt(v * t.mleaf)[:, None] * K * np.sqrt(u * t.mleaf)[None, :]
            nrm = np.linalg.norm(Mx, 2)
            assert nrm ** 2 >= max(B1, B2) * (1 - 1e-9)          # testing is necessary (localised operators are smaller)
            assert nrm <= 32 * (np.sqrt(B1) + np.sqrt(B2))        # Lemma 7.1(a), p = 2
            r1 = max(r1, nrm / (np.sqrt(B1) + np.sqrt(B2)))
            r2 = max(r2, nrm ** 2 / (K1 + K2))
            r3 = max(r3, B2 / K2)
            # weak type constant: sets E = nodes, level sets of the dual testing functions, random unions, local improvement
            W = K * (v * t.mleaf)[None, :]                         # A_S(1_E v) = W @ 1_E
            um, vm = u * t.mleaf, v * t.mleaf
            best = 0.0
            cands = []
            for q in range(t.n):
                e = np.zeros(len(H)); e[t.lo[q]:t.hi[q]] = 1; cands.append(e)
            for th in np.quantile(H, [0.3, 0.6, 0.8, 0.9, 0.97]):
                cands.append((H >= th).astype(float))
            for _ in range(15):
                cands.append((rng.random(len(H)) < rng.random()).astype(float))
            sc = []
            for e in cands:
                ve = np.dot(e, vm)
                sc.append(np.dot((W @ e) ** 2, um) / ve if ve > 0 else 0.0)
            e = cands[int(np.argmax(sc))].copy()
            best = max(sc)
            for _ in range(2):
                for i in rng.permutation(len(e))[:150]:
                    e[i] = 1 - e[i]
                    ve = np.dot(e, vm)
                    val = np.dot((W @ e) ** 2, um) / ve if ve > 0 else 0.0
                    if val > best:
                        best = val
                    else:
                        e[i] = 1 - e[i]
            r4 = max(r4, best / B2)                                 # Lemma 7.1(b): bounded by C(p)
            low = max(low, nrm ** 2 / best)
        worst[name] = (r1, r2, r3, r4, low)
        print('%-12s max norm/(B1^.5+B2^.5) = %.3f (proved: 32)   max norm^2/(K1+K2) = %.3f   max B2/K2 = %.3f   '
              'max weak^2/B2 = %.3f   max strong^2/weak^2 = %.2f' % ((name,) + worst[name]), flush=True)

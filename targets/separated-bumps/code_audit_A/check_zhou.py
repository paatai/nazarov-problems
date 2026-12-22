# Curated by Paata Ivanisvili
# Hostile audit A: checks of the entropy argument of Zhou, arXiv:2610.35949v2, Sections 3, 6, 7 (his own objects):
#   psi(t) = (1 + 2 alpha(1) int_1^t ds/alpha(s))/t^2, G(r) = int_1^r psi, d(s,r) = G(r)-G(s)-psi(r)(r-s),
#   rho_n = u_n^M/u_n with u_n^M = E_n sup_{k>=n} E_k u, testing constant under u_n v_n <= psi(rho_n) with the worst v.
# usage: nice -n 10 python3 check_zhou.py [trees per alpha]
import sys
import numpy as np
from tree_lib import Tree, best_v
from check_lemmas import random_tree


def make_psi(alpha, tmax=1e9, n=40001):
    """tables on a logarithmic grid; alpha: function on [1,inf) with t alpha(t) increasing"""
    x = np.linspace(0, np.log(tmax), n)
    t = np.exp(x)
    al = alpha(t)
    f = t / al                                   # ds/alpha(s) = s/alpha(s) dx
    I = np.concatenate([[0.0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(x))])
    psi = (1 + 2 * al[0] * I) / t ** 2
    g = psi * t
    G = np.concatenate([[0.0], np.cumsum((g[1:] + g[:-1]) / 2 * np.diff(x))])
    Ca = 1 / al[0] + np.sum((1 / al[1:] + 1 / al[:-1]) / 2 * np.diff(x))
    return x, t, al, psi, G, Ca


def alphas():
    def stair(t):
        # t alpha(t) increasing, alpha itself decreasing on long stretches: t alpha = plateau values
        x = np.log(t)
        k = np.floor(np.sqrt(x))                 # plateau of t*alpha(t) for x in [k^2,(k+1)^2)
        return np.exp((k + 1) ** 2 - x) * (1 + k) ** 3
    return {'(1+log t)^1.5': lambda t: (1 + np.log(t)) ** 1.5,
            '(1+log)(1+loglog)^1.2': lambda t: (1 + np.log(t)) * (1 + np.log1p(np.log(t))) ** 1.2,
            't^0.3': lambda t: t ** 0.3,
            'stairs': stair}


if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    rng = np.random.default_rng(3)
    for name, al in alphas().items():
        x, t, a, psi, G, Ca = make_psi(al)
        assert np.all(np.diff(t * a) >= -1e-6 * (t * a)[1:]), 't alpha(t) increasing'
        eps = 1e-3
        assert np.all(psi >= a[0] / (t * a) * (1 - eps)) and np.all(np.diff(psi) <= 1e-9)
        assert np.all(np.diff(t ** 2 * psi) >= -1e-9)
        Cpsi = 1 + G[-1]
        # Lemma 3.5 on a grid of pairs
        idx = np.arange(0, len(t), 97)
        worst = np.inf
        for i in idx:
            s = t[i]
            r = t[idx]
            m = psi[i] > 2 * psi[idx]
            if m.any():
                d = G[idx] - G[i] - psi[idx] * (r - s)
                worst = min(worst, (d[m] / (s * psi[i])).min())
        # testing constants
        best = carlb = 0.0
        for _ in range(N):
            tr, u = random_tree(rng, int(rng.integers(9, 14)), rng.choice([0.02, 0.1, 0.3]), rng.choice([0.3, 0.7, 1.0]))
            uQ = tr.integral(u)
            uav = uQ / tr.meas
            uM = np.zeros(tr.n)
            for j, leaf in enumerate(tr.order):
                q, mx = leaf, 0.0
                while q >= 0:
                    mx = max(mx, uav[q])
                    uM[q] += mx * tr.mleaf[j]
                    q = tr.parent[q]
            rho = np.where(uQ > 0, uM / np.where(uQ > 0, uQ, 1), 1.0)
            assert rho.min() >= 1 - 1e-9
            rho = np.maximum(rho, 1.0)
            for q in range(tr.n):                                    # supermartingale property, Section 3.3
                if tr.children[q]:
                    assert sum(uQ[c] * rho[c] for c in tr.children[q]) <= uQ[q] * rho[q] * (1 + 1e-9) + 1e-300
            ps = np.interp(np.log(rho), x, psi)
            Gr = np.interp(np.log(rho), x, G)
            e = uQ * Gr
            for i in range(1, tr.n):
                e[tr.parent[i]] -= uQ[i] * Gr[i]
            e[tr.is_leaf] = 0
            assert e.min() > -1e-6 * uQ[0]
            cap = np.where(uav > 0, tr.meas * ps / np.where(uav > 0, uav, 1), 1e200)
            H = tr.sum_up(np.where(tr.inS, uav, 0.0))[tr.order]
            v = best_v(tr, H ** 2, cap)
            best = max(best, np.dot(H ** 2 * v, tr.mleaf) / uQ[0] / Cpsi)
            carlb = max(carlb, (uQ * ps)[tr.inS].sum() / uQ[0] / Cpsi)
        print('alpha = %-24s C_psi = %.3f, 2 alpha(1) C_alpha = %.3f; Lemma 3.5: min d(s,r)/(s psi(s)) = %.4f (claimed 1/48 = %.4f);'
              ' testing/C_psi <= %.3f, embedding/C_psi <= %.3f (claimed 8)' % (name, Cpsi, 2 * a[0] * Ca, worst, 1 / 48, best, carlb), flush=True)

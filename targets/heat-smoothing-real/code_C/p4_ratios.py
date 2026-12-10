"""Light numerics for constructor_C.md (p = 4 quantities on small cubes).

For real g of degree <= k on {-1,1}^n (full Walsh basis), maximise
  R_E4  = E[g^3 Delta g] / (k E g^4)          (sharp numerical-range bound, Sec. 5 of constructor_C.md)
  R_inf = sum_i E (D_i g)^4 / (k E g^4)        (Conjecture conj:infl at p = 4)
and also record, at the maximiser of R_inf, the averaging ratio
  AV = (1/n) sum_i E (E_i g)^4 / E g^4
and the identity check  E g^4 = E(E_i g)^4 + E(D_i g)^4 + (3/2) E (D_i g^2)^2  (Prop. 2.2).
Local search (L-BFGS-B, analytic gradients) from random and structured starts: values are lower
bounds for the true maxima; evidence only.
Usage: python3 p4_ratios.py n kmax restarts seed
"""
import sys, itertools, numpy as np
from scipy.optimize import minimize

def setup(n, k):
    pts = np.array(list(itertools.product([1.0, -1.0], repeat=n)))      # N x n
    subsets = [S for d in range(k + 1) for S in itertools.combinations(range(n), d)]
    W = np.ones((len(pts), len(subsets)))
    for c, S in enumerate(subsets):
        for j in S:
            W[:, c] *= pts[:, j]
    lam = np.array([len(S) for S in subsets], float)
    N = len(pts)
    idx = {tuple(p): r for r, p in enumerate(pts)}
    perms = []
    for i in range(n):
        q = pts.copy(); q[:, i] *= -1
        perms.append(np.array([idx[tuple(r)] for r in q]))
    return W, lam, perms, subsets, N

def quantities(c, W, lam, perms, N):
    g = W @ c
    Dg = W @ (lam * c)
    M4 = np.mean(g ** 4)
    E4 = np.mean(g ** 3 * Dg)
    Dis = [(g - g[p]) / 2 for p in perms]
    Eis = [(g + g[p]) / 2 for p in perms]
    S4 = sum(np.mean(d ** 4) for d in Dis)
    A4 = sum(np.mean(e ** 4) for e in Eis)
    h = g * g
    E2h = sum(np.mean(((h - h[p]) / 2) ** 2) for p in perms)
    return g, Dg, M4, E4, S4, A4, E2h, Dis

def neg_ratio(c, W, lam, perms, N, which):
    g = W @ c
    M4 = np.mean(g ** 4)
    gM = 4 * W.T @ (g ** 3) / N
    if which == 'E4':
        Dg = W @ (lam * c)
        num = np.mean(g ** 3 * Dg)
        gnum = W.T @ (3 * g ** 2 * Dg) / N + lam * (W.T @ (g ** 3)) / N
    else:
        num = 0.0; acc = np.zeros_like(g)
        for p in perms:
            d = (g - g[p]) / 2
            num += np.mean(d ** 4); acc += d ** 3
        gnum = 4 * W.T @ acc / N
    r = num / M4
    return -r, -(gnum * M4 - num * gM) / M4 ** 2

def starts(rng, subsets, k, n, R):
    D = len(subsets)
    out = []
    for _ in range(R):
        out.append(rng.standard_normal(D))
    top = [c for c, S in enumerate(subsets) if len(S) == k]
    for _ in range(max(2, R // 2)):                      # character + perturbation
        c = 0.3 * rng.standard_normal(D); c[rng.choice(top)] += 3.0; out.append(c)
    for _ in range(max(2, R // 2)):                      # 1 + t w_S, mixed levels
        c = np.zeros(D); c[0] = 1.0; c[rng.choice(top)] = rng.uniform(0.3, 3); c += 0.1 * rng.standard_normal(D); out.append(c)
    return out

def main():
    n, kmax, R, seed = map(int, sys.argv[1:5])
    rng = np.random.default_rng(seed)
    for k in range(1, kmax + 1):
        W, lam, perms, subsets, N = setup(n, k)
        best = {}
        for which in ('E4', 'inf'):
            bv, bc = -1, None
            for c0 in starts(rng, subsets, k, n, R):
                res = minimize(neg_ratio, c0, args=(W, lam, perms, N, which), jac=True, method='L-BFGS-B',
                               options={'maxiter': 3000})
                if -res.fun > bv:
                    bv, bc = -res.fun, res.x
            best[which] = (bv / k, bc)
        g, Dg, M4, E4, S4, A4, E2h, Dis = quantities(best['inf'][1], W, lam, perms, N)
        ident = abs(n * M4 - (A4 + S4 + 1.5 * E2h)) / (n * M4)
        print(f"n={n} k={k} dim={W.shape[1]}  max E4/(k Eg^4)={best['E4'][0]:.5f}   "
              f"max sum_i||D_ig||_4^4/(k||g||_4^4)={best['inf'][0]:.5f}   at it: AV={A4/(n*M4):.4f}  "
              f"sum||D_ig||^4/(n||g||^4)={S4/(n*M4):.4f}  identity rel.err={ident:.1e}", flush=True)

if __name__ == '__main__':
    main()

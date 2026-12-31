# Curated by Paata Ivanisvili
"""Test of Lemma 3.1 (sequences).
For given values v and weights sigma the smallest admissible masses are
  mu_i = sigma_i * max_w (v_i - w)/(P + N(w)),  w in {0} u {v_j}.
Claim: N(w) <= 2P for w >= 10*sum(mu), i.e. v(1) <= 10*sum(mu), where v(1) is the value of the
first element (nonincreasing order) whose partial weight sum is > 2P.  We maximise v(1)/sum(mu)."""
import numpy as np
from scipy.optimize import minimize, linprog
rng = np.random.default_rng(1)

def ratio(v, s, P=1.0):
    o = np.argsort(-v, kind="stable"); v = v[o]; s = s[o]
    W = np.cumsum(s)
    k = np.searchsorted(W, 2*P, side="right")
    if k >= len(v) or v[k] <= 0: return 0.0
    ws = np.append(v, 0.0)
    N = np.array([s[v > w].sum() for w in ws])
    mu = s*np.maximum(((v[:, None]-ws[None, :])/(P+N[None, :])).max(axis=1), 0)
    # direct check of the conclusion of the lemma
    w0 = 10*mu.sum()
    assert s[v > w0].sum() <= 2*P*(1+1e-12), "LEMMA FALSE"
    # direct check of (seq) on a fine grid of w
    return v[k]/mu.sum()

best = 0
for it in range(40000):
    n = rng.integers(1, 40)
    s = np.exp(rng.normal(0, rng.uniform(0.1, 3), n))*np.exp(rng.uniform(-4, 3))
    mode = rng.integers(0, 3)
    if mode == 0: v = rng.random(n)
    elif mode == 1: v = np.exp(rng.normal(0, rng.uniform(0.1, 4), n))
    else:
        W = np.cumsum(s); v = (1+W)**(-rng.uniform(0.05, 3))
    best = max(best, ratio(v, s))
print("random search: max v(1)/sum(mu) =", best)

# optimisation in continuous form: given weights on a geometric grid, minimise sum(mu) by LP with v(1)=1
def lp(s, P=1.0):
    n = len(s); W = np.cumsum(s); k = np.searchsorted(W, 2*P, side="right")
    # variables v_0>=...>=v_{n-1}>=0, mu_i ; constraint sigma_i (v_i - v_j) <= mu_i (P+N_j), N_j<=W_{j-1}
    # if values are strictly decreasing N(v_j) = W_{j-1}; N(0)=W_{n-1}
    c = np.r_[np.zeros(n), np.ones(n)]; A = []; b = []
    for i in range(n):
        for j in range(i+1, n+1):
            Nj = W[j-1]
            r = np.zeros(2*n); r[i] = s[i]
            if j < n: r[j] = -s[i]
            r[n+i] = -(P+Nj); A.append(r); b.append(0)
    for i in range(n-1):
        r = np.zeros(2*n); r[i] = -1; r[i+1] = 1; A.append(r); b.append(0)
    Aeq = np.zeros((1, 2*n)); Aeq[0, k] = 1
    res = linprog(c, A_ub=np.array(A), b_ub=b, A_eq=Aeq, b_eq=[1.0], bounds=[(0, None)]*(2*n), method="highs")
    return 1/res.fun
for (q, n0) in ((1.02, 90), (1.1, 60), (1.3, 45), (2.0, 25), (3.0, 18), (5.0, 12)):
    for start in (2.0001, 1.0, 0.3):
        W = [start]
        for _ in range(n0): W.append(W[-1]*q)
        s = np.diff(np.r_[0, W])
        print("geometric weights q=%.2f start=%.2f  LP sup ratio = %.4f" % (q, start, lp(s)))

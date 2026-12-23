# Curated by Paata Ivanisvili
"""Simulation of the first phase on a large random d-regular multigraph (pairing model) against the formulas of Lemma 2.2.

Usage: phase1_simulation.py d n replicates seed theta_1 ... theta_J      (thresholds in thousandths)

The formulas of the paper are for every J and every choice of the thresholds. The schedules of the paper have 100 rounds and are
finely tuned; a random deviation in one round is amplified in the next rounds, so a direct simulation of them needs far larger graphs.
Here J is small and the activation probabilities are large, so all types of edges are frequent and the statistical error stays small.
For random weights y_kappa in (0,1) we compare
  (V)  E[ prod over the neighbours w in F of v of y_{type(v,w)} ; v in F ]                     with R_0(d),
  (E)  for every type kappa: the mean of prod_{w in F, w != u} y_{type(v,w)} over the directed edges (u,v) of type kappa
       with H_kappa(y)/H_kappa(1), and the share of the directed edges of type kappa with the product of the two sides.
All quantities are computed on independent graphs of n vertices; "t" is the deviation of the mean divided by its standard error, which is
estimated from the replicates (the edges at one vertex are correlated, so an error estimate inside one graph would be too small)."""
import sys
from math import comb
import numpy as np

d, n, REP, seed = (int(x) for x in sys.argv[1:5])
TH = [None]+[int(x)/1000 for x in sys.argv[5:]]
J = len(TH)-1
rng = np.random.default_rng(seed)
pi = lambda m, i: min(1.0, max(0.0, TH[m]-i))
TYPES = [(c, m) for m in range(1, J+1) for c in "rbcs"]+[("e", J+1)]

# ---- formulas of the paper ----
N, P, p = [None], [1.0], [0.0]*d+[1.0]
for m in range(1, J+1):
    l = [x/P[-1] for x in p]
    al = sum(l[i]*pi(m, i) for i in range(1, d+1))
    ga = sum(l[i]*pi(m, i)*(1-al)**(i-1) for i in range(1, d+1))
    si = sum(l[i]*(1-pi(m, i))*(1-ga)**(i-1) for i in range(1, d+1))
    be, de = al-ga, 1-al-si
    p = [0.0]+[sum(p[i]*(1-pi(m, i))*comb(i-1, k-1)*si**(k-1)*(be+de)**(i-k) for i in range(k, d+1)) for k in range(1, d+1)]
    N.append((al, ga, be, de, si)); P.append(P[-1]*si)
assert abs(sum(p)-P[-1]) < 1e-12


def formulas(y, nu):
    W, e, h, H = [None]*(J+1), [0]*(J+1), [0]*(J+1), {}
    W[0] = [0.0]*d+[1.0]
    for m in range(1, J+1):
        al, ga, be, de, si = N[m]
        h[m] = 1-nu[m]+nu[m]*y["s", m]
        e[m] = de*y["r", m]+be*y["b", m]
        W[m] = [0.0]+[sum(W[m-1][i]*(1-pi(m, i))*comb(i-1, k-1)*si**(k-1)*e[m]**(i-k) for i in range(k, d+1)) for k in range(1, d+1)]
    z = y["e", J+1]
    H["e", J+1] = sum(W[J][i]*z**(i-1) for i in range(1, d+1))
    R = [z**i for i in range(d+1)]
    for m in range(J, 0, -1):
        al, ga, be, de, si = N[m]
        H["s", m] = sum(W[m][i]*R[i-1] for i in range(1, d+1))
        a, f, g, w = al*y["c", m], si*h[m]+e[m], si*h[m]+de*y["r", m], W[m-1]
        H["r", m] = sum(w[i]*(1-pi(m, i))*((f+ga)**(i-1)-f**(i-1)) for i in range(1, d+1))
        H["b", m] = sum(w[i]*pi(m, i)*((g+a)**(i-1)-g**(i-1)) for i in range(1, d+1))
        H["c", m] = sum(w[i]*pi(m, i)*(g+a)**(i-1) for i in range(1, d+1))
        R = [pi(m, i)*((g+a)**i-g**i)+(1-pi(m, i))*((f+ga)**i-f**i+sum(comb(i, k)*si**k*e[m]**(i-k)*R[k] for k in range(i+1))) for i in range(d+1)]
    return H, R[d]


one = {t: 1.0 for t in TYPES}
H1, inF = formulas(one, [1.0]*(J+1))
nu = [None]+[H1["s", m]/P[m] for m in range(1, J+1)]
y = {t: float(rng.uniform(.1, .95)) for t in TYPES}
H, R = formulas(y, nu)
share = {("e", J+1): H1["e", J+1]**2}
for m in range(1, J+1):
    al, ga, be, de, si = N[m]
    # the side of u: for r_m, s_m the vertex u is not activated in round m; the factor is the probability of what u's side does, given both available
    other = {"r": de+be+si*nu[m], "b": de+si*nu[m], "c": al, "s": de+be}
    for c in "rbcs":
        share[c, m] = H1[c, m]*P[m-1]*other[c]
tot = sum(share.values())

# ---- simulation ----
val = np.ones((5, J+2))
for (c, k), x in y.items():
    val["rbcse".index(c), k] = x


def one_graph():
    pts = rng.permutation(n*d)
    mate = np.empty(n*d, int)
    mate[pts[0::2]], mate[pts[1::2]] = pts[1::2], pts[0::2]
    nb = (mate//d).reshape(n, d)
    avail, leave, how = np.ones(n, bool), np.full(n, J+1), np.zeros(n, int)      # how: 1 joins, 2 blocked, 3 removed
    for m in range(1, J+1):
        cnt = avail[nb].sum(1)
        prob = np.array([pi(m, i) for i in range(d+1)])
        B = avail & (rng.random(n) < prob[cnt])
        I = B & ~B[nb].any(1)
        rem = avail & ~B & I[nb].any(1)
        for s, k in ((I, 1), (B & ~I, 2), (rem, 3)):
            leave[s], how[s] = m, k
        avail = avail & ~B & ~rem
    F = how != 1
    lv, lw, hv, hw = leave[:, None], leave[nb], how[:, None], how[nb]            # v = row, w = nb[v, j]
    m = np.minimum(lv, lw)
    kind = lambda l1, h1, l2, h2: np.where(m == J+1, 4, np.where((l2 == m) & (h2 == 3), 0, np.where((l2 == m) & (h2 == 2), np.where((l1 == m) & (h1 == 2), 2, 1), 3)))
    vw, wv = kind(lv, hv, lw, hw), kind(lw, hw, lv, hv)                          # types of (v,w) and of (w,v)
    both = F[:, None] & F[nb]
    fac = np.where(both, val[vw, m], 1.0)
    full = fac.prod(1)
    rest = full[:, None]/fac
    out = [F.mean(), (full*F).mean(), both.mean()]
    for c, k in TYPES:
        sel = both & (wv == "rbcse".index(c)) & (m == k)
        out += [sel.mean(), rest[sel].mean() if sel.any() else np.nan]
    return out


X = np.array([one_graph() for _ in range(REP)])
pred = [inF, R, tot]+[x for t in TYPES for x in (share[t], H[t]/H1[t] if H1[t] > 0 else np.nan)]
names = ["P(v in F)", "R_0(d)", "P(u,v in F)"]+[w % t for t in TYPES for w in ("P(type %s_%d)", "H/H(1), %s_%d")]
print("d=%d, %d graphs with n=%d, seed=%d, theta=%s" % (d, REP, n, seed, TH[1:]))
print("%-14s %11s %11s %7s" % ("quantity", "formula", "simulation", "t"))
ts = []
for j, name in enumerate(names):
    if j > 2 and share[TYPES[(j-3)//2]] < 1e-5:
        continue
    x = X[:, j]
    t = (x.mean()-pred[j])/(x.std(ddof=1)/np.sqrt(REP))
    ts.append(t)
    print("%-14s %11.6f %11.6f %7.2f" % (name, pred[j], x.mean(), t))
print("largest |t|: %.2f; mean of t^2: %.2f (about %.2f expected)" % (max(map(abs, ts)), np.mean(np.square(ts)), (REP-1)/(REP-3)))

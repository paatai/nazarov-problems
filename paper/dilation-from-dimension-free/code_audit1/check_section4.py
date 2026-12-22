# Curated by Paata Ivanisvili
# (1) Sections 3 and 4.1 of the paper: closed form and mean of Y, Lemma 3.2 for random log-concave f, and Proposition 3.3.
# (2) The sets of Section 4.1 with finitely many cells (400 cells; the rest of B near u is dropped): is (0,u) contained in the sharp-core of A?
#     Printed: |A| - u^delta, and the right end of the sharp-core in (0,p_0) minus u (Theorem 1.1/Section 5.5 predict >= 0 for large M).
import numpy as np, warnings
from scipy.special import betainc
from scipy.integrate import quad
from fast_sharp import _x, S0
warnings.filterwarnings('ignore'); rng = np.random.default_rng(3)
P_ = lambda u, d, r: betainc(d, 1-d, np.clip(u*(1-r)/(r*(1-u)), 0, 1))          # P(Y > r)
for d, u in ((.3, .2), (.5, .5), (.8, .1)):
    m = u+quad(lambda r: P_(u, d, r), u, 1, limit=400)[0]; print("(1) E Y - u^delta = %.1e  (delta %.1f, u %.1f)" % (m-u**d, d, u))
w1 = w2 = np.inf
for it in range(3000):
    k = rng.integers(1, 5); s = rng.normal(0, 8, k); a = -s*rng.random(k); g = np.linspace(0, 1, 2001)
    lo, hi = np.sort(rng.random(2)); V = np.min(a[:, None]+s[:, None]*g, axis=0); f = np.exp(V)*((g >= lo)*(g <= hi) if it % 3 == 0 else 1)
    F = np.concatenate([[0], np.cumsum((f[1:]+f[:-1])/2)])/2000; ok = F > 1e-9*F[-1]; x = g[ok]; h = x/F[ok]
    if len(x) < 50: continue
    h2 = h[2:]-2*h[1:-1]+h[:-2]; w1 = min(w1, (h2/h[1:-1]).min())
    d, u = rng.uniform(.05, .95), rng.uniform(.05, .95); al = np.where(g <= u, 1.0, P_(u, d, np.maximum(g, 1e-9)))
    Fu = np.interp(u, g, F)
    if Fu > 0: w2 = min(w2, np.sum((al*f)[1:]+(al*f)[:-1])/4000/(Fu**d*F[-1]**(1-d)))
print("(1) smallest relative second difference of x/F(x): %.1e (>= 0 up to discretization); smallest quotient in Prop. 3.3: %.6f" % (w1, w2))
for delta, d1, u in ((.5, .45, .3), (.5, .4, .3), (.3, .25, .5), (.8, .7, .1), (.2, .15, .2)):
    for M in (10, 30, 100, 300):
        r = u+(1-u)*(1-1/M)**np.arange(401); be = 1-P_(u, d1, r[1:]); l = r[:-1]-r[1:]
        Q = r[:-1][::-1]; P = (r[:-1]-be*l)[::-1]; keep = Q-P > 0; P, Q = P[keep], Q[keep]
        A = 1-(Q-P).sum()
        t = _x(S0, P, Q, delta, 0, np.arange(len(P))).min(); lim = (Q-(Q-P)/delta).min()
        print("(2) delta %.2f delta' %.2f u %.1f M %3d: |A|-u^delta = %+.4f,  end of the sharp-core - u = %+.5f" % (delta, d1, u, M, A-u**delta, min(t, lim, P[0])-u))

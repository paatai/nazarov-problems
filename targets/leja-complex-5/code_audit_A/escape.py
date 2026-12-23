# Curated by Paata Ivanisvili
"""Step 5 of the main proof on real sequences: probability that planar Brownian motion started at y leaves D(y, K l_q) before it hits one of the discs B(x_i, delta), m-q <= i < m, delta = m^{-6},
where l_q is defined by q mu(D(y, l_q)) = h (h = 1 and 4).  u = sum b_i G(.,x_i) with the Green function G of D(y,rho); error O(delta/separation).  Printed: max over y (vertices, points near vertices, random points of Gamma,
all at distance >= 1e-3*separation from the nodes) for K = 2, 4, ..., 64 (only if K l_q <= diam)."""
from polymap import *
from leja_num import leja
def ell(P, y, q, h):
    lo, hi = 1e-9, 9.0
    for _ in range(60):
        mid = np.sqrt(lo*hi)
        if q*P.mu(y, mid) >= h: hi = mid
        else: lo = mid
    return hi
def esc(X, y, rho, dl):
    x = X[np.abs(X-y) < rho*(1-1e-9)]-y
    if len(x) == 0: return 1.0
    A = np.log(np.abs((rho**2-x[:, None]*np.conj(x[None]))/(rho*(x[:, None]-x[None]+np.eye(len(x))))))
    A[range(len(x)), range(len(x))] = np.log((rho**2-np.abs(x)**2)/(rho*dl)); b = np.linalg.solve(A, np.ones(len(x))); return 1-(b*np.log(rho/np.abs(x))).sum()
def run(name, P, m, tau, rule, G=12000, seed=2):
    z, X, idx, out = leja(P, m, 0, tau, rule, seed); rng = np.random.default_rng(seed); diam = max(abs(a-b) for a in P.V for b in P.V); dl = m**-6.0
    Y = list(P.V)+[P.V[l]+P.D[l]*P.S[l][0][-1]*t for l in range(len(P.V)) for t in (1e-4, 1e-3, 1e-2, .1)]+list(z[rng.integers(len(z), size=30)])
    for h in (1, 4):
        for q in (16, 64, 256):
            r = []
            for K in (2, 4, 8, 16, 32, 64):
                w = [esc(X[m-q:], y, K*l, dl) for y in Y if np.abs(X-y).min() > 1e-7 for l in [ell(P, y, q, h)] if K*l <= diam]; r.append("%d: %.3f" % (K, max(w)) if w else "")
            print("%-9s m=%d tau %.1f %-4s h=%d q=%3d | K: max escape probability  %s" % (name, m, tau, rule, h, q, "  ".join(x for x in r if x)), flush=True)
if __name__ == "__main__":
  for name, P in (("square", square(12000)), ("rhombus", star(2, .97, 12000)), ("letter T", tee(.6, 12000))):
    for m, tau, rule in ((800, 1.0, 'max'), (400, .1, 'left')): run(name, P, m, tau, rule)

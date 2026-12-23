# Curated by Paata Ivanisvili
"""Local law (Theorem A.4) on real sequences: over windows [s,t) with s, t multiples of 8 (t <= n), centres z (vertices, points graded towards vertices, nodes, random points of Gamma, points off Gamma) and
radii r = diam*2^{-i/2} >= 1e-5 diam:  D1 = max [N(D(z,r)) - q mu(D(z,3r))],  D2 = max [q mu(D(z,r)) - N(D(z,3r))],  D0 = max |N(D(z,r)) - q mu(D(z,r))|, q = t-s.
H0 = max over t <= n and over the points y of a set near Gamma with distance >= 0.1*(min separation) from the nodes of h_t(y) = M_t + t g - log|w_t| on Gamma (the deficit without smoothing)."""
from polymap import *
from leja_num import leja
def run(name, P, n, tau, rule, G=16000, seed=5):
    z, X, idx, out = leja(P, n, 0, tau, rule, seed); rng = np.random.default_rng(seed); diam = max(abs(a-b) for a in P.V for b in P.V)
    C = list(P.V)+[v+1e-3*(1+1j) for v in P.V]+list(X[::max(1, n//25)])+list(z[rng.integers(len(z), size=40)])+list(z[rng.integers(len(z), size=10)]+.05*(rng.normal(size=10)+1j*rng.normal(size=10)))
    for l in range(len(P.V)): C += list(P.V[l]+P.D[l]*P.S[l][0][-1]*np.array([1e-4, 1e-3, 1e-2, .1, .5]))
    D0 = D1 = D2 = 0; T = np.arange(0, n+1, 8)
    for c in C:
        a = np.abs(X-c); r = diam*2.0**(-np.arange(0, 33)/2)
        F = {k: np.vstack([np.zeros(len(r)), np.cumsum(a[:, None] < k*r[None], axis=0)])[T] for k in (1, 3)}; m = {k: np.array([P.mu(c, k*x) for x in r]) for k in (1, 3)}
        f = lambda k, k2: F[k]-T[:, None]*m[k2][None]                     # count minus t*mu
        def osc(U):                                                        # max over s < t of U(t) - U(s)
            return (U-np.minimum.accumulate(U, axis=0)).max()
        D1 = max(D1, osc(f(1, 3))); D2 = max(D2, osc(-f(3, 1))); D0 = max(D0, osc(f(1, 1)), osc(-f(1, 1)))
    ms = min(np.abs(X[i]-X[:i]).min() for i in range(1, n)); L = np.zeros(len(z)); near = np.full(len(z), 9.0); H0 = 0
    for x in X:
        a = np.abs(z-x); L += np.log(np.maximum(a, 1e-300)); near = np.minimum(near, a); ok = near >= .1*ms; H0 = max(H0, L.max()-L[ok].min())
    print("%-9s n=%d tau %.1f %-4s | D1 %.2f D2 %.2f D0 %.2f | H0 %.1f (log(1/sep) = %.1f)" % (name, n, tau, rule, D1, D2, D0, H0, np.log(1/ms)), flush=True)
for name, P in (("square", square(16000)), ("rhombus", star(2, .97, 16000)), ("star", star(4, .9, 16000)), ("bent", bent(.5, 16000)), ("letter T", tee(.6, 16000))):
    for n, tau, rule in ((100, 1.0, 'max'), (400, 1.0, 'max'), (400, .5, 'rand'), (400, .1, 'left'), (400, .1, 'near')): run(name, P, n, tau, rule)

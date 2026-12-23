# Curated by Paata Ivanisvili
"""Direct tests of the two comparison inequalities with random frozen exteriors (evidence only).
 A. [A], Proposition 8 and [A3], Lemma 2: z_0<...<z_n, z_n fixed, random masses beyond z_n, F_(i+1)-F_i=0 for i<n.
    Claim: (z_(i+1)-z_i)/(z_1-z_0) <= gamma_i/gamma_0, gamma = gaps of the harmonic equilibrium of w_0..w_n.
 B. [A2], Proposition 3, Step 1: random masses on both sides, the left ones dilated about the first free point by S (and moving with it);
    the gaps of the block must satisfy 1 >= dlog g_i/dlog S >= 0, nonincreasing in i.  Checked by comparing S=1 and S=1.3, 3, 30."""
import warnings; warnings.filterwarnings("ignore")
import numpy as np
from scipy.optimize import root
from gaps import solve
rng = np.random.default_rng(21)
def block(w, b, right, wr, left=None, wl=None, S=1.0, g0=None):
    """z_n = 0; right exterior at positions right > 0; left exterior at z_0 - S*left (left > 0)."""
    n = len(w)-1
    def eq(u):
        g = np.exp(u); z = -np.r_[np.cumsum(g[::-1])[::-1], 0.0]
        D = z[:, None]-z[None, :]; np.fill_diagonal(D, 1.); K = np.sign(D)*np.abs(D)**-b; np.fill_diagonal(K, 0.); F = K@w
        F = F-((right[None, :]-z[:, None])**-b)@wr
        if left is not None: F = F+((z[:, None]-z[0]+S*left[None, :])**-b)@wl
        return np.diff(F)/((w[:-1]+w[1:])*g**-b)
    best = None
    for t in range(12):
        s = root(eq, np.log(g0) if g0 is not None and t == 0 else rng.normal(size=n)*.5+np.log((w[:-1]+w[1:]))/(1+b)*.5+rng.uniform(-1, 1), tol=1e-12)
        if np.max(np.abs(s.fun)) < 1e-9: return np.exp(s.x)
    return None
bad = tot = 0; mx = -9
for t in range(300):
    b = rng.uniform(.1, .9); n = rng.integers(2, 8); w = np.exp(rng.uniform(-2.5, 2.5, n+1)); m = rng.integers(1, 6)
    r = np.cumsum(np.exp(rng.uniform(-2, 2, m))); wr = np.exp(rng.uniform(-2.5, 2.5, m)); g = block(w, b, r, wr)
    if g is None: continue
    ga, _ = solve(w, b); q = np.log(g/g[0]*ga[0]/ga); tot += 1; bad += np.any(q > 1e-7); mx = max(mx, np.max(q[1:]))
print("A. solved %d of 300, violations %d, largest log of (left side/right side) for i>=1: %.2e" % (tot, bad, mx))
bad = tot = 0
for t in range(200):
    b = rng.uniform(.1, .9); n = rng.integers(2, 8); w = np.exp(rng.uniform(-2.5, 2.5, n+1)); m, l = rng.integers(1, 6, 2)
    r = np.cumsum(np.exp(rng.uniform(-2, 2, m))); wr = np.exp(rng.uniform(-2.5, 2.5, m)); L = np.cumsum(np.exp(rng.uniform(-2, 2, l))); wl = np.exp(rng.uniform(-2.5, 2.5, l))
    g = block(w, b, r, wr, L, wl)
    if g is None: continue
    prev = g; S0 = 1.
    for S in (1.3, 3., 30.):
        h = block(w, b, r, wr, L, wl, S, prev)
        if h is None: break
        q = np.log(h/prev); tot += 1; bad += np.any(np.diff(q) > 1e-7) or q[0] > np.log(S/S0)+1e-7 or q[-1] < -1e-7; prev = h; S0 = S
print("B. comparisons %d, violations %d" % (tot, bad))

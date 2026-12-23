# Curated by Paata Ivanisvili
# Hostile audit A, Theorem 1 for odd k: the bodies of Nazarov-Ryabogin-Zvavitch (2013), Theorem 2, d' = 4 (meridians f_+, f_-:
# equimeasurable profiles), rotated into R^d, d >= 4.  By the reduction, M_k in R^d is the hyperplane function in R^(k+1).
# Expected: M_3 equal; M_2 and M_4 different (one pair does not serve all k).  Central sections A_k and projections: equal for all k
# (the pairs {h(u),h(-u)} and {rho(u),rho(-u)} coincide), tested here for A_k.  The supports of the two bumps are disjoint.
import numpy as np
from scipy.optimize import minimize_scalar, brentq
from scipy.special import gamma
g, w = np.polynomial.legendre.leggauss(400)
bump = lambda x, c, r: np.where(abs(x-c) < r, np.exp(-1/np.maximum(1-((x-c)/r)**2, 1e-300)), 0.)
def prof(sg):
    eps = .0008
    return lambda x: np.sqrt(np.maximum(1-x*x, 0)) + eps*(sg*(bump(x, .5, .2)-bump(x, -.5, .2)) + bump(x, .85, .13))
def V(f, s, t, k):                            # vol_k of the section <x,u> = t of the body in R^(k+1)
    x = 1-s*s; F = lambda X: f(X)**2-(t-s*X)**2/x; XX = np.linspace(-1, 1, 2001); v = F(XX); pos = np.where(v > 0)[0]
    a = -1. if pos[0] == 0 else brentq(F, XX[pos[0]-1], XX[pos[0]], xtol=1e-15); b = 1. if pos[-1] == 2000 else brentq(F, XX[pos[-1]], XX[pos[-1]+1], xtol=1e-15)
    tot = 0.; cut = [a]+[c for c in (-.7, -.3, .3, .7, .72, .98) if a < c < b]+[b]
    for l, r in zip(cut[:-1], cut[1:]):       # pieces between the end points of the bumps; sin substitution at a and b
        X = .5*(l+r)+.5*(r-l)*np.sin(np.pi/2*g); tot += np.sum(w*np.pi/2*.5*(r-l)*np.cos(np.pi/2*g)*np.maximum(F(X), 0)**((k-1)/2))
    return np.pi**((k-1)/2)/gamma((k+1)/2)/np.sqrt(x)*tot
def M(f, s, k): r = minimize_scalar(lambda t: -V(f, s, t, k), bounds=(-.1, .1), method='bounded', options=dict(xatol=1e-11)); return -r.fun
print('Curated by Paata Ivanisvili\n')
f1, f2 = prof(1), prof(-1); x = np.linspace(-.995, .995, 4001)
for f in (f1, f2): d2 = np.diff(f(x), 2); print('concave on the grid:', bool(d2.max() < 0))
for s in (.1, .3, .5, .65, .75, .85, .95):
    print('s=%.2f  M_k(K1)-M_k(K2): k=2 %.2e  k=3 %.2e  k=4 %.2e;   A_k(K1)-A_k(K2): k=2 %.1e  k=3 %.1e  k=4 %.1e' %
          ((s,)+tuple(M(f1, s, k)-M(f2, s, k) for k in (2, 3, 4))+tuple(V(f1, s, 0., k)-V(f2, s, 0., k) for k in (2, 3, 4))), flush=True)

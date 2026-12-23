# Checks for constructor_A_symmetric.md (not part of the proofs).
# (1) the vector Q of Section 4, Step 3, for random P and y;  (2) Theorem 5(a) for some S_3-invariant bodies of constant width 2 in R^3
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(3); worst = -9; wE = 9
for t in range(8000):
    n = int(rng.integers(2, 12)); P = np.sort(rng.normal(size=n)*rng.choice([.2, 1, 3])+rng.normal())
    if rng.random() < .5: P = np.cumsum(rng.random(n)*(rng.random(n) < .4))
    d = np.linalg.norm(P-P[::-1]); P = P*(2/d if d > 0 else 1)*(1 if rng.random() < .7 else rng.random())
    y = np.sort(rng.normal(size=n)*np.exp(rng.normal(size=n)*.5)+rng.normal())
    lo, hi = 0, 50
    for _ in range(70):
        m = (lo+hi)/2; ok = (np.maximum(m*y, 0)**2).sum()+(np.sqrt((np.minimum(m*y, 0)**2).sum())+2**.5)**2 <= 4; lo, hi = (m, hi) if ok else (lo, m)
    y = y*lo; l = n//2; up = np.arange(n-l, n); lw = n-1-up
    s, a, sg, al = (P[up]-P[lw])/2, (P[up]+P[lw])/2, (y[up]-y[lw])/2, (y[up]+y[lw])/2
    S, V = (np.r_[0, s], np.r_[P[l], a]) if n % 2 else (s, a)
    A = lambda z: np.min(V[None, :]+np.abs(np.atleast_1d(z)[:, None]-S[None, :]), axis=1)
    Q = np.empty(n); Q[up] = sg-A(al); Q[lw] = -sg-A(al)
    if n % 2: Q[l] = -A(y[l])[0]
    g = np.diff(Q); assert (g > -1e-12).all(); worst = max(worst, np.linalg.norm(P+Q))
    if (np.diff(y) > 1e-9).all(): wE = min(wE, np.log(np.maximum(g, 1e-300)).sum()-np.log(np.diff(y)).sum())
print('(1) max |P+Q| = %.12f (<= 2), min E(Q)-E(y) = %.2e (>= 0)' % (worst, wE))

N = 6000; k = np.arange(N)+.5; ph = np.arccos(1-2*k/N); th = np.pi*(1+5**.5)*k; U = np.c_[np.cos(th)*np.sin(ph), np.sin(th)*np.sin(ph), np.cos(ph)]
def hM(U): p = np.linalg.norm(np.maximum(U, 0), axis=1); m = np.linalg.norm(np.minimum(U, 0), axis=1); return np.where(m >= p, 2*np.hypot(p, m)-2**.5*m, 2**.5*p)
def Phi(h):          # maximize g1*g2 over {<x,u> <= h(u)} : for fixed ratio g2 = r g1 a linear program
    best = 0
    for r in np.exp(np.linspace(-2, 2, 41)):   # x = (c, c+g, c+g+r g)
        A = np.c_[U.sum(1), U[:, 1]+(1+r)*U[:, 2]]; s = linprog([0, -1], A_ub=A, b_ub=h, bounds=[(None, None), (0, None)], method='highs'); best = max(best, r*s.x[1]**2)
    return best
M = Phi(hM(U)); print('(2) Phi(M_3) = %.5f' % M)
for tau in (.1, .5, 1): print('    (1-t)M_3+tB, t=%.1f : %.5f' % (tau, Phi((1-tau)*hM(U)+tau)))
print('    average of M_3 and -M_3 : %.5f' % Phi((hM(U)+hM(-U))/2))
f = lambda x: x[:, 0]*x[:, 1]*x[:, 2]        # odd S_3-invariant perturbation of the ball: h = 1+c*xyz
for c in (.3, -.3): print('    h = 1%+.1f xyz : %.5f' % (c, Phi(1+c*f(U))))
f3 = lambda x: (x.sum(1)/3**.5)**3
for c in (.12, -.12): print('    h = 1%+.2f (x+y+z)^3/3^1.5 : %.5f' % (c, Phi(1+c*f3(U))))

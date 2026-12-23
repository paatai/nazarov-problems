# Curated by Paata Ivanisvili
# Blind reconstruction A.  Numerical test of Proposition 6.2 (evidence only): square functions of null kernels against int |R_delta nu|^2 + Lambda^2 |nu|.
# (i)  k_t(X) = t^-1 f(|X|/t), f even, int f = 0;   (ii) k_t(X) = t^-1 f(|X|/t) X/|X|, f odd;   control: (iii) f even with int f != 0 (must blow up with the number of scales).
# nu = N equal point masses of total mass 1; scales t from delta = 1/N up to the diameter; Lambda over dyadic r >= delta.
# usage: python3 check_null_square.py [seconds]      (one process)
import sys, time
import numpy as np
rng = np.random.default_rng(11); budget = float(sys.argv[1]) if len(sys.argv) > 1 else 240
bump = lambda r: np.where(np.abs(r) < 1, np.exp(-1/np.maximum(1-r*r, 1e-12)), 0.0)
f1 = lambda r: bump(r)-.5*bump(r/2)                      # even, integral 0
f2 = lambda r: r*bump(r/2)
f3 = lambda r: bump(r/2)

def quantities(P, delta):
    n = len(P); D = P[:, None]-P[None, :]; r = np.abs(D); w = 1/n; off = ~np.eye(n, dtype=bool); rs = np.where(off, r, 1.0)
    R = w*np.where(off & (r > delta), D/rs**2, 0).sum(1); h = np.log(2)/3; q = np.zeros(3)
    for t in np.exp(np.arange(np.log(delta), np.log(2*r.max())+.01, h)):
        u = r/t
        q += h*w*np.array([np.sum(np.abs(w*np.where(off, k, 0).sum(1)/t)**2) for k in (f1(u), f2(u)*D/rs, f3(u))])
    Lam = max((np.sum(r <= s, axis=1)*w).max()/s for s in np.exp(np.arange(np.log(delta), np.log(2*r.max())+.01, np.log(2)/2)))
    return w*np.sum(np.abs(R)**2), Lam**2, q

def curve(L, ang):
    pts = np.array([0, 1], complex)
    for j in range(L):
        a, b = pts[:-1], pts[1:]; m = (a+b)/2+1j*(b-a)*np.tan(ang(j))/2*rng.choice([-1, 1], len(a)); new = np.empty(2*len(a)+1, complex); new[0::2] = pts; new[1::2] = m; pts = new
    return (pts[:-1]+pts[1:])/2

def cantor(L, gap):
    p = np.zeros(1)
    for j in range(L): p = np.concatenate([p*(1-gap(j))/2, p*(1-gap(j))/2+(1+gap(j))/2])
    return p+0j

ratio = lambda Q: Q[2]/(Q[0]+Q[1])
print("ratios for the kernels (i), (ii), (iii); (iii) has to grow with the number of scales")
for name, F in (("segment", lambda L: np.linspace(0, 1, 2**L)+0j), ("curve, angle .5 random", lambda L: curve(L, lambda j: .5)), ("curve, angle 1/sqrt j", lambda L: curve(L, lambda j: 1/np.sqrt(j+1))),
                ("Cantor gaps 1/(j+2)", lambda L: cantor(L, lambda j: 1/(j+2))), ("Cantor gaps .3", lambda L: cantor(L, lambda j: .3)), ("four corners", None)):
    for L in (6, 8, 10):
        if F is None:
            P = np.zeros(1, complex)
            for j in range(L//2): P = np.concatenate([P/4+c for c in (0, .75, .75j, .75+.75j)])
        else: P = F(L)
        Q = quantities(P, 1/len(P)); print("  %-24s N = %4d : %.3f %.3f %.3f   (int R^2 = %.2f, Lambda^2 = %.2f)" % ((name, len(P))+tuple(ratio(Q))+(Q[0], Q[1])), flush=True)
print("random search for large ratios, kernels (i), (ii)")
for kind in (0, 1):
    for N in (64, 128, 256):
        best = 0; tb = time.time()
        while time.time()-tb < budget/6:
            P = curve(int(np.log2(N)), lambda j: rng.choice([0, .3, .8])) if rng.random() < .5 else cantor(int(np.log2(N)), lambda j: rng.choice([0, .2, .5])); v = ratio(quantities(P, 1/N))[kind]; stall = 0
            while time.time()-tb < budget/6 and stall < 400:
                m = 2**rng.integers(0, int(np.log2(N))); i = m*rng.integers(0, N//m); T = P.copy(); T[i:i+m] += rng.choice([.003, .03, .3])*(rng.normal()+1j*rng.normal()); u = ratio(quantities(T, 1/N))[kind]
                if u > v: P, v, stall = T, u, 0
                else: stall += 1
            best = max(best, v)
        print("  kernel (%s) N = %3d : largest ratio found %.3f" % ("i"*(kind+1), N, best), flush=True)

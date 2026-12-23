# Curated by Paata Ivanisvili
# Blind reconstruction A.  Search for measures that violate Theorem 2 or Theorem 3 for s = 1 (evidence only).
# nu = equal point masses of total mass 1 at N points (a measure at resolution delta), growth Lambda = max over x in supp nu, dyadic r >= delta of nu(B(x,r))/r.
# rho2 = int |R_delta nu|^2 / (int S_nu^2 + Lambda^2),  rho3 = int |R^(xi)_delta nu|^2 / (int |R_delta nu|^2 + Lambda^2) for K = X |X|^(-2+i xi), xi = 1, 2, 4.
# usage: python3 search_s1.py [seconds]      (one process)
import sys, time
import numpy as np
rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 5)
budget = float(sys.argv[1]) if len(sys.argv) > 1 else 300

def phi(r): return np.where(r < 2, (1-r*r/4).clip(0)**2*16/9, 0.0)             # >= 1 on [0,1), support [0,2]

def quantities(P, delta, xis=(1.0, 2.0, 4.0)):
    n = len(P); w = 1.0/n; D = P[:, None]-P[None, :]; r = np.abs(D); np.fill_diagonal(r, np.inf)
    far = r > delta
    with np.errstate(divide='ignore', invalid='ignore'):
        base = np.where(far, D/r**2, 0)                                       # complex form of the vector X/|X|^2
        R = w*base.sum(1); lr = np.log(np.where(far & np.isfinite(r), r, 1.0)); Rx = [w*(base*np.exp(1j*xi*lr)).sum(1) for xi in xis]
    # vector Riesz: |R nu|^2 is |complex sum|^2 since D/r^2 represents the vector X/|X|^2 in R^2 = C
    ts = np.exp(np.arange(np.log(delta/4), np.log(4*np.max(r[np.isfinite(r)]))+.01, np.log(2)/6)); dt = np.log(2)/6
    S2 = np.zeros(n)
    for t in ts:
        k = np.where(np.isfinite(r), D/t**2*phi(r/t), 0); S2 += np.abs(w*k.sum(1))**2*dt
    rr = np.where(np.isfinite(r), r, 0); Lam = 0
    for q in np.exp(np.arange(np.log(delta), np.log(2*rr.max())+.01, np.log(2)/2)):
        Lam = max(Lam, ((rr <= q).sum(1)*w).max()/q)
    I = lambda f: w*np.sum(np.abs(f)**2)
    return I(R), w*S2.sum(), Lam, [I(f) for f in Rx]

def ratios(P, delta):
    R2, S2, L, Rx = quantities(P, delta)
    return R2/(S2+L**2), [x/(R2+L**2) for x in Rx], (R2, S2, L)

def curve(levels, ang, side):
    """polygonal curve: each segment is replaced by two of 1/2 the length, bent by an angle; side = +1: always to the same side, 0: random side"""
    pts = np.array([0, 1], complex)
    for j in range(levels):
        a, b = pts[:-1], pts[1:]; m = (a+b)/2; s = 1.0 if side else rng.choice([-1, 1], len(m))
        m = m+1j*(b-a)*np.tan(ang(j))/2*s
        new = np.empty(2*len(m)+1, complex); new[0::2] = pts; new[1::2] = m; pts = new
    return pts[:-1]+0.5*np.diff(pts)

def comb(levels, frac):
    """segment plus smaller perpendicular segments attached on one side, recursively"""
    out = [np.array([0, 1], complex)]; segs = [(0j, 1+0j)]
    for j in range(levels):
        new = []
        for a, b in segs:
            m = a+(b-a)*(.5+.4*(rng.random()-.5)); d = 1j*(b-a)*frac; new += [(m, m+d), (a, b)]
        segs = new[:200]
    return np.concatenate([a+(b-a)*np.linspace(0, 1, 9) for a, b in segs])

print("families (delta = 1/N): rho2, rho3(xi = 1, 2, 4), int R^2, int S^2, Lambda")
for name, f in (("segment", lambda L: np.linspace(0, 1, 2**L)+0j), ("circle", lambda L: np.exp(2j*np.pi*np.arange(2**L)/2**L)/(2*np.pi)),
                ("bent, angle 1/j, one side", lambda L: curve(L, lambda j: 1/(j+2), 1)), ("bent, angle 1/sqrt j, one side", lambda L: curve(L, lambda j: 1/np.sqrt(j+2), 1)),
                ("bent, angle .4, random side", lambda L: curve(L, lambda j: .4, 0)), ("comb", lambda L: comb(L-3, .5))):
    for L in (6, 8, 10):
        P = f(L); d = 1/len(P); r2, r3, q = ratios(P, d)
        print("  %-32s N = %5d : %.3f | %.3f %.3f %.3f | %.3f %.3f %.2f" % (name, len(P), r2, *r3, *q), flush=True)
print("random search: maximize rho2 and rho3(xi=1) by perturbing points, N = 128, 256 (resolution 1/N)")
t0 = time.time()
for goal in ("rho2", "rho3"):
    for N in (128, 256):
        best = None
        for start in range(4):
            P = curve(int(np.log2(N)), lambda j: rng.choice([0, .3, .6]), 0)+0j; d = 1/N
            f = lambda Q: ratios(Q, d)[0] if goal == "rho2" else ratios(Q, d)[1][0]
            v = f(P); step = .1; tb = time.time()
            while time.time()-tb < budget/16:
                i = rng.integers(N); m = rng.integers(1, N//2+1); idx = (i+np.arange(m)) % N
                Q = P.copy(); Q[idx] = Q[idx]+step*rng.choice([.01, .1, 1])*(rng.normal()+1j*rng.normal())
                u = f(Q)
                if u > v: P, v = Q, u
            if best is None or v > best[0]: best = (v, P)
        print("  %s N = %4d : best ratio %.3f" % (goal, N, best[0]), flush=True)
        np.save('/tmp/work/n058_%s_%d.npy' % (goal, N), best[1])
print("time %.0f s" % (time.time()-t0))

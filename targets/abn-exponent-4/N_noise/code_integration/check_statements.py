# Curated by Paata Ivanisvili
# check_statements.py : check of the integrator. The formulas of the sheet (section "Tools for the
# general finite case") are tested in the form in which they are printed there.
# If E is an interval with |E| = 1, then the exponent at a point x of Sigma is exactly u_Sigma(x)
# (Martin function). So every bound must satisfy  max u_Sigma over the pieces <= bound,  and every
# admissible pair (a,b) must satisfy  max u_Sigma <= a/2+b.  Floating point; no part of a proof.
import numpy as np
rng = np.random.default_rng(20261230)
N = 1200
PHI = (np.arange(N)+0.5)*np.pi/N

def martin(iv):
    """iv: sorted list of (a,b). Returns the list of arrays u on the angle grid of each component."""
    iv = np.array(iv); m = iv.mean(axis=1); r = (iv[:, 1]-iv[:, 0])/2; n = len(iv)
    A = np.zeros((n, n)); B = np.zeros(n); keep = []
    for k in range(n):
        x = m[k]+r[k]*np.cos(PHI)
        Q = np.ones(N)
        for j in range(n):
            if j != k:
                Q = Q*np.abs(x-m[j])/np.sqrt(np.abs((x-iv[j, 0])*(x-iv[j, 1])))
        for l in range(n):
            A[k, l] = np.mean(Q*((x-m[k])/(x-m[l]) if l != k else 1.0))
        B[k] = -np.mean(Q*(x-m[k])); keep.append((x, Q))
    al = np.linalg.solve(A, B); out = []
    for k in range(n):
        x, Q = keep[k]
        f = (x-m[k])+al[k]
        for l in range(n):
            if l != k:
                f = f+al[l]*(x-m[k])/(x-m[l])
        c = np.cumsum(Q*f)*np.pi/N          # integral from phi = 0 (right end) to the grid point
        out.append((x, np.abs(c)))
    return out

def umax(iv):
    return np.array([u.max() for _, u in martin(iv)])

# calibration: one interval 1/2 |T|; two symmetric intervals: harmonic function of Boole type is not used,
# only the one-interval value and the limit of far intervals
print("one interval of length 1: max u = %.6f (exact 0.5)" % umax([(0, 1)])[0])
print("two unit intervals at distance 1000: %.6f %.6f (limit 0.5)" % tuple(umax([(0, 1), (1001, 1002)])))

def clusters():
    """random clusters: list of (hull length, list of intervals), positions on the line"""
    P = rng.integers(2, 9)
    s = np.sort(np.exp(rng.uniform(-4, 1, P)))[::-1]
    order = rng.permutation(P); gaps = np.exp(rng.uniform(-3, 2, P)); x = 0; cl = [None]*P
    for i in order:
        L = s[i]; parts = [(x, x+L)]
        if rng.random() < .3:                 # a cluster with a hole
            c = np.sort(rng.uniform(.2, .8, 2)); parts = [(x, x+L*c[0]), (x+L*c[1], x+L)]
        cl[i] = (x, x+L, parts); x += L+gaps[i]*(s[i] if rng.random() < .5 else 1)
    return s, cl

def dist(p, q):
    return max(q[0]-p[1], p[0]-q[1])

worst = dict(i=0., ii=0., iipair=0., iii=0., iiipair=0.); cnt = dict.fromkeys(worst, 0)
def upd(key, val):
    cnt[key] += 1; worst[key] = max(worst[key], val)
for trial in range(3000):
    s, cl = clusters(); P = len(s)
    iv = sorted(p for c in cl for p in c[2]); um = dict(zip(iv, umax(iv)))
    u = np.array([max(um[p] for p in c[2]) for c in cl])
    D = np.array([[dist(cl[i], cl[j]) if i != j else np.inf for j in range(P)] for i in range(P)])
    X = D[0, 1:].min(); V = np.sqrt((X+s[0])/(X+s[1]))
    for tau in [s[1], s[rng.integers(1, P)], s[1]*rng.random()]:       # (i)
        rho = tau/X
        for i in range(1, P):
            for j in range(i+1, P):
                rho = max(rho, min(s[i], s[j], tau)/D[i, j])
        sel = [i for i in range(1, P) if s[i] <= tau]
        if sel: upd('i', u[sel].max()/(V*(tau+rho*s[1])/2))
    d = np.array([D[j, :j].min() for j in range(1, P)])                # d_j, j = 2..P
    r = (s[1:]/d).max(); beta = np.sqrt(s[1]*(1+r)*(s[1]+r*s[0]))/2    # (ii)
    upd('ii', u[1:].max()/beta); upd('iipair', u.max()/((s[0]-s[1])/2+beta))
    for q in range(2, P+1):                                            # (iii)
        g = d[:q-1].min()*rng.uniform(.3, 1)
        c = (s[q:]/np.minimum(d[q-1:], g)).max() if q < P else 0.
        if c*g <= s[1]:
            b = np.sqrt((g+s[1])*(g+s[0]))*(np.log(1+s[1]/g)+c-np.log(1+c))/2
            upd('iii', u[1:].max()/b); upd('iiipair', u.max()/((s[0]-s[1])/2+b))
for k in worst: print("%-8s tests %5d   largest quotient (must be <= 1): %.4f" % (k, cnt[k], worst[k]))

# closing of gaps: u_T(x) <= u_T''(x'')
bad = -1.; ct = 0
for trial in range(1500):
    n = rng.integers(2, 7); L = np.exp(rng.uniform(-3, 0, n)); G = np.exp(rng.uniform(-4, 1, n-1))
    keep = np.where(rng.random(n-1) < .5, rng.uniform(.05, 1, n-1), 1.)
    def pos(G):
        a = np.concatenate([[0], np.cumsum(L[:-1]+G)]); return [(a[i], a[i]+L[i]) for i in range(n)]
    U, W = martin(pos(G)), martin(pos(G*keep))
    bad = max(bad, max((U[i][1]-W[i][1]).max() for i in range(n))); ct += 1
print("closing gaps: %d pairs, largest value of u_T(x)-u_T''(x'') (must be <= 0): %.2e" % (ct, bad))

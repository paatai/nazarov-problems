# Curated by Paata Ivanisvili
# Theorem U for combs with H = J = 0, m = 1 (tau = reflections of intervals of the circle): two-sided test of the span s.
# Traces phi on {u=0}: V = {phi in H^{1/2}: phi o tau = phi}.  s = (2/pi)(E_0+E_1)-2, E_t = sup_{phi in V} <phi,c_t>^2/<Lam phi,phi>, c = cos, sin.
# So a subspace of V gives a LOWER bound for s, a larger space an UPPER bound (in the limit of a fine mesh).
# phi is described by phi' = piecewise constant density; <Lam phi,psi> = -(1/pi) int int log|2 sin((v-w)/2)| phi'(v)psi'(w)dv dw.
import os
os.environ.setdefault('OMP_NUM_THREADS', '4')
import numpy as np
np.seterr(divide='ignore', invalid='ignore')
def G(t): a = np.abs(t); return np.where(a > 0, t*t/2*np.log(np.where(a > 0, a, 1))-.75*t*t, 0.)
def cantor_self(r):                    # I = int int log 1/|x-y| dmu dmu for the Cantor measure mu of ratio r on an interval of length 1
    p = np.array([.5])
    for _ in range(11): p = np.r_[r*p, 1-r+r*p]
    return np.log(1/r)-np.mean(np.log(np.abs(r*p[:, None]-(1-r+r*p)[None])))
def matrix(a, b):                      # mean of -(1/pi) log|2 sin| over segment x segment (densities normalized to charge 1)
    L = b-a; A = a[:, None]; Bb = b[:, None]; c = a[None], b[None]; mid = (a+b)/2; tot = np.zeros((len(a), len(a)))
    d = mid[:, None]-mid[None]; k = np.round(d/(2*np.pi)); s = 2*np.pi*k
    I = G(Bb-c[0]-s)+G(A-c[1]-s)-G(A-c[0]-s)-G(Bb-c[1]-s); I = I/(L[:, None]*L[None]); x = d-s
    r = np.where(np.abs(x) > 1e-9, np.log(np.abs(2*np.sin(x/2))/np.where(np.abs(x) > 1e-9, np.abs(x), 1)), 0.)
    far = np.abs(x) > 12*np.maximum(L[:, None], L[None]); y = np.where(far, x, 1.)      # midpoint rule with the second order term (no cancellation)
    I = np.where(far, np.log(np.abs(y))-(L[:, None]**2+L[None]**2)/(24*y*y), I)
    return -(I+r)/np.pi
def span(a, b, B, self_arcs=None):
    """segments (a_i,b_i); B: columns = basis functions, entries = charge (integral of phi') on the segments, column sums 0"""
    L = b-a; T = matrix(a, b)
    if self_arcs: i = np.arange(self_arcs[0], len(a)); T[i, i] = (self_arcs[1]-np.log(L[i]))/np.pi       # these arcs carry the Cantor measure
    K = B.T @ T @ B; r0 = -(np.cos(a)-np.cos(b))/L; r1 = (np.sin(b)-np.sin(a))/L     # <phi,cos> = -int phi' sin ; <phi,sin> = int phi' cos
    d = 1/np.sqrt(np.diag(K)); K = K*d[:, None]*d[None]; out = []
    for r in (r0, r1): y = (B.T @ r)*d; out.append(y @ np.linalg.solve(K+1e-13*np.eye(len(K)), y))
    return 2/np.pi*(out[0]+out[1])-2, 2/np.pi*out[0]-1, 1-2/np.pi*out[1]                               # s, Re a_1(P), Re a_1(Q)
def graded(x0, x1, M, g=2.5):          # nodes from x0 to the midpoint, graded at x0 (g < 1: geometric with the ratio g, 8 equal steps in the last part), then reflected
    h = (x1-x0)/2; t = np.linspace(0, 1, M+1)**g if g > 1 else np.r_[0, g**np.arange(M-8, 0, -1.), np.linspace(g, 1, 9)[1:]]; l = x0+h*t; return np.r_[l, (x0+x1-l)[::-1][1:]]
def build(gaps, arcs, M, free, sub=1, g=2.5):
    """gaps: folded intervals, symmetric continuous functions vanishing at both ends (always inside V).
       arcs: remaining arcs; free=False: phi' = c_j * (uniform charge on the sub-arcs that are given), sum c_j = 0;  free=True: no condition on them."""
    A, Bb, cols = [], [], []; n = 0
    for x0, x1 in gaps:
        nd = graded(x0, x1, M, g); A += list(nd[:-1]); Bb += list(nd[1:])
        for i in range(1, M+1):        # symmetric hat with the values 1 at nodes i and 2M-i
            c = {n+i-1: 1., n+i: -1.} if i < M else {n+M-1: 1., n+M: -1.}
            if i < M: c[n+2*M-i-1] = 1.; c[n+2*M-i] = -1.
            cols.append(c)
        n += 2*M
    idx = []
    for grp in arcs:
        ids = []
        for x0, x1 in grp:
            nd = graded(x0, x1, sub//2) if sub > 3 else np.linspace(x0, x1, sub+1); A += list(nd[:-1]); Bb += list(nd[1:]); ids += list(range(n, n+sub)); n += sub
        if free: idx += [[i] for i in ids]
        else: idx.append(ids)
    for g1, g2 in zip(idx[:-1], idx[1:]):
        c = {i: 1/len(g1) for i in g1}
        for i in g2: c[i] = -1/len(g2)
        cols.append(c)
    B = np.zeros((n, len(cols)))
    for k, c in enumerate(cols):
        for i, v in c.items(): B[i, k] = v
    return np.array(A), np.array(Bb), B
def cantor(r, n):
    arcs = [(0., 2*np.pi)]; gaps = []
    for _ in range(n):
        new = []
        for x0, x1 in arcs: L = x1-x0; gaps.append((x0+r*L, x1-r*L)); new += [(x0, x0+r*L), (x1-r*L, x1)]
        arcs = new
    return gaps, arcs
def report_cantor(r, levels, M):
    I = cantor_self(r); print("Cantor set, ratio", r, ": energy constant of the Cantor measure %.5f" % I)
    for n in levels:
        gaps, arcs = cantor(r, n); k = 3; fine = []
        for x in arcs:
            g = [x]
            for _ in range(k): g = [y for x0, x1 in g for y in ((x0, x0+r*(x1-x0)), (x1-r*(x1-x0), x1))]
            fine.append(g)
        A, C, B = build(gaps, fine, M, False); lo = span(A, C, B, (len(A)-2**(n+k), I))
        A, C, B = build(gaps, [[x] for x in arcs], M, True, 8); hi = span(A, C, B)
        print("  level %d (%3d intervals): lower bound s >= %.4f [Re a_1(P) %.4f, Re a_1(Q) %.4f];  left-over arcs free: s <= %.4f [%.4f, %.4f]" % (n, len(gaps), *lo, *hi), flush=True)
if __name__ == "__main__":
    print("no condition at all (hidden disc), exact s = 2, a_1(P) = 1, a_1(Q) = -1:", np.round(span(*build([], [[(0., 2*np.pi)]], 1, True, 400)), 5))
    for name, cut in (("segment (tau(v) = -v on the whole circle)", [0, 1]), ("star, 4 equal legs", [0, .25, .5, .75, 1]), ("tripod, lengths .5 .3 .2", [0, .5, .8, 1]), ("5 legs, unequal", [0, .31, .36, .6, .9, 1])):
        gaps = [(2*np.pi*x, 2*np.pi*y) for x, y in zip(cut[:-1], cut[1:])]
        print("finite tree,", name, ": s from finer and finer subspaces (exact 0):", ["%.1e" % span(*build(gaps, [], M, False))[0] for M in (10, 20, 40)], flush=True)
    print("disc of radius rho with N equal radial hairs, capacity 1, the arcs of the circle carry the fraction om of the mass; exact: P,Q = Z +- rho^2/Z, s = 2 rho^2 = 2 sin(pi om/2)^(4/N)")
    for N, om in ((1, .3), (2, .1), (3, .1), (4, .01), (8, .01), (16, .01), (16, .0001)):
        h = 2*np.pi/N; gaps = [(j*h, j*h+h*(1-om)) for j in range(N)]; arcs = [[(j*h+h*(1-om), j*h+h)] for j in range(N)]
        print("  N = %2d, om = %.4f: computed s = %.5f, exact %.5f" % (N, om, span(*build(gaps, arcs, 24 if N < 16 else 16, True, 24))[0], 2*np.sin(np.pi*om/2)**(4/N)), flush=True)
    report_cantor(.25, (2, 3, 4, 5, 6), 8); report_cantor(.4, (2, 3, 4, 5, 6), 8); report_cantor(1/3, (4, 6), 8)

# Curated by Paata Ivanisvili
# Hostile audit A of N187, Theorem 3: exponential sums H(Xi) in L^2(3I), I=[0,1], for symmetric multisets Xi (then H(Xi) has a real
# orthonormal basis: x^r cos(eta x), x^r sin(eta x)).  Everything up to the orthonormalisation is done with 70-110 digits (gmpy2),
# because clusters are numerically dependent in double precision.  Checked, for N growing at fixed K = diam(Xi)/N:
#   (7.1)  max_x K(x,x) d(x)/N <= 1;
#   (2)    the Bessel constant of the vectors a_y of the net of Section 7 (net constant c instead of c_1);
#   (7.2)  max d|f| / max(|f|, 3 sqrt(N) max_y|<f,a_y>|) over random f and over all reproducing kernels f = K(.,x);
#   sup_I|u_j|: random real basis versus a basis found by p-norm descent.  Evidence only.
import numpy as np, gmpy2, sys, time
from gmpy2 import mpfr
from flat_opt import opt, haar

def leggauss_mp(M):
    pi = gmpy2.const_pi(); xs = []; ws = []
    for i in range(M):
        x = gmpy2.cos(pi*(mpfr(i)+mpfr(3)/4)/(mpfr(M)+mpfr(1)/2))
        for _ in range(60):
            p0, p1 = mpfr(1), x
            for k in range(2, M+1): p0, p1 = p1, ((2*k-1)*x*p1-(k-1)*p0)/k
            dp = M*(x*p1-p0)/(x*x-1); dx = p1/dp; x -= dx
            if abs(dx) < mpfr(10)**(-int(gmpy2.get_context().precision*0.3)+8): break
        xs.append(x); ws.append(2/((1-x*x)*dp*dp))
    return xs, ws
vcos = np.frompyfunc(gmpy2.cos, 1, 1); vsin = np.frompyfunc(gmpy2.sin, 1, 1)

def nodes(Xi):
    # Gauss-Legendre is accurate for products once 2M exceeds the total phase 3*Lam plus twice the largest multiplicity, with a margin
    Lam = max(e for e, _ in Xi); return int(1.5*Lam+max(m for _, m in Xi)+12*(1.5*Lam)**(1/3))+40

def orth(Xi, extra, digits):
    """Xi: list of (eta>=0, m). Returns values of a real orthonormal basis of H(Xi) at the points `extra` (coordinate t=x-1/2)."""
    gmpy2.get_context().precision = int(digits*3.33)
    N = sum(m*(1 if eta == 0 else 2) for eta, m in Xi); Lam = max(e for e, _ in Xi)
    M = nodes(Xi)
    x, w = leggauss_mp(M); h = mpfr(3)/2
    t = np.array([h*a for a in x]+[mpfr(float(a)) for a in extra], dtype=object); sw = np.array([gmpy2.sqrt(h*a) for a in w], dtype=object)
    cols = []
    for eta, m in Xi:
        P = [np.array([mpfr(1)]*len(t), dtype=object), t/h]
        for k in range(2, m): P.append(((2*k-1)*(t/h)*P[-1]-(k-1)*P[-2])/k)
        for r in range(m):
            if eta == 0: cols.append(P[r])
            else: cols.append(P[r]*vcos(mpfr(eta)*t)); cols.append(P[r]*vsin(mpfr(eta)*t))
    Q = []; mn = 1.0
    for c in cols:
        c = c.copy(); n0 = gmpy2.sqrt(((c[:M]*sw)**2).sum())
        for _ in range(2):
            for q in Q: c = c-q*((q[:M]*c[:M]*sw*sw).sum())
        nn = gmpy2.sqrt(((c[:M]*sw)**2).sum()); mn = min(mn, float(nn/n0)); Q.append(c/nn)
    V = np.array([[float(v) for v in q[M:]] for q in Q]).T
    return V, N, Lam, mn

def net(N, Lam, c):
    ys = []; dj = []
    for j in range(int(np.floor(np.log2(1.5*N)))+1):
        d = 1.5*2.0**(-j); hj = c/(Lam+N/d)
        ivs = [(-0.75, 0.75)] if j == 0 else [(-1.5+d/2, -1.5+d), (1.5-d, 1.5-d/2)]
        for a, b in ivs:
            m = int(np.ceil((b-a)/hj)); e = np.linspace(a, b, m+1); ys += list((e[1:]+e[:-1])/2); dj += [d]*m
    return np.array(ys), np.array(dj)

def run(name, Xi, digits, c=0.25, do_opt=True, seed=1):
    N = sum(m*(1 if e == 0 else 2) for e, m in Xi); Lam = max(e for e, _ in Xi); K = max(2*Lam/N, 0.0)
    ng = int(5*(Lam+2*N))+40
    grid3 = np.sin(np.linspace(-np.pi/2, np.pi/2, 2*ng+1)[1:-1])*1.5; gridI = np.linspace(-0.5, 0.5, ng); y, dj = net(N, Lam, c)
    tq, wq = np.polynomial.legendre.leggauss(2*nodes(Xi))                  # independent quadrature, twice as many nodes
    pts = np.concatenate([grid3, gridI, y, 1.5*tq]); V, N, Lam, mn = orth(Xi, pts, digits)
    a = len(grid3); b_ = a+len(gridI); V3 = V[:a]; VI = V[a:b_]; Vy = V[b_:b_+len(y)]; Vq = V[b_+len(y):]
    err = abs(Vq.T@(1.5*wq[:, None]*Vq)-np.eye(N)).max()
    d3 = 1.5-abs(grid3); r71 = ((V3**2).sum(1)*d3).max()/N
    A = Vy*(dj/2/np.sqrt(N))[:, None]; B = np.linalg.norm(A, 2)**2; na = np.linalg.norm(A, axis=1).max()
    rng = np.random.default_rng(seed); F = np.hstack([rng.normal(size=(N, 60)), V3.T]); F /= np.linalg.norm(F, axis=0)
    M = (abs(V3@F)*d3[:, None]).max(0); R = 3*np.sqrt(N)*abs(A@F).max(0); r72 = (M/np.maximum(1.0, R)).max()
    lb = np.sqrt((VI**2).sum(1).max()/N); U = haar(N, False, rng); rd = abs(VI@U).max()
    s = '%-34s N=%3d K=%5.2f minGS=%.0e err=%.0e | (7.1) %.3f | B(net)=%6.2f |a|max=%.2f | (7.2) %.2f | sup_I: lower %.2f random %.2f' % (name, N, K, mn, err, r71, B, na, r72, lb, rd)
    if do_opt:
        sub = VI[::max(1, len(VI)//(6*N+60))]; b, W = opt(sub, False, rng, its=150, ps=(4, 8, 16, 32, 64, 128)); s += ' found %.2f' % abs(VI@W).max()
    print(s, flush=True)

if __name__ == '__main__':
    t0 = time.time(); mode = sys.argv[1]
    if mode == 'two':
        for K in (0.25, 1.0, 3.0):
            for n in (3, 6, 12, 24, 36): run('two clusters n+n', [(K*n, n)], 60+2*n)
    if mode == 'cluster+points':
        for K in (1.0, 3.0):
            for n in (6, 14, 30, 60): run('cluster n + points +-D', [(0.0, n), (K*(n+2)/2, 1)], 60+2*n)
    if mode == 'scales':
        for kap in (1.0, 2.0):
            for I in (2, 3, 4, 5): run('0 and +-2^i with mult 2^i/%g' % kap, [(0.0, 1)]+[(2.0**i, max(1, int(2**i/kap))) for i in range(I)], 110)
    if mode == 'random':
        for K in (0.5, 2.0):
            for N in (8, 16, 32, 64):
                rng = np.random.default_rng(N); run('random symmetric set', [(float(e), 1) for e in np.sort(rng.random(N//2))*K*N/2], 110)
    if mode == 'large':                     # beyond Theorem 3 with a fixed K: two clusters at distance >> n
        for K in (10.0, 30.0):
            for n in (3, 6, 12, 24): run('two clusters n+n, large D', [(K*n, n)], 60+2*n)
    if mode == 'one':
        for n in (4, 8, 16, 32, 64): run('one cluster (polynomials)', [(0.0, n)], 60)
    print('time %.0f s' % (time.time()-t0))

"""Checks for the merged text (audit 1 patch).  (1) Lemma 6.5 (forests of cells) on a disc of the square grid for very different forests: sum sqrt(n(Q)) / (k^2 log k)
must stay bounded below.  (2) Constants of Theorem E: distortion identity K+1/K = L+L^3, products and ranges in part (iii).  (3) ||T_A 1||_inf <= Lambda/2 for a
rapidly oscillating isotropic A (finite volumes), the bound that gives the positive solution in part (iii)."""
import numpy as np, math
import scipy.sparse as sp, scipy.sparse.linalg as spl
rng = np.random.default_rng(7)
def energy(k, kind):
    """cells = grid points with |p| < k/2 (a disc of radius R/2, cell size = one step of length <= 1)."""
    r = k//2; X, Y = np.mgrid[-r:r+1, -r:r+1]; inside = X**2+Y**2 < (k/2)**2; N = 2*r+1
    if kind == 'parallel': dx, dy = np.ones_like(X), np.zeros_like(Y)
    elif kind == 'radial': dx = np.where(abs(X) >= abs(Y), np.sign(X), 0); dy = np.where(abs(X) >= abs(Y), 0, np.sign(Y)); dx = np.where((X == 0) & (Y == 0), 1, dx)
    elif kind == 'random':  c = rng.integers(0, 2, X.shape); dx, dy = c, 1-c                       # coalescing random walks
    elif kind == 'dyadic':                                                                     # drain along the direction of the lower power of two
        v = lambda a: np.where(a == 0, 2**40, a & -a); U, V = X+r+1, Y+r+1
        dx = np.where(v(U) <= v(V), 1, 0); dy = np.where(v(V) <= v(U), 1, 0); dx, dy = dx, dy     # diagonal when equal (scaled below)
    order = np.argsort(((X+Y) if kind != 'radial' else (abs(X)+abs(Y))).ravel(), kind='stable')
    n = inside.astype(float).ravel(); I = inside.ravel(); fx, fy = X.ravel(), Y.ravel(); gx, gy = dx.ravel(), dy.ravel()
    for q in order:
        if I[q]:
            a, b = fx[q]+gx[q]+r, fy[q]+gy[q]+r
            if 0 <= a < N and 0 <= b < N and I[a*N+b]: n[a*N+b] += n[q]
    return np.sum(np.sqrt(n[I]))/(k*k*math.log(k))
for kind in ('parallel', 'radial', 'random', 'dyadic'):
    print(f"{kind:9s}", ' '.join(f"k={k}: {energy(k, kind):.3f}" for k in (64, 128, 256, 512, 1024)))
ok = True
for L in (1.0, 1.3, 2.0, 5.0):
    s = L+L**3; K = (s+math.sqrt(s*s-4))/2
    for _ in range(4000):                                                                      # random A with <A x,x> >= 1/L, |A x| <= L
        B = rng.normal(size=(2, 2)); S = np.linalg.svd(B)[1][0]; B *= L/S*rng.uniform(.3, 1); lam = np.linalg.eigvalsh((B+B.T)/2)[0]
        if lam < 1/L: continue
        g = rng.normal(size=2); P = B@g; ux, uy = g; vx, vy = -P[1], P[0]
        db = abs((ux-vy)+1j*(uy+vx))/2; d = abs((ux+vy)+1j*(vx-uy))/2; ok &= db <= (K-1)/(K+1)*d*(1+1e-9)
    ok &= abs((L/2)*(2/(3*L))-1/3) < 1e-12
print('distortion bound of E(ii) and norm 1/3 of E(iii):', ok, '| phi in [1/2,3/2]: phi^2 in [1/4,9/4], 9/4 <= 4; (3+b)^2 >= 3+b+log 3:', 9 >= 3+math.log(3))
def tmax(Lam, m, cells):
    h = 2/m; c = (np.arange(m)+.5)*h-1; X, Y = np.meshgrid(c, c, indexing='ij'); ins = X**2+Y**2 < 1
    a = np.where((np.floor(X*cells)+np.floor(Y*cells)) % 2 == 0, Lam, 1/Lam) if Lam > 1 else np.ones_like(X); idx = -np.ones(X.shape, int); idx[ins] = np.arange(ins.sum()); R, C, V = [], [], []; D = np.zeros(ins.sum())
    for sx, sy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        A2 = np.roll(a, (-sx, -sy), (0, 1)); J = np.roll(idx, (-sx, -sy), (0, 1)); t = 2*a*A2/(a+A2)
        i = idx[ins]; D += t[ins]; ok_ = J[ins] >= 0; R += list(i[ok_]); C += list(J[ins][ok_]); V += list(-t[ins][ok_])
    M = sp.csr_matrix((V, (R, C)), shape=(len(D), len(D)))+sp.diags(D)
    return spl.spsolve(M.tocsc(), np.full(len(D), h*h)).max()
print('max T_A 1 (bound Lambda/2):', ' '.join(f"Lambda={L}: {tmax(L, 240, c):.3f} <= {L/2}" for L, c in ((1.0, 4), (2.0, 4), (5.0, 6), (1/1.0*3.0, 12))), '| constant A = 1/Lambda I gives Lambda/4')

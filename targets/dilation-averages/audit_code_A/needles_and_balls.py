# Curated by Paata Ivanisvili
# Theorem 4.  (A) One needle: density psi with psi^g affine, g = kap/(1-kap) (log psi affine for kap = 0) on [0,1], C = random union of intervals; explicit certificate of Step 1 against 1-Phi_kap(Z) and against the LP value Psi.
# (C) The same bound for densities on [0,1] that are kappa-concave, but not monotone (here Step 2 is needed).
# (B) K = unit ball of R^n, w = normalized volume, C = random union of spherical shells {r in F}: by averaging over rotations the optimal g is radial, so Psi(w) is a linear program in g(r),
#     with the constraints mu_[x,y](g) <= delta, |x| in F, y in K arbitrary (radius and angle).  Theorem 4: Psi <= 1-Phi_{1/n}(w(C)); equality for C = concentric ball.
import numpy as np
from scipy.optimize import linprog
def Phi(k, r, dl): return r**dl if abs(k) < 1e-12 else (dl*r**k+1-dl)**(1/k)
def needle(rng, N=240):
    kap = rng.choice([-3., -1., -.3, 0., .1, .25, 1/3, .5]); dl = rng.choice([.02, .1, .3, .5, .8, .97]); e0, e1 = 1., rng.choice([0.02, .2, .6, 1.5, 4., 20.]); g = kap/(1-kap)
    # psi on a fine grid, non-increasing in u after a reflection (u = distance from the end with the large density)
    M = 40; uf = (np.arange(N*M)+.5)/(N*M); psi = np.exp(np.log(e1/e0)*uf) if kap == 0 else (e0+(e1-e0)*uf)**(1/g)
    if psi[-1] > psi[0]: psi = psi[::-1]
    psi = psi/psi.mean(); F = np.zeros(N, bool)
    for _ in range(rng.integers(1, 4)): a = rng.integers(0, N); F[a:a+rng.integers(2, N//4)] = True
    p = psi.reshape(N, M).mean(1)/N; Z = p[F].sum(); b0 = np.argmax(F)/N; cum = np.r_[0, np.cumsum(psi)]/(N*M); Nf = lambda u: 1-np.interp(u, np.arange(N*M+1)/(N*M), cum); Y = Nf(b0)
    cert = 1-Nf(dl*b0)+dl*(Y-Z); bound = 1-Phi(kap, Z, dl)
    A = []; xs = [j for j in range(N+1) if (j < N and F[j] and (j == 0 or not F[j-1])) or (j > 0 and F[j-1] and (j == N or not F[j]))]
    for x in xs:
        for y in range(N+1):
            if y != x: v = np.zeros(N); v[min(x, y):max(x, y)] = 1/abs(x-y); A.append(v)
    lp = linprog(-p, A_ub=np.array(A), b_ub=np.full(len(A), dl), bounds=[(0, 0. if f else 1.) for f in F]); return kap, dl, Z, -lp.fun, cert, bound
def general(rng, N=240):      # kappa-concave density that need not be monotone: psi = (min of affine functions)^(1/g), or exp(min of affine functions)
    kap = rng.choice([0., .25, 1/3, .5]); dl = rng.choice([.1, .3, .5, .8]); u = (np.arange(N)+.5)/N; h = np.min([rng.uniform(.3, 2)+rng.uniform(-6, 6)*(u-rng.random()) for _ in range(4)], axis=0); h = h-h.max()+rng.uniform(.2, 2)
    psi = np.exp(h) if kap == 0 else np.maximum(h, 0)**((1-kap)/kap); p = psi/psi.sum(); F = np.zeros(N, bool)
    for _ in range(rng.integers(1, 4)): a = rng.integers(0, N-3); F[a:a+rng.integers(2, N//4)] = True
    Z = p[F].sum(); A = []
    for x in [j for j in range(N+1) if (j < N and F[j] and (j == 0 or not F[j-1])) or (j > 0 and F[j-1] and (j == N or not F[j]))]:
        for y in range(N+1):
            if y != x: v = np.zeros(N); v[min(x, y):max(x, y)] = 1/abs(x-y); A.append(v)
    return kap, dl, Z, -linprog(-p, A_ub=np.array(A), b_ub=np.full(len(A), dl), bounds=[(0, 0. if f else 1.) for f in F]).fun, 1-Phi(kap, Z, dl) if Z > 1e-9 else 1.
def seg_fraction(rx, ry, th, edges):      # fraction of the segment from (rx,0) to ry(cos th, sin th) inside each shell [edges_i, edges_{i+1})
    dx, dy = ry*np.cos(th)-rx, ry*np.sin(th); L2 = dx*dx+dy*dy
    if L2 < 1e-18: return None
    t0 = -(rx*dx)/L2; m2 = max(rx*rx-t0*t0*L2, 0.); h = np.sqrt(np.maximum(edges**2-m2, 0)/L2); lo, hi = np.clip(t0-h, 0, 1), np.clip(t0+h, 0, 1); return np.diff(hi-lo)
def ball(n, F, N, dl, na=41):
    e = np.arange(N+1)/N; w = np.diff(e**n); inC = np.zeros(N, bool)
    for a, b in F: inC[a:b] = True
    rx = sorted({a/N for a, b in F}|{b/N for a, b in F}|{(a+b)/(2*N) for a, b in F}); A = []
    for x in rx:
        for y in e[1:]:
            for th in np.linspace(0, np.pi, na):
                v = seg_fraction(x, y, th, e)
                if v is not None: A.append(v)
    lp = linprog(-w, A_ub=np.array(A), b_ub=np.full(len(A), dl), bounds=[(0, 0. if c else 1.) for c in inC], method='highs'); return -lp.fun, 1-Phi(1/n, w[inC].sum(), dl), w[inC].sum()
if __name__ == '__main__':
    rng = np.random.default_rng(4); R = [needle(rng) for _ in range(120)]
    print('(A) 120 needles: max(LP-certificate) = %.2e, max(certificate-bound) = %.2e (both must be <= 0 up to the grid), min(bound-LP) = %.4f, max(certificate-LP) = %.4f' % (max(r[3]-r[4] for r in R), max(r[4]-r[5] for r in R), min(r[5]-r[3] for r in R), max(r[4]-r[3] for r in R)))
    G = [general(rng) for _ in range(120)]; print('(C) 120 densities on a line that need not be monotone, kappa in {0, 1/4, 1/3, 1/2}: max(LP-bound) = %.2e (must be <= 0), smallest and largest w(C): %.4f, %.4f' % (max(r[3]-r[4] for r in G), min(r[2] for r in G), max(r[2] for r in G)))
    print('(B) concentric ball C = {r <= 0.4}, N = 40: LP value, exact 1-u^n, u = 1-delta+0.4 delta')
    for n, dl in ((2, .5), (3, .5), (3, .25), (5, .75)): v, b, z = ball(n, [(0, 16)], 40, dl); print('   n = %d, delta = %.2f: %.6f, %.6f' % (n, dl, v, b))
    print('    random shells: LP value <= bound 1-Phi_{1/n}(w(C))')
    for n in (2, 3, 5):
        for _ in range(4):
            a = int(rng.integers(0, 34)); F = [(a, a+int(rng.integers(2, 7)))]
            if rng.random() < .5: c = int(rng.integers(0, 36)); F.append((c, c+3))
            dl = float(rng.choice([.1, .4, .8, .95])); v, b, z = ball(n, F, 40, dl); print('   n = %d, delta = %.2f, C shells %s, w(C) = %.4f: %.4f <= %.4f %s' % (n, dl, F, z, v, b, 'ok' if v <= b+1e-9 else 'VIOLATION'))

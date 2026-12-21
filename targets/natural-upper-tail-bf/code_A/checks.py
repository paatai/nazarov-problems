"""Curated by Paata Ivanisvili.
Numerical sanity checks (evidence only, no proof) for constructor_A.md, m = 2:
 (1) Lemma 7.1  one-box density bound: -1/2 log det Cov - 2(m+1) sum l_r <= C k^2 (print the implied C)
 (2) Lemma 7.2  exponential sums on discs
 (3) Lemma 7.4  almost independence of separated boxes: smallest eigenvalue of I+E
 (strongly contracted clusters, whose points coincide in double precision, are treated in checks_exact.py)
 (4) Lemma 6.1  ratio  max_t avg[n_t^{1/m} lambda_t 1] / (K^{1/m} max(lambda_B, avg l_r)) for clustered sets
"""
import math, random
import numpy as np
import mpmath as mp
mp.mp.dps = 400
print("Curated by Paata Ivanisvili -- output of checks.py (evidence only)")
rng = np.random.default_rng(1); random.seed(1)

def cov_block(x, y):
    # covariance of (F, d1F, d2F)(x) with (F, d1F, d2F)(y), K = exp(-|x-y|^2/2)
    d = [x[0]-y[0], x[1]-y[1]]
    K = mp.exp(-(d[0]**2+d[1]**2)/2)
    B = mp.matrix(3, 3)
    B[0, 0] = K
    for j in range(2):
        B[0, j+1] = d[j]*K          # d/dy_j
        B[j+1, 0] = -d[j]*K         # d/dx_j
        for i in range(2):
            B[i+1, j+1] = ((1 if i == j else 0) - d[i]*d[j])*K
    return B

def cov(pts):
    n = len(pts); A = mp.matrix(3*n, 3*n)
    for a in range(n):
        for b in range(n):
            B = cov_block(pts[a], pts[b])
            for i in range(3):
                for j in range(3):
                    A[3*a+i, 3*b+j] = B[i, j]
    return A

def logdet(A):
    L = mp.cholesky(A); return 2*sum(mp.log(L[i, i]) for i in range(A.rows))

def conf(k, r, kind):
    if kind == 'uniform':
        P = r*rng.uniform(-1, 1, (k, 2))/math.sqrt(2)
    elif kind == 'line':
        P = np.stack([np.linspace(-r, r, k), np.zeros(k)], 1)
    elif kind == 'cluster':
        P = 1e-6*rng.normal(size=(k, 2))
    elif kind == 'pairs':
        q = r*rng.uniform(-1, 1, ((k+1)//2, 2))/math.sqrt(2)
        P = np.concatenate([q, q+1e-9*rng.normal(size=q.shape)])[:k]
    elif kind == 'multi':
        P = np.array([[r*0.7*2.0**(-3*i)*math.cos(i), r*0.7*2.0**(-3*i)*math.sin(i)] for i in range(k)])
    return [[mp.mpf(float(a)), mp.mpf(float(b))] for a, b in P]

print('(1) Lemma 7.1, m=2: C = (-1/2 logdet - 6 sum l_r)/k^2, and -1/2 logdet, 6 sum l_r')
for k, r in [(2, 1.0), (4, 1.5), (6, 2.0), (9, 3.0), (12, 3.5)]:
    for kind in ['uniform', 'line', 'cluster', 'pairs', 'multi']:
        P = conf(k, r, kind)
        ld = -logdet(cov(P))/2
        sl = sum(mp.log(1+3*r/mp.sqrt((P[a][0]-P[b][0])**2+(P[a][1]-P[b][1])**2)) for a in range(k) for b in range(a))
        print(k, r, kind, mp.nstr((ld-6*sl)/k**2, 5), mp.nstr(ld, 6), mp.nstr(6*sl, 6))

print('(2) Lemma 7.2: max of |P(tau)| / bound over random examples (must be <= 1)')
worst = 0
for trial in range(400):
    n = random.randint(1, 8); Lam = random.uniform(0.1, 3); s = random.uniform(0.2, 1.5)
    mu = [Lam*random.random()*mp.e**(1j*random.uniform(0, 2*math.pi)) for _ in range(n)]
    if random.random() < .5: mu = [mu[0]+(m_-mu[0])*mp.mpf(10)**(-6)*(0.5) if abs(mu[0]) < Lam/2 else m_ for m_ in mu]
    c = [mp.mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(n)]
    # random combination, sometimes a near-cancelling one (divided difference)
    if random.random() < .5 and n > 1 and len(set(map(str, mu))) == n:
        c = [1/mp.fprod(mu[i]-mu[l] for l in range(n) if l != i) for i in range(n)]
    f = lambda t: mp.fsum(c[i]*mp.exp(mu[i]*t) for i in range(n))
    ms = max(abs(f(s*mp.e**(2j*mp.pi*q/48))) for q in range(48))
    t = s*random.uniform(1, 6)
    val = max(abs(f(t*mp.e**(2j*mp.pi*q/48))) for q in range(48))
    Lm = max(abs(m_) for m_ in mu)
    bound = n*(t/s)**(n-1)*mp.exp(Lm*(s+t))*ms
    worst = max(worst, val/bound)
print('   worst ratio', mp.nstr(worst, 5))

print('(3) Lemma 7.4: two or three boxes, clustered points; smallest eigenvalue of I+E')
mp.mp.dps = 120
def ortho_gram(groups):
    pts = [p for g in groups for p in g]; A = cov(pts); N = A.rows
    T = mp.zeros(N, N); off = 0
    for g in groups:
        n = 3*len(g); S = A[off:off+n, off:off+n]; Li = mp.inverse(mp.cholesky(S))
        for i in range(n):
            for j in range(n): T[off+i, off+j] = Li[i, j]
        off += n
    G = T*A*T.T
    G = np.array([[float(G[i, j]) for j in range(N)] for i in range(N)])
    return np.linalg.eigvalsh(G)[0]
for Lsep in [1.5, 2, 3, 4, 6]:
    for scale in [1, 1e-3]:
        r1, r2 = 2.0, 1.0
        g1 = [[mp.mpf(float(v)) for v in r1*scale*rng.uniform(-1, 1, 2)/1.5] for _ in range(4)]
        g2 = [[mp.mpf(float(v)) for v in r2*scale*rng.uniform(-1, 1, 2)/1.5] for _ in range(2)]
        g2 = [[p[0]+Lsep*(r1+r2), p[1]] for p in g2]
        print('  L=%g cluster scale %g  lambda_min=%.6f' % (Lsep, scale, ortho_gram([g1, g2])))

print('(4) Lemma 6.1 (m=2, A0 replaced by 1, r=1): ratio of the lower bound (6.2) to K^{1/2} max(lambda_B, avg l)')
def ratio(P, m=2):
    K = len(P); D = np.sqrt(((P[:, None, :]-P[None, :, :])**2).sum(-1)); r = 1.0
    off = ~np.eye(K, dtype=bool)
    l = np.log(1+3*r/D[off]).mean(); lB = math.log(K**(1/m)/9)
    best = 0
    for t in range(0, 400):
        rho = 3*r*2.0**(-t); n = (D < rho).sum(1)
        lam = np.log(n**(1/m))-2*math.log(rho)
        v = np.where((n >= 2) & (lam >= 1), n**(1/m)*lam, 0).mean()
        best = max(best, v)
        if n.max() == 1: break
    return best/(K**(1/m)*max(lB, l)), lB, l
def hier(K, branch, contraction):
    # random hierarchical clusters
    P = np.zeros((1, 2)); scale = 0.45
    while len(P) < K:
        b = branch if np.isscalar(branch) else rng.choice(branch)
        P = np.concatenate([P+scale*rng.uniform(-1, 1, (len(P), 2)) for _ in range(b)]); scale *= contraction
    return P[rng.permutation(len(P))[:K]]
K = 1500
for name, P in [('uniform', rng.uniform(-.7, .7, (K, 2))),
                ('one tiny cluster', 1e-30*rng.normal(size=(K, 2))),
                ('half in a tiny cluster', np.concatenate([rng.uniform(-.7, .7, (K//2, 2)), 1e-30*rng.normal(size=(K//2, 2))])),
                ('sqrt(K) points in a tiny cluster', np.concatenate([rng.uniform(-.7, .7, (K-40, 2)), 1e-60*rng.normal(size=(40, 2))])),
                ('hier 2, .5', hier(K, 2, .5)), ('hier 2, .1', hier(K, 2, .1)),
                ('hier 4, 1e-2', hier(K, 4, 1e-2)), ('hier 8, 1e-3', hier(K, 8, 1e-3)),
                ('nested halves', np.concatenate([10.0**(-2*i)*rng.uniform(-.5, .5, (max(2, K//2**(i+1)), 2)) for i in range(10)])),
                ('nested t^-1', np.concatenate([10.0**(-3*i)*rng.uniform(-.5, .5, (max(2, int(K/(i+1)**2/1.7)), 2)) for i in range(30)]))]:
    print('  %-34s ratio %.4f  (lambda_B %.2f, avg l %.2f)' % ((name,)+ratio(P)))

print('(4b) Lemma 6.1, critical nested clusters (ultrametric model): share eta_t = (t+1)^(-m/(m+1)) of all points within 2^-t, t < T')
print('     ratio s / avg l with s = max_t avg[eta_t^(1/m) (1+2t)], avg l = sum_t g(t), g(t) = eta_t^2 (nested); must stay bounded below as T grows')
for m in (2, 3, 5):
    row = []
    for T in (10, 100, 1000, 10**4, 10**5, 10**6):
        t = np.arange(T); eta = (t+1.0)**(-m/(m+1))
        row.append(max(eta*eta**(1/m)*(1+2*t))/np.sum(eta**2))
    print('   m=%d ' % m, ' '.join('%.4f' % v for v in row))

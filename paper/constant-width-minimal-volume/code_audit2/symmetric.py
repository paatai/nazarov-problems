"""Section 6 (evidence only, floating point): the comparison vector Q of Proposition 6.2; the gap bound (6.6); r(M_n) -> r_0; and two points of the report:
the classes of Theorem 1.5(b) (one block) and (c), and open problem (4)."""
import numpy as np
from math import lgamma, log, pi, sqrt, exp
from scipy.special import logsumexp, gammaln
rng = np.random.default_rng(5)
# ---------- Proposition 6.2: random P (nondecreasing in every block, |P-rev P| <= 2), random y in M_n, McShane extension A
def tilde(nu): l = nu//2; J = list(range(0 if nu % 2 else 1, l+1)); return l, J, [nu-l+j-1 for j in J], [l+1-j-1 for j in J]


worst = 0; mingain = 9; cnt = 0
for _ in range(40000):
    sizes = rng.integers(1, 7, rng.integers(1, 5)); P, y = [], []
    for nu in sizes: P.append(np.sort(rng.normal(size=nu)*rng.exponential()+rng.normal())); y.append(np.sort(rng.normal(size=nu)*rng.exponential()+rng.normal()*rng.exponential()))
    d = sqrt(sum(np.sum((p-p[::-1])**2) for p in P))
    if d > 0:
        f = 2/d*(1 if rng.random() < .5 else rng.random()); P = [p*f for p in P]
    v = np.concatenate(y); vp, vm = np.linalg.norm(np.maximum(v, 0)), np.linalg.norm(np.maximum(-v, 0)); q = vp**2+vm**2; t = (-sqrt(2)*vm+sqrt(2*vm**2+2*q))/q; t *= 1 if rng.random() < .7 else rng.random(); y = [z*t for z in y]    # on or inside the boundary of M_n
    v = np.concatenate(y); assert np.sum(np.maximum(v, 0)**2)+(np.linalg.norm(np.maximum(-v, 0))+sqrt(2))**2 <= 4+1e-9
    tot = 0; gy = gq = 0.
    for p, z in zip(P, y):
        l, J, up, lo = tilde(len(p)); a, s = (p[up]+p[lo])/2, (p[up]-p[lo])/2; al, si = (z[up]+z[lo])/2, (z[up]-z[lo])/2
        A = lambda x: min(aa+abs(x-ss) for aa, ss in zip(a, s)); Aa = np.array([A(x) for x in al]); Q = np.empty(len(p)); Q[up] = -Aa+si; Q[lo] = -Aa-si
        assert all(abs(A(ss)-aa) < 1e-9 for aa, ss in zip(a, s)); tot += np.sum((p+Q)**2)
        if len(p) > 1: assert np.all(np.diff(Q) > -1e-12); gy += np.sum(np.log(np.maximum(np.diff(z), 1e-300))); gq += np.sum(np.log(np.maximum(np.diff(Q), 1e-300)))
    worst = max(worst, tot); cnt += 1
    if gy > -500: mingain = min(mingain, gq-gy)
print('Proposition 6.2, %d random triples: max |P+Q|^2 = %.9f <= 4, min E(Q)-E(y) = %.2e (>= 0 up to rounding)' % (cnt, worst, mingain))
# ---------- (6.6): reciprocal gaps lambda_1..lambda_{n-1} concave with lambda_0 = lambda_n = 0; worst case of max gap * sqrt(n)/|X|, X centred
w = 0
for n in list(range(2, 40))+[100, 1000, 10000]:
    for k in range(200 if n < 100 else 20):
        i = np.arange(1, n); m = rng.integers(1, 4); lam = np.min([np.minimum(c*i, d*(n-i)) for c, d in zip(10**rng.uniform(-2, 2, m), 10**rng.uniform(-2, 2, m))]+[np.full(n-1, 10**rng.uniform(-1, 4))], axis=0)
        g = 1/lam; X = np.r_[0, np.cumsum(g)]; X -= X.mean(); w = max(w, g.max()*sqrt(n)/np.linalg.norm(X))
print('(6.6): largest value of max_i g_i sqrt(n)/|X| found: %.3f <= 4' % w)


# ---------- volumes of M_n: sum over the number j of positive coordinates
lk = lambda n: n/2*log(pi)-gammaln(n/2+1)
def logvolM(n, m=4001):
    b = np.linspace(0, 2-sqrt(2), m)[1:-1]; a = np.sqrt(4-(b+sqrt(2))**2); db = b[1]-b[0]; T = []                      # integral of a^{j-1} b^{n-j-1} = int b^{n-j-1} a(b)^j / j db
    for j in range(n+1):
        c = gammaln(n+1)-gammaln(j+1)-gammaln(n-j+1)-n*log(2)
        if j == 0: T.append(c+lk(n)+n*log(2-sqrt(2)))
        elif j == n: T.append(c+lk(n)+n*log(2)/2)
        else: T.append(c+lk(j)+lk(n-j)+log(n-j)+logsumexp((n-j-1)*np.log(b)+j*np.log(a))+log(db))
    return logsumexp(T)


print('r(M_n):', ', '.join('n = %d: %.5f' % (n, exp((logvolM(n)-lk(n))/n)) for n in (2, 3, 4, 10, 100, 1000, 4000)), '(r_0 = 0.890712)')
exact2 = pi/2+pi/4*(2-sqrt(2))**2+2*(pi/2-1); print('area of M_2: %.4f (exact %.4f); Reuleaux triangle of width 2: %.4f' % (exp(logvolM(2)), exact2, 2*(pi-sqrt(3))))


# ---------- U_n in R^n: isometry T: R^n -> H that commutes with the permutations of the first n coordinates; |U_n| = |M_{n+1}| E(1/length of the fibre)
def T(x): n = len(x); s = x.sum(); a = (1-1/sqrt(n+1))/n; return np.r_[x-a*s, (n*a-1)*s]
for n in (2, 5, 9): x = rng.normal(size=n); y = T(x); p = rng.permutation(n); assert abs(y.sum()) < 1e-12 and abs(np.linalg.norm(y)-np.linalg.norm(x)) < 1e-12 and np.allclose(T(x[p]), np.r_[y[:n][p], y[n]])


def sampleM(N, size):
    b = np.linspace(0, 2-sqrt(2), 2001)[1:-1]; a = np.sqrt(4-(b+sqrt(2))**2); L = np.empty(N+1); D = {}
    for j in range(N+1):
        c = gammaln(N+1)-gammaln(j+1)-gammaln(N-j+1)
        if j in (0, N): L[j] = c+lk(N)+N*log(2-sqrt(2) if j == 0 else sqrt(2))
        else: r = (N-j-1)*np.log(b)+j*np.log(a); D[j] = r; L[j] = c+lk(j)+lk(N-j)+log(N-j)+logsumexp(r)+log(b[1]-b[0])
    js = rng.choice(N+1, size, p=np.exp(L-logsumexp(L))); X = np.empty((size, N))
    for j in np.unique(js):
        i = np.where(js == j)[0]; k = len(i); G = np.abs(rng.normal(size=(k, N)))
        if 0 < j < N:
            r = D[j]; bb = rng.choice(b, k, p=np.exp(r-logsumexp(r)))+(rng.random(k)-.5)*(b[1]-b[0]); bb = np.clip(bb, 1e-12, 2-sqrt(2)-1e-12); aa = np.sqrt(4-(bb+sqrt(2))**2)*rng.random(k)**(1/j); G[:, :j] *= (aa/np.linalg.norm(G[:, :j], axis=1))[:, None]; G[:, j:] *= -(bb/np.linalg.norm(G[:, j:], axis=1))[:, None]
        else: G *= ((sqrt(2) if j == N else -(2-sqrt(2)))*rng.random(k)**(1/N)/np.linalg.norm(G, axis=1))[:, None]
        X[i] = G
    return X


def fibre(X):
    N = X.shape[1]; f = lambda t: np.sum((X+t[:, None])**2, 1)+2*sqrt(2)*np.linalg.norm(np.minimum(X+t[:, None], 0), axis=1)-2; e = []
    for sg in (1, -1):
        lo = np.zeros(len(X)); hi = np.full(len(X), 4/sqrt(N))
        for _ in range(45): m = (lo+hi)/2; ins = f(sg*m) <= 0; lo = np.where(ins, m, lo); hi = np.where(ins, hi, m)
        e.append(lo)
    return (e[0]+e[1])*sqrt(N)


for n in (1, 2, 3, 7, 30):                                                   # the orthonormal basis f_i = p_i+mu p_n of the short proof of (c)
    p = np.eye(n+1)-1/(n+1); f = p[:n]+(1+sqrt(n+1))/n*p[n]; assert np.allclose(f@f.T, np.eye(n)) and np.allclose(f.sum(1), 0)
c = 2-sqrt(2); Ia = (4*c-(8-2*sqrt(2))/3)/2; Ib = (6*sqrt(2)-2*sqrt(2)/3-2*sqrt(2)*(1+pi/2))/2                    # integrals of a and of b over A
M3 = (2*sqrt(2)+c**3)/8+3/8*4*pi*(Ia+Ib)/(4*pi/3); print('n = 2: |M_2| = %.6f, |U_2| = %.6f; n = 3: |M_3|/kappa_3 = %.6f, |U_3|/kappa_3 = 0.802970 (Theorem 1.2 of the paper on U_n)' % (exact2, 2*(pi-sqrt(3)), M3)); assert abs(M3-exp(logvolM(3)-lk(3))) < 1e-3
print('|U_n|/|M_n| (both can be placed so that all permutations of the coordinates of R^n preserve them):')
for n in (2, 3, 4, 5, 10, 20, 50, 100, 300):
    s = 1/np.maximum(fibre(sampleM(n+1, 60000 if n < 100 else 20000)), 1e-9); r = exp(logvolM(n+1)-logvolM(n)); print('  n = %3d: %.4f +- %.4f' % (n, r*s.mean(), r*s.std()/sqrt(len(s))), ' exact: %.4f' % (2*(pi-sqrt(3))/exact2) if n == 2 else ' exact: %.4f' % (.8029702551499*exp(lk(3)-logvolM(3))) if n == 3 else '', flush=True)

# ---------- open problem (4) for n = 2: h_t = h + t phi, phi odd, phi <= 0 on the open positive quadrant, supported in a compact part of it
th = np.linspace(0, 2*pi, 720001)[:-1]; c, s = np.cos(th), np.sin(th); tp = np.hypot(np.maximum(c, 0), np.maximum(s, 0)); tm = np.hypot(np.maximum(-c, 0), np.maximum(-s, 0)); h = np.where(tp >= tm, sqrt(2)*tp, 2-sqrt(2)*tm); assert np.allclose(h+np.roll(h, len(h)//2), 2)
u = c*s; bump = np.where((u > .1) & (c > 0), np.exp(-1/np.maximum(u-.1, 1e-9)), 0); bump /= bump.max(); phi = -bump+np.roll(bump, len(h)//2); dt = th[1]-th[0]
area = lambda h: np.sum(h*h-((np.roll(h, -1)-h)/dt)**2)*dt/2
for t in (0, .002, .004):
    H = h+t*phi; dd = (np.roll(H, -1)+np.roll(H, 1)-2*H)/dt**2+H; inside = (np.abs(phi) > 0); print('n = 2, t = %.3f: area %.6f, smallest radius of curvature where phi is not 0: %.3f, width 2: %s' % (t, area(H), dd[inside].min(), np.allclose(H+np.roll(H, len(h)//2), 2)))
print('first variation, formula: %.6f, numerically: %.6f' % ((sqrt(2)-(2-sqrt(2)))*np.sum(phi[(c > 0) & (s > 0)])*dt, (area(h+1e-4*phi)-area(h-1e-4*phi))/2e-4))

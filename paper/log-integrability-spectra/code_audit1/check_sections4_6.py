# Lemmas 4.1, 5.1, 5.2, identity (5.2), Theorem 5 on small examples, Lemma 6.3 constants: numerical sanity checks.
import numpy as np, itertools, math
rng = np.random.default_rng(3)

# Lemma 4.1: int |P|^{-beta} <= 3 (sum|A|^2)^{-beta/2}, beta = 1/(2(n-1)); include (1+z)^{n-1}, near-circle zeros
worst = 0
th = (np.arange(400000)+0.5)/400000*2*np.pi; z = np.exp(1j*th)
for n in (2, 3, 4, 6, 9):
    be = 1/(2*(n-1))
    cands = []
    c = np.array([1.0+0j])
    for _ in range(n-1): c = np.convolve(c, [1, 1])
    cands.append(c)
    for _ in range(12):
        roots = np.exp(1j*rng.uniform(0, 2*np.pi, n-1))*np.exp(rng.normal(0, .3, n-1)*(rng.random() < .7))
        cands.append(np.poly(roots)[::-1])
    for c in cands:
        P = np.polyval(c[::-1], z)
        v = np.mean(np.abs(P)**(-be))*np.sqrt(np.sum(np.abs(c)**2))**be
        worst = max(worst, v)
print("Lemma 4.1: max of normalized negative moment = %.3f (<= 3)" % worst)

# Lemma 5.1, one variable: ||D_n||_{q'} <= q n^{1/q}
for n in (3, 7, 31):
    for q in (2.5, 4.5, 8):
        qp = q/(q-1)
        D = np.abs(np.sin(n*th/2)/np.sin(th/2))
        assert np.mean(D**qp)**(1/qp) <= q*n**(1/q), (n, q)
print("Lemma 5.1: Dirichlet kernel bound ok")

# Lemma 5.2: the graph of x^2 over F_{n^l}, l = 1, 2, 3 (n = 3, 5, 7): Sidon property in Z^r, sizes, greedy maximal subset
def field(n, l):
    # irreducible monic polynomial of degree l by brute force
    if l == 1:
        return lambda a, b: ((a[0]*b[0]) % n,)
    for low in itertools.product(range(n), repeat=l):
        ok = True
        # no roots suffices for l <= 3
        for x in range(n):
            if (x**l + sum(low[i]*x**i for i in range(l))) % n == 0: ok = False; break
        if ok: break
    def mul(a, b):
        t = [0]*(2*l-1)
        for i, u in enumerate(a):
            for j, v in enumerate(b): t[i+j] = (t[i+j]+u*v) % n
        for d in range(2*l-2, l-1, -1):
            c = t[d]; t[d] = 0
            for i in range(l): t[d-l+i] = (t[d-l+i]-c*low[i]) % n
        return tuple(t[:l])
    return mul
for n, l in ((3, 1), (3, 2), (3, 3), (5, 1), (5, 2), (7, 1), (7, 2)):
    mul = field(n, l)
    G = [x+mul(x, x) for x in itertools.product(range(n), repeat=l)]
    assert len(set(G)) == n**l
    sums = {}
    for a, b in itertools.combinations_with_replacement(G, 2):
        k = tuple(u+v for u, v in zip(a, b))
        assert k not in sums; sums[k] = 1
    r = 2*l
    for kap in (0.05, 0.3):
        F = []
        for a in G:
            if all(sum(u != v for u, v in zip(a, b)) >= kap*r for b in F): F.append(a)
        assert len(F) >= n**(r/2)*(2*n**kap)**(-r)
print("Lemma 5.2: Sidon property in Z^r and size bound ok")

# Theorem 5 on small random codes: P(|f|<=eps) <= 8 lambda_4^4 eps^gamma, with lambda_4^4 replaced by the lower bound ||f||_4^4
viol = 0; mxr = 0
for n, r in ((2, 6), (3, 4), (3, 6), (5, 4)):
    allp = list(itertools.product(range(n), repeat=r)); rng.shuffle(allp)
    kap = 0.5
    F = []
    for a in allp:
        if all(sum(u != v for u, v in zip(a, b)) >= kap*r for b in F): F.append(tuple(int(t) for t in a))
        if len(F) >= 12: break
    gam = kap/(4*(n-1)*math.log(3))
    Z = np.exp(2j*np.pi*rng.random((120000, r)))
    mon = np.stack([np.prod(Z**np.array(m), axis=1) for m in F], axis=1)
    for _ in range(6):
        c = rng.normal(size=len(F))+1j*rng.normal(size=len(F)); c /= np.linalg.norm(c)
        a = np.abs(mon@c)
        for e in (1, .3, .1, .03, .01):
            q = np.mean(a <= e)/(8*np.mean(a**4)*e**gam)
            mxr = max(mxr, q)
print("Theorem 5: max of P/(8||f||_4^4 eps^gamma) on examples = %.3f (<= 1)" % mxr)

# J_0 bound used in Lemma 6.3
from scipy.special import j0
t = np.concatenate([np.linspace(1e-4, 40, 400000), np.linspace(40, 4000, 200000)])
print("min (1-|J_0|)/min(1,t^2) = %.4f (> 0)" % np.min((1-np.abs(j0(t)))/np.minimum(1, t*t)))

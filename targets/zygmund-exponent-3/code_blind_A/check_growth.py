# Curated by Paata Ivanisvili
# Blind reconstruction A, test 2: the construction in the proof of Claim 1, the iteration in Claim 2, the chain in Claim 3
# for sets with many scales, and a numerical illustration of Claim 1 for a lacunary spectrum. Evidence only.
# A set is a list of components (start, length) in cyclic order (floats); None is the circle.
import numpy as np, random
from scipy.linalg import eigh
rnd = random.Random(11)

def gaps(C): k = len(C); return [((C[(i+1) % k][0]-C[i][0]-C[i][1]) % 1) if k > 1 else 1-C[0][1] for i in range(k)]
def meas(C): return 1.0 if C is None else sum(l for _, l in C)

def closure(C, th, order=None, stop=None):
    """fills thin gaps one at a time (random order); stop(measure) ends early. Returns (set, finished)"""
    while C is not None:
        g = gaps(C); k = len(C)
        thin = [i for i in range(k) if g[i] <= th*(C[i][1]+C[(i+1) % k][1])]
        if not thin: return C, True
        if k == 1: return None, True
        fill = set(thin); rnd.shuffle(thin)
        m = meas(C)
        for i in thin:      # gaps that are thin stay thin when others are filled, since the components only grow
            if stop and m >= stop: fill.discard(i)
            else: m += g[i]
        if len(fill) == k: return None, True
        s = next(i for i in range(k) if (i-1) % k not in fill)   # start of a new component
        D = []; i = s
        while True:
            a, l = C[i]
            while i in fill: l += g[i]; i = (i+1) % k; l += C[i][1]
            D.append((a % 1, l)); i = (i+1) % k
            if i == s: break
        C = D
        if stop and meas(C) >= stop: return C, not [1 for i in range(len(C)) if gaps(C)[i] <= th*(C[i][1]+C[(i+1) % len(C)][1])]
    return None, True

def grow(G, th):
    """Claim 1: returns G1 and checks all conditions used in the proof"""
    M = meas(G); L = sorted({l for _, l in G}, reverse=True)
    t = next(x for x in L if sum(l for _, l in G if l >= x) >= M/2)
    de = t/8; G1 = []; J = []
    for a, l in G:
        if l <= t:
            e = th*l/2; m = min(l, de-e); G1.append(((a-e) % 1, l+2*e))
            J += [((a-e) % 1, e+m), ((a+l-m) % 1, m+e)]
            assert m+e <= de*(1+1e-12) and m >= (m+e)/2-1e-15
        else: G1.append((a, l))
    Gp = sum(max(0, l-4*de) for _, l in G)          # measure of {x: x+[0,4 delta] in G}
    assert Gp >= M/4-1e-12 and meas(G1) >= (1+th/2)*M-1e-12
    assert min(gaps(G1)) > 0 and len(G1) == len(G)
    ev = []                                           # multiplicity of the arcs J
    for a, l in J: ev += [(a, 1), (a+l, -1)] if a+l <= 1 else [(a, 1), (1.0, -1), (0.0, 1), (a+l-1, -1)]
    ev.sort(key=lambda z: (z[0], z[1])); c = best = 0
    for x, s in ev: c += s; best = max(best, c)
    assert best <= 2
    return G1, Gp/M

def normalize(L, g):
    S = sum(L)+sum(g); a = rnd.random(); C = []
    for l, h in zip(L, g): C.append((a % 1, l/S)); a += (l+h)/S
    return C

def random_thick(th):
    k = rnd.choice((1, 2, 3, 10, 50, 200)); L = [10**rnd.uniform(-rnd.uniform(0, 5), 0) for _ in range(k)]
    g = [th*(L[i]+L[(i+1) % k])*(1+1e-9+rnd.random()**4*rnd.choice((.1, 1, 30))) for i in range(k)]
    return normalize(L, g)

def cantor(th, depth, L=.2):
    """each interval is split into two halves with a thin gap in the middle (relative length just below th/(1+th))"""
    I = [(0.1, L)]
    for _ in range(depth):
        I = [y for a, l in I for q in [th/(1+th)*rnd.uniform(.6, .999)*l] for y in ((a, (l-q)/2), (a+(l+q)/2, (l-q)/2))]
    return I

print('Curated by Paata Ivanisvili')
for th in (1/16, 1/64, 1/1000):
    r = [grow(random_thick(th), th)[1] for _ in range(3000)]
    print('Claim 1, theta = %.4f: %d thick sets, all conditions hold; min |G\'|/|G| = %.3f (needed 0.25)' % (th, len(r), min(r)))

for th in (1/16, 1/40):
    steps = []; worst = 0
    for _ in range(300):
        F = cantor(th, rnd.choice((3, 6, 9)), rnd.choice((.01, .1, .5))) if rnd.random() < .5 else random_thick(rnd.choice((th/50, th)))
        mu = meas(F); H = F; s = 0; k = 0
        while True:
            s += mu/meas(H); G, _ = closure(H, th)
            if G is None: break
            s += mu/meas(G); H, _ = grow(G, th); assert meas(H) >= (1+th/16)*meas(G); k += 1
        assert s <= 2*(1+16/th); steps.append(k); worst = max(worst, s*th)
    print('Claim 2, theta = %.4f: %d iterations up to the circle, at most %d steps; max of theta*(sum of |F|/|H_k|+|F|/|G_k|) = %.1f' % (th, len(steps), max(steps), worst))

for eps in (1, 1/2, 1/4):
    th = min(1/16, eps/8); mx = 0; worst = 0
    for _ in range(40):
        F = cantor(th, 12); T, _ = closure(F, th); H = [F]
        while True:
            K, fin = closure(H[-1], th, stop=(1+eps/2)*meas(H[-1]))
            assert meas(K)-meas(H[-1]) <= eps*meas(H[-1])
            if fin or K is None: break
            assert meas(K) >= (1+eps/2)*meas(H[-1])-1e-12; H.append(K)
        s = sum(meas(F)/meas(h) for h in H); mx = max(mx, len(H)); worst = max(worst, s*eps/3)
        assert abs(meas(K)-meas(T)) < 1e-9
    print('Claim 3, eps = %.2f, theta = %.4f: Cantor-type sets with 4096 components, up to %d steps; max of (eps/3)*sum |F|/|H_j| = %.3f <= 1' % (eps, th, mx, worst))

def gram(C, lam):
    d = lam[:, None]-lam[None]; M = np.zeros(d.shape, complex)
    for a, l in C:
        with np.errstate(divide='ignore', invalid='ignore'):
            v = np.exp(2j*np.pi*d*a)*(np.exp(2j*np.pi*d*l)-1)/(2j*np.pi*d)
        M += np.where(d == 0, l, v)
    return M

lam = 3.0**np.arange(13)     # R(Lambda) = 1
for th in (1/16,):
    res = []
    for _ in range(60):
        G = random_thick(th)
        if meas(G) < .05: continue
        G1, _ = grow(G, th); A = gram(G, lam); B = gram(G1, lam)
        res.append((meas(G), np.log(eigh(B, A, eigvals_only=True)[-1]), np.log(eigh(np.eye(len(lam)), A, eigvals_only=True)[-1])))
    print('Claim 1 for Lambda = {3^k: k < 13} (R = 1), %d sets G: max of |G|*log(best constant from G to G1) = %.3f; max of |G|*log C(G,Lambda) = %.3f' % (len(res), max(m*x for m, x, _ in res), max(m*y for m, _, y in res)))

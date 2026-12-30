# Curated by Paata Ivanisvili
# Attempts to refute Cor. 2.2(b), Lemma 2.3, Lemma 3.3 and Lemma 4.1 (h = 1; double-double not needed for n <= 6).
import numpy as np
rng = np.random.default_rng(3)
def lam(n, sym):
    g = rng.uniform(.02, 1, n-1)**rng.choice([.2, 1, 3]); g[rng.integers(n-1)] = 1
    if sym: g = (g+g[::-1])/2; g /= g.max()
    l = np.r_[0, np.cumsum(g)]; return l-(l[-1]/2 if sym else rng.uniform(0, 3))
def coef(l, zeros):                                  # sum vanishing at n-1 points
    A = np.exp(1j*np.outer(zeros, l)); return np.linalg.svd(A)[2][-1].conj()
val = lambda c, l, z: np.exp(1j*np.multiply.outer(z, l)) @ c
dlog = lambda c, l, z: (np.exp(1j*np.multiply.outer(z, l)) @ (1j*l*c))/val(c, l, z)
def count(c, l, al, be, Y=60, N=60001):              # zeros in the strip by (2.2), truncated at |y| <= Y
    y = np.linspace(-Y, Y, N); V = []
    for x in (al, be):
        E = np.exp(1j*np.outer(x+1j*y, l)-np.max(-np.outer(y, l), axis=1)[:, None]) @ c; a = np.unwrap(np.angle(E)); V.append(a[-1]-a[0])
    return ((l[-1]-l[0])*(be-al)+V[1]-V[0])/(2*np.pi)
bad = dict(zeros=0, l23=0, sign=0, l41=0); tot = dict(bad); worst = 9
for it in range(1500):
    n = rng.integers(2, 7); sym = rng.random() < .5; l = lam(n, sym)
    if it < 150:                                     # n-1 complex zeros in a strip of width < pi
        w = rng.uniform(.5, .97)*np.pi; z = rng.uniform(0, w, n-1)+1j*rng.normal(size=n-1); c = coef(l, z); N = count(c, l, -1e-3, w+1e-3)
        tot["zeros"] += 1; bad["zeros"] += abs(N-(n-1)) > .2 or (np.linalg.svd(np.exp(1j*np.outer(z, l)))[1][-1] < 1e-9)
        r = dlog(c, l, w+2e-3+1j*np.linspace(-15, 15, 3001)).real; tot["l23"] += 1; bad["l23"] += r.min() < -1e-6
    L = (3.10 if sym else 2.19); a, b = 0, L
    T = np.sort(rng.uniform(a, b, n-2))**1.0; xs, x = np.sort(rng.uniform(a, b, 2)); s = rng.uniform(a, b)
    if min(abs(np.subtract.outer(np.r_[T, xs, x, s], np.r_[T, xs, x, s]))[np.triu_indices(n+1, 1)]) < 2e-2: continue
    f = lambda s: (lambda c: np.log(abs(val(c, l, x)/val(c, l, xs))))(coef(l, np.r_[T, s])); d = (f(s+1e-5)-f(s-1e-5))/2e-5
    want = -1 if xs < s < x else 1; tot["sign"] += 1; bad["sign"] += d*want <= 0; worst = min(worst, d*want*abs((s-x)*(s-xs)/(x-xs)))
    t = np.sort(rng.uniform(a, b*.95, n)); X = rng.uniform(t[-1]+.01, b); D = np.sort(rng.uniform(0, 1, n))*rng.uniform(0, 1); t2 = t-D
    if t2[0] < a or np.diff(t2).min() < 1e-2 or np.diff(t).min() < 1e-2: continue
    for j in range(n):
        q = coef(l, np.delete(t, j)); q2 = coef(l, np.delete(t2, j)); A = abs(val(q, l, X)/val(q, l, t[j])); B = abs(val(q2, l, X-D[j])/val(q2, l, t2[j]))
        tot["l41"] += 1; bad["l41"] += A > B*(1+1e-7)
print("violations", {k: int(v) for k, v in bad.items()}, "of", tot, "| min of normalized |derivative| %.4f" % worst)

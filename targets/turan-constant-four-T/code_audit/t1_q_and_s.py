# Curated by Paata Ivanisvili
"""Own tests (50 digits, no proof).  (1) Theorem Q for m = 1..6: smallest |I(X)| over m+1 points in a disc of radius R = c m/sigma (I = normalised determinant; I = 0 iff some p != 0 vanishes on X), and the smallest c
for which a zero of I was found.  (2) (3.2) of Lemma 3.5, Theorem S (ii), and theta(r) of Lemma 3.4 for spreads S = c m."""
import mpmath as mp, numpy as np, time
mp.mp.dps = 50; rng = np.random.default_rng(3)
def dd(nu, X):                                                                                   # Harish-Chandra-Itzykson-Zuber integral: prod j! det(e^{nu_j x_k}) / (Vandermonde(nu) Vandermonde(x))
    n = len(nu); A = mp.matrix(n, n)
    for i in range(n):
        for j in range(n): A[i, j] = mp.exp(nu[i]*X[j])
    v = mp.mpf(1)
    for i in range(n):
        for j in range(i): v *= (nu[i]-nu[j])*(X[i]-X[j])
    return mp.det(A)*mp.fprod(mp.factorial(j) for j in range(n))/v
print("Theorem Q: smallest |I(X)| in 250 random/adapted pairs (nu, X), |nu| <= 1, |X| <= c m")
for m in range(1, 7):
    out = []
    for c in (.05, .1, .2, .3, .45):
        lo = mp.mpf(99)
        for tr in range(50):
            k = tr % 3; nu = np.exp(1j*rng.uniform(0, 6.283, m+1))*(1 if k else rng.random(m+1)**.5) if k < 2 else np.where(np.arange(m+1) % 2, 1., -1.)*(1-1e-3*np.arange(m+1)); X = c*m*np.exp(1j*(rng.uniform(0, 6.283, m+1) if tr % 2 else 2*np.pi*(np.arange(m+1)+rng.random())/(m+1)))*(1-1e-3*np.arange(m+1))
            lo = min(lo, abs(dd([mp.mpc(z) for z in nu+1e-4*rng.normal(size=m+1)], [mp.mpc(z) for z in X])))
        out.append("c=%.2f: %.3f"%(c, float(lo)))
    print("  m=%d  "%m+"  ".join(out), flush=True)
def coef(L, t):
    m = len(t); A = mp.matrix(m, m); b = mp.matrix(m, 1)
    for i in range(m):
        for j in range(m): A[i, j] = mp.expj(L[j]*t[i])
        b[i] = -mp.expj(L[m]*t[i])
    return list(mp.lu_solve(A, b))+[mp.mpf(1)]
res = {}
def note(k, v): res[k] = min(res.get(k, 9e9), v)
t0 = time.time()
while time.time()-t0 < 90:
    m = int(rng.integers(1, 6)); c = rng.choice([.01, .1, 1., 2.]); S = c*m; l = np.r_[0, S, S*(rng.random(m-1) if rng.random() < .5 else rng.choice([.01, .99], m-1)+1e-3*rng.random(m-1))]; L = [mp.mpf(float(v)) for v in l]
    t = np.clip(rng.random(m) if rng.random() < .5 else rng.random()+.02*rng.normal(size=m), 1e-3, 1); t = [mp.mpf(float(v))-mp.mpf(k)*mp.mpf("1e-6") for k, v in enumerate(t)]; cc = coef(L, t); q = lambda x: abs(sum(a*mp.expj(b*x) for a, b in zip(cc, L)))
    ph = lambda r: abs(sum(mp.expj(x*r)/mp.fprod(x-y for y in L if y != x) for x in L))*mp.factorial(m)/r**m
    for y in rng.random(6):
        y = mp.mpf(float(y)); pr = sum(mp.log(abs(y-s)) for s in t); note(("S(ii)", c), float(mp.log(q(y)/q(mp.mpf(0)))-pr))
        xs = mp.mpf(float(rng.uniform(0, .95))); k0 = sum(1 for s in t if s < xs); base = float(mp.log(q(y)/q(xs))-pr+m*mp.log(1-xs)-mp.log(ph(1-y)/ph(1-xs))); note(("(3.2)", c), base+4*k0/float(1-xs)); note(("(3.2) without the k_0 term, per zero", c), base/m)
    r = mp.mpf(float(rng.uniform(.1, 1))); h = mp.mpf("1e-10"); mean = sum(L)/(m+1); V = sum((x-mean)**2 for x in L); th = -(mp.log(ph(r+h))-mp.log(ph(r-h)))/(2*h)/(r*V/((m+1)*(m+2)))-1; res[("|theta(r)|", c)] = max(res.get(("|theta(r)|", c), 0), abs(float(th)))
for k, v in sorted(res.items()): print("  %-40s S/m = %4.2f: %s %.5f"%(k[0], k[1], "largest" if "theta" in k[0] else "smallest", v))

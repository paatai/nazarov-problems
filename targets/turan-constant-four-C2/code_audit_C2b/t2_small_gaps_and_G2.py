# Curated by Paata Ivanisvili
"""Own tests (no proof): Lemma C2 (|phi^Lambda| decreasing), Lemma C3 (|q(x)| >= |q(0)| prod|x-t_k|), Theorem C with sets E near the zeros, (G.2) and the density k_r.  50 digits for the small-gap part."""
import numpy as np, mpmath as mp, time
from t1_canonical_and_B import nodes, randE
mp.mp.dps = 50; rng = np.random.default_rng(8); mi = {}
def lst(m, h): g = rng.uniform(0, h, m); g[rng.integers(m)] = h; g = np.where(rng.random(m) < .3, h, g) if rng.random() < .5 else g; return [mp.mpf(0)]+[mp.mpf(float(x)) for x in np.cumsum(g)+1e-9*np.arange(1, m+1)*(rng.random() < .5)]
def coef(L, t):
    m = len(t); A = mp.matrix(m, m); b = mp.matrix(m, 1)
    for i in range(m):
        for j in range(m): A[i, j] = mp.expj(L[j]*t[i])
        b[i] = -mp.expj(L[m]*t[i])
    return list(mp.lu_solve(A, b))+[mp.mpf(1)]
t0 = time.time(); n = 0
while time.time()-t0 < 75:
    m = int(rng.integers(1, 7)); h = [.65, .65, 1.39, 3., 4.5, 6.][n % 6]; L = lst(m, h); L = [mp.mpf(j)*mp.mpf(h)+mp.mpf(float(rng.uniform(0, 1e-6))) for j in range(m+1)] if rng.random() < .3 else L; n += 1
    if len(set(L)) <= m: continue
    t = [mp.mpf(float(x)) for x in (np.sort(rng.random(m)) if rng.random() < .6 else np.clip(rng.random()+rng.normal(size=m)*.02, .001, .999))]; t = [x+mp.mpf(k)*mp.mpf("1e-7") for k, x in enumerate(t)]; c = coef(L, t); q = lambda x: abs(sum(cc*mp.expj(l*x) for cc, l in zip(c, L))); q0 = q(mp.mpf(0))
    xs = [mp.mpf(float(x)) for x in np.r_[rng.random(12), 1e-3, .9995]]; v = min(float(mp.log(q(x)/q0)-sum(mp.log(abs(x-s)) for s in t)) for x in xs if min(abs(x-s) for s in t) > 1e-6); mi[("C3", h)] = min(mi.get(("C3", h), 9), v)
    ph = lambda r: abs(sum(mp.expj(l*r)/mp.fprod(l-k for k in L if k != l) for l in L)*mp.factorial(m)/r**m); r = np.sort(rng.uniform(.02, 1, 8)); w = [float(ph(mp.mpf(float(x)))) for x in r]; mi[("C2", h)] = min(mi.get(("C2", h), 9), min(np.log(w[i]/w[i+1]) for i in range(7)))
    if rng.random() < .4:      # Theorem C: E = random set or neighbourhoods of the zeros; the singular part sum log|x-t_k| is integrated with 4000 nodes, the smooth rest with 24
        d = rng.uniform(.03, .8); E = randE(rng.integers(1, 4), d) if rng.random() < .5 else None
        if E is None:
            s = np.array([float(x) for x in t]); a, b = np.maximum(0, s-d/2/m), np.minimum(1, s+d/2/m); E = [[a[0], b[0]]]
            for p, z in zip(a[1:], b[1:]):
                if p <= E[-1][1]: E[-1][1] = max(z, E[-1][1])
                else: E.append([p, z])
        x, wt, e = nodes(E, 24); X, W, _ = nodes(E, 4000); ts = np.array([float(v) for v in t]); smooth = sum(float(mp.log(q(mp.mpf(float(y))))-sum(mp.log(abs(mp.mpf(float(y))-v)) for v in t))*u for y, u in zip(x, wt)); D = float(mp.log(q0))-smooth-sum((W*np.log(np.abs(X-v))).sum() for v in ts); mi[("m log(4/|E|)-D_E", h)] = min(mi.get(("m log(4/|E|)-D_E", h), 9), (m*np.log(2/e)-D)/m)
print(n, "lists"); [print("  %-18s largest gap %.2f: smallest value %.5f"%(k[0], k[1], v)) for k, v in sorted(mi.items())]
# (G.2)
wr = 9
for _ in range(300):
    m = rng.integers(1, 12); S = 10**rng.uniform(-.5, 2); lam = np.r_[-S/2, S/2, rng.uniform(-S/2, S/2, m-1)]; c = rng.normal(size=m+1)+1j*rng.normal(size=m+1); x0 = rng.random(); r = 10**rng.uniform(-2.5, -.5)
    u = np.linspace(-1, 1, 400001)[1::2]; y = np.sign(u)*np.expm1(np.abs(u)*12)*r/50; dy = 12*np.exp(np.abs(u)*12)*r/50*(u[1]-u[0]); k = np.log(np.abs((np.abs(y)+r)/(np.abs(y)-r))+1e-300)/(np.pi**2*np.abs(y)); lp = np.zeros(len(y))
    for s in range(0, len(y), 50000): lp[s:s+50000] = np.log(np.abs(np.exp(1j*np.outer(x0+y[s:s+50000], lam)) @ c)+1e-300)
    wr = min(wr, (lp*k*dy).sum()+S*r/np.pi+(1-(k*dy).sum())*np.log(np.abs(c).sum())-np.log(abs((np.exp(1j*lam*x0) @ c))))
print("(G.2): smallest value of right side - left side %.5f ; mass of k_r %.5f"%(wr, (k*dy).sum()))

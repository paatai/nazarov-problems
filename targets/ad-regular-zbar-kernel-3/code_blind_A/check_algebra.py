# Curated by Paata Ivanisvili
# Numerical checks (evidence only) for blind_reconstruction_A.md.
# (1) Line: the tilted mean of u, E[u e^{tC}]/E[e^{tC}] for C = -pi i D e^{-ia} m, u = -pi i D e^{-3ia} m, m uniform on [-1,1],
#     equals gamma(t) with t gamma(t) = e^{-2ia}(s cot s - 1), s = pi D e^{-ia} t.
# (2) Identity (8) for the tilted cumulants g_k on a random finite probability space with a random partition into "children".
# (3) The formula for S_K and the inequality S_K >= S_k when the angle between shortest and longest side is <= arctan(1/4).
import numpy as np
rng = np.random.default_rng(5)

# (1)
err1 = 0.0
xs, ws = np.polynomial.legendre.leggauss(80)
for _ in range(200):
    D = 0.2 + 2*rng.random(); al = 2*np.pi*rng.random(); t = (rng.normal()+1j*rng.normal())*0.3/D
    C = -1j*np.pi*D*np.exp(-1j*al)*xs; u = -1j*np.pi*D*np.exp(-3j*al)*xs
    lhs = np.sum(ws*u*np.exp(t*C))/np.sum(ws*np.exp(t*C))
    s = np.pi*D*np.exp(-1j*al)*t
    rhs = np.exp(-2j*al)*(s/np.tan(s)-1)/t
    err1 = max(err1, abs(lhs-rhs)/max(1, abs(rhs)))
print("(1) line, max relative error of gamma(t): %.2e" % err1)

# (2) power series arithmetic, order Kmax
Kmax = 6
def ser_mul(a, b): 
    n = len(a); r = np.zeros(n, complex)
    for i in range(n): r[i:] += a[i]*b[:n-i]
    return r
def cum(u, C, p):
    # returns F, c, coefficients a_n (n>=0), g_k (k>=1, stored at index k) with normalization by factorials
    F = np.sum(p*u); c = np.sum(p*C); w = C-c; v = u-F
    fact = 1.0; a = np.zeros(Kmax+1, complex); b = np.zeros(Kmax+1, complex); pw = np.ones_like(C)
    for n in range(Kmax+1):
        if n > 0: pw = pw*w; fact *= n
        a[n] = np.sum(p*pw)/fact; b[n] = np.sum(p*v*pw)/fact
    g = np.zeros(Kmax+1, complex)
    for n in range(1, Kmax+1):
        g[n] = b[n]-sum(g[k]*a[n-k] for k in range(1, n))   # a_0 = 1
    return F, c, a, g
err2 = 0.0
for _ in range(300):
    n = int(rng.integers(6, 40)); u = rng.normal(size=n)+1j*rng.normal(size=n); C = rng.normal(size=n)+1j*rng.normal(size=n)
    p = rng.random(n); p /= p.sum()
    nc = int(rng.integers(2, 5)); lab = rng.integers(0, nc, size=n)
    if len(np.unique(lab)) < nc: continue
    FQ, cQ, aQ, gQ = cum(u, C, p)
    W = np.array([p[lab == j].sum() for j in range(nc)])
    ch = [cum(u[lab == j], C[lab == j], p[lab == j]/W[j]) for j in range(nc)]
    # alpha_j(Q') = E_{Q'}[(C-c_Q)^j]/j!
    al = np.zeros((nc, Kmax+1), complex)
    for j in range(nc):
        fact = 1.0; pw = np.ones((lab == j).sum(), complex); q = p[lab == j]/W[j]; w = C[lab == j]-cQ
        for k in range(Kmax+1):
            if k > 0: pw = pw*w; fact *= k
            al[j, k] = np.sum(q*pw)/fact
    dg = np.array([c[3]-gQ for c in ch]); dF = np.array([c[0]-FQ for c in ch]); d = al-aQ[None, :]
    assert np.max(np.abs(W@al-aQ)) < 1e-9*(1+np.max(np.abs(aQ)))
    for k in range(1, Kmax+1):
        lhs = W@dg[:, k]
        rhs = -sum(W@(d[:, j]*dg[:, k-j])+aQ[j]*(W@dg[:, k-j]) for j in range(1, k))-W@(d[:, k]*dF)
        err2 = max(err2, abs(lhs-rhs)/(1+np.max(np.abs(gQ[1:k+1]))*np.max(np.abs(al))))
print("(2) drift identity (8), max relative error for k <= %d: %.2e" % (Kmax, err2))

# (3)
K = lambda z: np.conj(z)/z**2; kk = lambda z: 1/z
def S(kap, x, y, w):
    a, b, f = x-y, y-w, w-x
    return (abs(kap(a))**2+abs(kap(b))**2+abs(kap(f))**2-abs(kap(a)+kap(b)+kap(f))**2)
worst = np.inf; m = 0
for _ in range(400000):
    x, y, w = rng.normal(size=3)+1j*rng.normal(size=3)
    pts = [x, y, w]; sides = [(abs(pts[i]-pts[j]), pts[i]-pts[j]) for i, j in ((0, 1), (1, 2), (2, 0))]
    sides.sort(key=lambda s: s[0]); v1, v2 = sides[0][1], sides[2][1]
    ang = abs(np.angle(v1/v2)); ang = min(ang, np.pi-ang)
    if ang <= np.arctan(0.25):
        L = sides[2][0]; worst = min(worst, (S(K, x, y, w)-S(kk, x, y, w))*L**2); m += 1
print("(3) flat triples tested: %d; min of (S_K-S_k)*L^2: %.3e (must be >= 0)" % (m, worst))

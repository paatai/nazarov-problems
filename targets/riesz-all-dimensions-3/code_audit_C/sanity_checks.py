# Curated by Paata Ivanisvili
# Hostile audit of constructor_C.md: numerical tests of the formulas used in the proofs (floating point, not part of any proof).
import numpy as np
from scipy.integrate import quad
from scipy.special import loggamma, gammaln
rng = np.random.default_rng(5)

# --- Test 1: (4.1),(4.2): pair terms computed from K, X_p directly versus the (u,c) formulas
bad = 0
for _ in range(20000):
    d = rng.integers(2, 12); s = rng.uniform(1.05, 9.9); kap = rng.uniform(0.1, 9)
    x = rng.normal(size=d)*np.exp(rng.normal()); y = rng.normal(size=d)*np.exp(rng.normal())
    if rng.random() < .3: y = x*np.exp(rng.normal()*0.1) + 1e-2*rng.normal(size=d)
    X = lambda v: v*np.linalg.norm(v)**(-kap)
    K = (x - y)*np.linalg.norm(x - y)**(-s - 1)
    lhs = K @ (X(x) - X(y))
    lam = (s - 1)/2; h = kap/2
    nx, ny = np.linalg.norm(x), np.linalg.norm(y); u = np.log(nx/ny); c = x @ y/nx/ny
    D2 = 2*np.cosh(u) - 2*c
    P = D2**(-lam); Pu = -2*lam*np.sinh(u)*D2**(-lam - 1)
    q = np.cosh(h*u)*P + np.sinh(h*u)*Pu/lam
    rhs = (nx*ny)**(-h - lam)*q
    scale = (nx*ny)**(-h - lam)*(np.cosh(h*u)*P)
    if abs(lhs - rhs) > 1e-7*scale: bad += 1
print("Test 1 (pair terms): discrepancies", bad, "of 20000")

# --- Test 2: (4.3): multiplier r_l(tau) versus quadrature
def Pl(lam, l, u): return np.exp(gammaln(lam + l) - gammaln(lam) - gammaln(l + 1) + l*np.log(2) - (lam + l)*np.log(2*np.cosh(u)))
mx = 0
for _ in range(200):
    lam = rng.uniform(1.2, 8); h = rng.uniform(0.1, min(3.9, lam - 0.1)); l = rng.integers(0, 6); tau = rng.uniform(0, 6)
    N = lam + l; g = lam - h
    f = lambda u: (np.cosh(h*u)*Pl(lam, l, u) - np.sinh(h*u)*(lam + l)*np.tanh(u)*Pl(lam, l, u)/lam)*np.cos(tau*u)
    num = 2*quad(f, 0, 60/min(1, g) if g < .5 else 80, limit=800)[0]
    Ph = 2*quad(lambda u: Pl(lam, l, u)*np.cos(tau*u), 0, 60, limit=800)[0]
    r = ((g - 1j*tau)*np.exp(loggamma((N + h + 1j*tau)/2) + loggamma((N - h - 1j*tau)/2) - 2*loggamma((N + 1j*tau)/2).real)).real/lam
    mx = max(mx, abs(num - r*Ph)/Pl(lam, l, 0))
print("Test 2 (multipliers (4.3)): max error %.2e" % mx)

# --- Test 3: Theorem 1(i): minimum of r_l(tau) on a grid for kappa<=4 against positivity; kappa=4 against 1-4/(s-1)
worst = 9
for s in [1.3, 2, 2.7, 3.5, 5, 5.2, 7, 12, 40]:
    for kap in [0.05, 0.5, 1, 1.9, 2.6, 3.3, 3.9, 4.0]:
        if kap >= s - 1: continue
        lam = (s - 1)/2; h = kap/2; g = lam - h
        l = np.concatenate([np.arange(0, 60), np.unique(np.round(np.logspace(1.8, 5, 60)))])[:, None]
        tau = np.concatenate([np.linspace(0, 30, 400), np.logspace(1.5, 6, 200)])[None, :]
        N = lam + l
        r = ((g - 1j*tau)*np.exp(loggamma((N + h + 1j*tau)/2) + loggamma((N - h - 1j*tau)/2) - 2*loggamma((N + 1j*tau)/2).real)).real/lam
        m = r.min(); worst = min(worst, m/(1 - h/lam))
        if kap == 4.0: assert m >= 1 - 4/(s - 1) - 1e-5, (s, m)
print("Test 3 (min over s,kappa,l,tau of r_l/(1-kappa/(s-1))): %.6f  (>0 needed; =1 for kappa=4)" % worst)

# --- Test 4: Lemma 4 directly, N<=F, also for very large lambda and c near 1
def gfun(z): return np.where(z >= 8, 0.23*np.maximum(z, 1e-9)**-1.5, 0.23*8**-1.5*(2.5 - 3*z/16))
worst = 0; arg = None
xs, wx = np.polynomial.legendre.leggauss(60)
def gl(f, a, b): return (b - a)/2*np.sum(wx*f((a + b)/2 + (b - a)/2*xs))
for lam in [3, 3.2, 4, 6, 10, 30, 100, 1e3, 1e4, 1e6]:
    h = (lam + 1)/2
    for z in np.concatenate([np.linspace(0.1, 14, 40), [18, 25, 40, 80, 200]]):
        u = z/h
        if u > 300: continue
        T = 1 - (1 + z - 1 + np.exp(-z)*0)/(np.cosh(z) - 1) if z > 50 else (np.sinh(z) - z)/(np.cosh(z) - 1)
        if z > 50: T = 1.0
        ym = 2*T*np.sinh(u) - 4*np.sinh(u/2)**2
        if ym <= 0: continue
        for f in [1e-4, 1e-2, .1, .25, .4, .55, .7, .8, .88, .94, .98]:
            y = min(ym, 4)*f
            D2 = y + 4*np.sinh(u/2)**2
            lc = np.log(np.cosh(z) - 1) if z < 600 else z - np.log(2)
            arg_ = (2*T*np.sinh(u) - D2)/y
            if arg_ <= 0: continue
            logN = -(lam + 1)*np.log(D2/y) + lc + np.log(arg_)
            P = lambda r: np.exp(-lam*np.log1p(4*np.sinh(r/2)**2/y))
            wd = np.sqrt(y/lam)
            pts = sorted(set([0] + [p for p in [u - 40*wd, u - 12*wd, u - 5*wd, u - 2*wd, u, u + 2*wd, u + 5*wd, u + 12*wd, u + 40*wd] if p > 0]))
            I = sum(gl(lambda v: h*gfun(h*v)*0.5*P(u - v), a, b) for a, b in zip(pts[:-1], pts[1:]))
            r = np.exp(logN - np.log(I))
            if r > worst: worst = r; arg = (lam, float(z), f)
print("Test 4 (Lemma 4): max N/F = %.4f at (lambda,z,fraction)=%s" % (worst, arg))

# --- Test 5: Lemma 7 (energy tensor) and the Taylor inequality of Step 4 (version 2, Section 4.6)
mn = 9
for _ in range(300):
    d = rng.integers(2, 6); s = rng.uniform(1.1, d - 0.1); n = 60
    p = rng.normal(size=(n, d)); A = rng.normal(size=(n, d)); m = rng.normal(size=n)
    # regularize: Gaussian smearing of the points replaced by many copies is expensive; test the Fourier side instead
    w = rng.normal(size=(400, d)); w /= np.linalg.norm(w, axis=1)[:, None]
    # kernel transform: c |xi|^{s-1-d} xihat xihat^T, c>0 : check through second derivatives of |z|^{3-s}
    z = rng.normal(size=d); r = np.linalg.norm(z); zh = z/r; pexp = 3 - s
    H = pexp*r**(pexp - 2)*np.eye(d) + pexp*(pexp - 2)*r**(pexp - 2)*np.outer(zh, zh)
    M = r**(1 - s)*(np.eye(d)/(s - 1) - np.outer(zh, zh))
    mn = min(mn, 1 - np.abs(H/((s - 1)*(3 - s)) - M).max()/np.abs(M).max())
print("Test 5a (Lemma 7: kernel = D^2|z|^{3-s}/((s-1)(3-s))): 1-relative error >= %.8f" % mn)
def phi1(t): # smooth, 1 on [0,1], 0 on [2,inf), (-phi1')^{1/2} smooth
    t = np.asarray(t, float); return np.where(t <= 1, 1., np.where(t >= 2, 0., np.interp(t, TT, PH)))
TT = np.linspace(1, 2, 200001); b = np.zeros_like(TT); b[1:-1] = np.exp(-2/((TT[1:-1] - 1)*(2 - TT[1:-1]))); cb = np.cumsum((b[1:] + b[:-1])/2)*(TT[1] - TT[0]); PH = 1 - np.concatenate([[0], cb])/cb[-1]
def dphi(t): return np.where((t <= 1) | (t >= 2), 0., -np.interp(t, TT, b)/cb[-1])
ratio = 0
for _ in range(200000):
    d = 3; x = rng.normal(size=d); x *= rng.uniform(0, 3)/np.linalg.norm(x)
    z = rng.normal(size=d); z *= 10**rng.uniform(-3, 1)/np.linalg.norm(z); y = x - z
    nx, ny = np.linalg.norm(x), np.linalg.norm(y)
    if abs(z).max() < 5e-3 and rng.random() < .5: continue
    Xx, Xy = phi1(nx)*x, phi1(ny)*y
    ax = x*np.sqrt(-dphi(nx)/nx); ay = y*np.sqrt(-dphi(ny)/ny)
    L = (Xx - Xy) @ z - .5*(phi1(nx) + phi1(ny))*(z @ z) + (ax @ z)*(ay @ z)
    zz = z @ z
    ratio = max(ratio, abs(L)/(zz*min(zz, 1)))
print("Test 5b (Step 4, Taylor inequality): sup of quotient (r=1) about %.1f (finite constant)" % ratio)

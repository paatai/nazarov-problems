# Curated by Paata Ivanisvili
# N110, paper audit 1. Tests of Lemma 2.7 (new proof of (c)), (2.8)-(2.10), of (5.2) and of the geometry in Step 2 of Prop. 4.1, d = 3,...,8.
import numpy as np, math
from numpy.linalg import norm, qr, svd
rng = np.random.default_rng(1)
def rot(d):
    q, r = qr(rng.normal(size=(d, d))); q = q * np.sign(np.diag(r))
    if np.linalg.det(q) < 0: q[:, 0] *= -1
    return q
def at(d, t):
    a = np.eye(d, dtype=complex); a[0, 0] = a[-1, -1] = np.cosh(t); a[-1, 0] = -1j*np.sinh(t); a[0, -1] = 1j*np.sinh(t); return a
def Gp(d, k, x):                       # P_k = C_k^{alpha}/C_k^{alpha}(1), complex argument, three-term recursion
    al = (d-2)/2; a, b = np.ones_like(x), 2*al*x; ca, cb = 1.0, 2*al
    if k == 0: return a
    for j in range(2, k+1):
        a, b = b, (2*(j+al-1)*x*b - (j+2*al-2)*a)/j; ca, cb = cb, (2*(j+al-1)*cb - (j+2*al-2)*ca)/j
    return b/cb
def harm(d, k, m=4):                   # random real/complex harmonic Y = sum c_i |.|^k P_k(w_i . z/|z|), as a homogeneous polynomial evaluated on C^d
    W = rng.normal(size=(m, d)); W /= norm(W, axis=1)[:, None]; c = rng.normal(size=m) + 1j*rng.normal(size=m)
    def Y(z):                          # z: (...,d); uses z.z (bilinear); formula valid for z.z != 0, limit handled by explicit leading coefficient when z.z = 0
        q = (z*z).sum(-1); s = z @ W.T
        if np.all(abs(q) < 1e-12): al = (d-2)/2; lead = np.prod([2*(al+j) for j in range(k)])/np.prod([2*al+j for j in range(k)]) if k else 1.0; return (lead*s**k) @ c
        r = np.sqrt(q.astype(complex))[..., None]; return (r**k * Gp(d, k, s/r)) @ c
    return Y
worst = dict(schur=0, add=0, c=0, top=0)
for d in range(3, 9):
    al = (d-2)/2
    for k in (1, 2, 3, 5, 7):
        Y = harm(d, k); H = [rot(d) for _ in range(6000)]
        X = np.array([h[:, 0] for h in H]); nY2 = (abs(Y(X.astype(complex)))**2).mean()
        for t in (0.4, 1.0):
            z = at(d, t)[:, 0]; Z = np.array([h @ z for h in H]); lhs = (abs(Y(Z))**2).mean(); rhs = Gp(d, k, np.array(np.cosh(2*t)))*nY2
            worst['schur'] = max(worst['schur'], abs(lhs/rhs - 1))
        nu = np.zeros(d, complex); nu[0] = 1; nu[-1] = -1j; V = np.array([h @ nu for h in H])
        pk0 = np.prod([(al+j)/(2*al+j) for j in range(k)]); worst['c'] = max(worst['c'], abs((abs(Y(V))**2).mean()/(4**k*pk0*nY2) - 1))
        # (5.2): top term of V_p(k a_t), p = Y_k, k >= 3 odd ; Sigma = S^{d-2} by random points with antithetic first coordinate
        if k >= 3 and k % 2:
            S = rng.normal(size=(200000, d-1)); S /= norm(S, axis=1)[:, None]; h = H[0]; t = 9.0; g = h @ at(d, t); e = 1e-5
            x = np.hstack([S, np.zeros((len(S), 1))]).astype(complex); ed = np.zeros(d, complex); ed[-1] = 1
            Fp = (Y((np.cos(e)*x+np.sin(e)*ed) @ g.T) - Y((np.cos(e)*x-np.sin(e)*ed) @ g.T))/(2*e)
            Vv = (Fp**2).mean() - Fp.mean()**2; x1 = S[:, 0]; br = (x1**(2*k-2)).mean() - (x1**(k-1)).mean()**2
            pred = -k**2*(math.exp(t)/2)**(2*k)*Y((h @ nu)[None])[0]**2*br; worst['top'] = max(worst['top'], abs(Vv/pred - 1))
print("Monte Carlo (6000 rotations): largest relative deviation in (2.10): %.3f ; in the limit formula of (c): %.3f ; relative deviation in (5.2) at t=9: %.1e" % (worst['schur'], worst['c'], worst['top']))
# geometry: (4.4), (4.6), and (i) with explicit constants
e46 = 0; bad = 0
for _ in range(20000):
    d = int(rng.integers(3, 9)); ts = 0.3; t = ts + rng.exponential(2.0); r = 10**rng.uniform(-3, -1.3); A = at(d, t)
    s = rng.normal(size=d-2) + 1j*rng.normal(size=d-2); s *= r*rng.random()/norm(s); ze = r*r*rng.random()*np.exp(2j*np.pi*rng.random())
    w = np.zeros(d, complex); w[0] = np.cos(ze)*np.sqrt(1-(s*s).sum()); w[1:-1] = np.cos(ze)*s; w[-1] = np.sin(ze)
    T = np.arccosh(max(1.0, (abs(A @ w)**2).sum()))/2; ap = t - ze.imag + .5*((abs(s.imag)**2).sum()/np.tanh(t) - np.tanh(t)*(abs(s.real)**2).sum())
    e46 = max(e46, abs(T - ap)/r**4)
    N = 10**rng.uniform(1.5, 5); y = rng.normal(size=d); y /= norm(y); v = rng.normal(size=d) + 1j*rng.normal(size=d); w = y + v*(1.2/N)*rng.random()/norm(v); w = w/np.sqrt((w*w).sum())
    if norm(w-y) <= 2/N:
        T = np.arccosh(max(1.0, (abs(A @ w)**2).sum()))/2; c = .5*(1-1/np.cosh(2*ts)); bad += T > t - c*(y[1:-1]**2).sum() + 20/N
print("(4.6): largest |error|/r^4 over 20000 cases, t >= 0.3: %.2f ; violations of (i) with c = c'/2, C = 20: %d" % (e46, bad))

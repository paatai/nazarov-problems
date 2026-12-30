# Curated by Paata Ivanisvili
# Theorem 1.2: search for the largest value of D_E(p;b)/(n-1) - log(4/|E|) for lists with all gaps <= g, random E (1-4 intervals), all b in [0,1].
# Theorem 1.1(c): search for the largest sup_I|p| * (|E|/|I|)^(n-1) / gm_E(p), as a base of the power n-1.
import numpy as np, sys
from scipy.optimize import minimize
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
def cells(iv, K=160):
    a, b = iv[:, 0], iv[:, 1]; th = np.linspace(0, np.pi, K+1); g = -np.cos(th); X = []
    for i in range(len(a)):
        lo = np.full(K+1, a[i]); hi = np.full(K+1, b[i])
        for _ in range(60):
            mid = (lo+hi)/2; T = np.prod((mid[:, None]-a)/(mid[:, None]-b), axis=1); G = np.where(np.isfinite(T), (T+1)/(T-1), 1.); up = G < g; lo = np.where(up, mid, lo); hi = np.where(up, hi, mid)
        x = (lo+hi)/2; x[0], x[-1] = a[i], b[i]; X.append(x)
    d = (b-a).sum(); x0 = np.concatenate([x[:-1] for x in X]); x1 = np.concatenate([x[1:] for x in X]); thm = np.tile((th[1:]-th[:-1]), len(a))
    w = (2/(np.pi*d))*(x1-x0)/np.tile(np.sin((th[1:]+th[:-1])/2)*np.sinc((th[1:]-th[:-1])/2/np.pi), len(a))   # mass of the cell, density 1/sqrt(1-g^2) averaged
    return (x0+x1)/2, x1-x0, w/w.sum(), d
def celllog(al, be, h):
    s = be*h/2; u, v = al+s, al-s; small = abs(s) < 1e-3*abs(al)
    with np.errstate(all='ignore'):
        F = lambda z: np.where(z == 0, 0, z*np.log(np.where(z == 0, 1, z)+0j))
        # path from v to u: use principal branch relative to al-direction
        r = np.where(abs(s) > 0, s, 1); q = al/r; val = np.real(((q+1)*np.log(q+1+0j)-(q-1)*np.log(q-1+0j))/2)-1+np.log(abs(r))
        im = np.where(np.isfinite(val), val, np.log(abs(al)+1e-300))
    return np.where(small, np.log(abs(al)+1e-300), im)
def basis(lam, x):       # Newton basis of divided differences keeps close frequencies stable: orthonormalise
    return np.exp(1j*np.outer(x, lam)), 1j*lam*np.exp(1j*np.outer(x, lam))
def maxD(lam, xm, h, w, b, starts):
    V, dV = basis(lam, xm); grid = np.linspace(0, 1, 60); Q, R = np.linalg.qr(np.exp(1j*np.outer(grid, lam))); Ri = np.linalg.inv(R)
    V, dV, vb = V @ Ri, dV @ Ri, np.exp(1j*b*lam) @ Ri; n = len(lam); best = -9; bc = None
    B = np.linalg.svd(vb[None, :])[2].conj().T; c0 = vb.conj()/np.vdot(vb, vb).real; Nn = B[:, 1:]
    def f(u):
        c = c0+Nn @ (u[:n-1]+1j*u[n-1:]); return (w*celllog(V @ c, dV @ c, h)).sum()
    for k in range(starts):
        if k % 2 == 0:   # start from prescribed zeros in E or near it
            z = rng.choice(xm, n-1, replace=True)+rng.normal(size=n-1)*.02; M = np.exp(1j*np.outer(z, lam)) @ Ri; M = np.vstack([M, vb]); 
            c = np.linalg.lstsq(M, np.r_[np.zeros(n-1), 1], rcond=None)[0]; u = Nn.conj().T @ (c-c0); u0 = np.r_[u.real, u.imag]
        else: u0 = rng.normal(size=2*n-2)*rng.choice([.1, 1, 5])
        r = minimize(f, u0, method='Nelder-Mead', options=dict(maxiter=500*n, xatol=1e-7, fatol=1e-9)) if n <= 3 else minimize(f, u0, method='BFGS', options=dict(maxiter=300))
        if -r.fun > best: best = -r.fun; bc = r.x
    return best
def randE():
    k = rng.integers(1, 5); pts = np.sort(rng.uniform(0, 1, 2*k)); pts = np.where(rng.random(2*k) < .1, np.round(pts), pts); iv = np.sort(pts).reshape(-1, 2); return iv[iv[:, 1]-iv[:, 0] > .01]
import time; t0 = time.time(); worst = {}
while time.time()-t0 < float(sys.argv[2] if len(sys.argv) > 2 else 200):
    n = int(rng.integers(2, 6)); g = .65; lam = np.cumsum(np.r_[0, rng.uniform(.25, 1, n-1)*g]) if rng.random() < .5 else g*np.arange(n); iv = randE()
    if len(iv) == 0 or (len(iv) > 1 and (iv[1:, 0]-iv[:-1, 1]).min() < .005): continue
    xm, h, w, d = cells(iv); b = rng.choice([0, 1, rng.random()]); v = maxD(lam, xm, h, w, b, 6)/(n-1)-np.log(4/d)
    if v > worst.get(n, (-9,))[0]: worst[n] = (v, iv.round(3).tolist(), round(float(b), 3), round(d, 3))
for n in sorted(worst): print(n, 'largest D/(n-1)-log(4/|E|) = %.5f' % worst[n][0], worst[n][1:])

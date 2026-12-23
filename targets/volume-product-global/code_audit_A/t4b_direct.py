"""Curated by Paata Ivanisvili
Audit test 4b: the row "l1-sum, n=200, q=1, step 1" of t4_iteration.txt contradicts Step 2.  Recomputation for bodies of revolution (q = 1) without polynomial expansion of G
and without Newton's method: G(phi) = int r(c^2 sin^2 phi) d mu(c) directly, rho_M by a global minimum over all normal angles, r in the log domain."""
import numpy as np
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline
X20, W20 = np.polynomial.legendre.leggauss(20)
def gl(a, b, N): ed = np.linspace(a, b, N//20+1); return (ed[:-1, None]+(X20+1)/2*np.diff(ed)[:, None]).ravel(), (W20/2*np.diff(ed)[:, None]).ravel()
def lse(l, axis=None): M = l.max(axis=axis, keepdims=True); return (np.log(np.sum(np.exp(l-M), axis=axis, keepdims=True))+M).squeeze()
def go(name, n, F, steps=3, N=3000):
    th, wt = gl(0, np.pi/2, N); s, t = np.sin(th), np.cos(th); lm = (n-2)*np.log(s)+np.log(wt); lm -= lse(lm); m = np.exp(lm)
    al, wa = gl(0, np.pi/2, 1200); c = np.cos(al); lc = (n-3)*np.log(np.sin(al))+np.log(wa); lc -= lse(lc)
    lr = lambda a: -np.log(F(np.sin(a), np.cos(a))); dold = None
    for step in range(steps+1):
        LR = lambda a, tau: lr(np.arctan2(np.sin(a), np.cos(a)/tau))-0.5*np.log(np.sin(a)**2+(np.cos(a)/tau)**2)
        def bal(x): z = lm+(n-1)*LR(th, np.exp(x)); z -= lse(z); return np.exp(z)@(t*t)-1/n
        tau = np.exp(brentq(bal, -5, 5, xtol=1e-14)); L = LR(th, tau); lEr = lse(lm+(n-1)*L); r1 = np.exp(lm+(n-1)*L-lEr); d0 = np.abs(r1-m).sum()
        v = t*t; ev = 1/n; g4 = v*v-6*v/(n+4)+3/((n+2)*(n+4)); g4 /= np.sqrt(m@g4**2); r4 = r1@g4
        lG = np.empty(N)
        for i in range(0, N, 100): lG[i:i+100] = lse(lc[None, :]+(n-1)*LR(np.arccos(np.clip(c[None, :]*s[i:i+100, None], 0, 1)), tau), axis=1)-lEr
        cs = CubicSpline(np.r_[-th[:40][::-1], th, np.pi-th[-40:][::-1]], np.r_[lG[:40][::-1], lG, lG[-40:][::-1]]); dG = cs(th, 1); S = m@(np.exp(lG)*dG)**2; psi = -lG; psi = psi-m@psi
        phi = np.empty(N)
        for i in range(0, N, 100):
            c0 = np.cos(th[None, :]-th[i:i+100, None]); val = np.where(c0 > 1e-3, psi[None, :]-np.log(np.maximum(c0, 1e-3)), 1e9); phi[i:i+100] = val.min(1)
        # polish: Newton from the global grid minimum
        k = np.array([np.argmin(np.where(np.cos(th-x) > 1e-3, psi-np.log(np.maximum(np.cos(th-x), 1e-3)), 1e9)) for x in th]); a = th[k]; mean = m@(-lG); p0 = lambda x: -cs(x)-mean
        for _ in range(30): a = np.clip(a-np.clip((-cs(a, 1)+np.tan(a-th))/(-cs(a, 2)+1/np.cos(a-th)**2), -2e-3, 2e-3), 0, np.pi/2)
        phi = np.minimum(phi, p0(a)-np.log(np.cos(a-th))); b = m@np.maximum(psi-phi, 0); delta = m@np.abs(np.exp(n*phi)-1)
        line = f"{name:12s} n={n:3d} step {step}: E|r(K)-1|={d0:.2e} ||r_4||={abs(r4):.2e} n^2 S={n*n*S:.3e} b/S={b/S:.3f} G at the pole {np.exp(lG[0]):.4f} | M: delta={delta:.2e} delta/sqrt(nb)={delta/np.sqrt(n*b):.3f}"
        if dold: line += f" | S/S_prev={S/Sold:.2e} S n^3/delta_prev^2={S*n**3/dold**2:.2f} ||r_4||/delta_prev={abs(r4)/dold:.2f}"
        print(line, flush=True); dold, Sold = delta, S; sp = CubicSpline(np.r_[-th[:40][::-1], th, np.pi-th[-40:][::-1]], np.r_[phi[:40][::-1], phi, phi[-40:][::-1]]); lr = lambda x, sp=sp: sp(x)
if __name__ == "__main__":
    for n in (20, 50, 200): go("double cone", n, lambda s, t: s+t); go("l_{1.2}-sum", n, lambda s, t: (s**1.2+t**1.2)**(1/1.2))

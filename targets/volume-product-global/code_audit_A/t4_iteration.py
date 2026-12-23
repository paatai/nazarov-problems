"""Curated by Paata Ivanisvili
Audit test 4: the self-improving mechanism of Section 6, on the map K -> M = const*(IK)^o (a solution of Problem 5 is a fixed point up to dilation and linear maps).
Two-block bodies, O(p) x O(q); K_0 far from an ellipsoid; before each step the body is put into position (P).  With E log h_M = 0:
  delta = E|rho_M^n - 1|  <= C sqrt(n b)  (Step 1, needs only Blaschke-Santalo, so it holds for every M);
  ||r_4(M)|| <= C delta^{1-1/q}  (Step 2);   S(next) <= C n^{-3} delta^{2-2/q}  (Step 3);  contraction of S in the linear regime: (3/(n+1))^2 for degree 4.
NOTE: the row "l1-sum n=200, step 1" is wrong: the truncated expansion of G is not accurate near the pole (weight e^{-cn}) and spoils rho_M there; correct values in t4b_direct.txt."""
import numpy as np
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline
X20, W20 = np.polynomial.legendre.leggauss(20)
def go(name, p, q, F, corner, steps=4, N=2400, J=12):
    n = p+q; ed = np.linspace(0, np.pi/2, N//20+1); th = (ed[:-1, None]+(X20+1)/2*np.diff(ed)[:, None]).ravel(); wt = (W20/2*np.diff(ed)[:, None]).ravel()
    s, t = np.sin(th), np.cos(th); lm = (p-1)*np.log(s)+(q-1)*np.log(t)+np.log(wt); m = np.exp(lm-lm.max()); m /= m.sum(); v = t*t
    P = [np.ones_like(v)]; al, be = [], [0.0]
    for j in range(J):
        aj = m@(v*P[j]**2); u = (v-aj)*P[j]-(be[j]*P[j-1] if j else 0); bj = np.sqrt(m@(u*u)); P.append(u/bj); al.append(aj); be.append(bj)
    D = [np.zeros_like(v)]
    for j in range(J): D.append((P[j]+(v-al[j])*D[j]-(be[j]*D[j-1] if j else 0))/be[j+1])
    P, D = np.array(P), np.array(D)*(-2*s*t); lam = np.ones(J+1); E = np.zeros(J+1)
    for j in range(1, J+1): lam[j] = -lam[j-1]*(2*j-1)/(n-1+2*(j-1)); E[j] = 2*j*(2*j+n-2)
    lr = lambda a: -np.log(F(np.sin(a), np.cos(a))); Sold = None; dold = None
    for step in range(steps+1):
        def bal(x):
            tau = np.exp(x); a0 = np.arctan2(s, t/tau); L = lr(a0)-0.5*np.log(s*s+(t/tau)**2); z = np.log(m+1e-300)+(n-1)*L; z = np.exp(z-z.max()); return z@v/z.sum()-q/n
        x = brentq(bal, -5, 5, xtol=1e-14); tau = np.exp(x); L = lr(np.arctan2(s, t/tau))-0.5*np.log(s*s+(t/tau)**2)
        r = np.exp((n-1)*(L-L.max())); r /= m@r; c = P@(m*r); G = (lam*c)@P; S = np.sum(E*lam**2*c**2); delta0 = m@np.abs(r-1)
        dps = -((lam*c)@D)/G; psi = -np.log(G); psi = psi-m@psi; phi = np.empty(N); cs = CubicSpline(th, psi)
        # maximize over the normal angle: Newton for psi'(a) = -tan(a-th)
        a = th.copy()
        for _ in range(60):
            f = cs(a, 1)+np.tan(a-th); fp = cs(a, 2)+1/np.cos(a-th)**2; st = np.clip(f/fp, -.1, .1); a = np.clip(a-st, 0, np.pi/2)
            if np.abs(st).max() < 1e-14: break
        phi = cs(a)-np.log(np.cos(a-th)); d = np.maximum(psi-phi, 0); b = m@d; rn = np.exp(n*phi); delta = m@np.abs(rn-1)
        line = f"{name:22s} n={n:3d} q={q:2d} step {step}: E|r(K)-1|={delta0:.2e} ||r_4||={abs(c[2]):.2e} n^2 S={n*n*S:.3e} b/S={b/S:.3f} | M: delta={delta:.2e} delta/sqrt(nb)={delta/np.sqrt(n*b):.3f}"
        if Sold: line += f" | S/S_prev={S/Sold:.2e} (3/(n+1))^2={9/(n+1)**2:.2e}  S n^3/delta_prev^2={S*n**3/dold**2:.2f}  ||r_4||/delta_prev={abs(c[2])/dold:.2f}"
        print(line, flush=True); Sold, dold = S, delta; sp = CubicSpline(th, phi); lr = lambda aa, sp=sp: sp(aa)
        if S < 1e-19: break
if __name__ == "__main__":
    for n in (10, 20, 50, 200):
        go("product B^p x B^q", n-2, 2, lambda s, t: np.maximum(s, t), 1.0); go("l1-sum", n-1, 1, lambda s, t: s+t, None); go("product B^p x B^q", n//2, n//2, lambda s, t: np.maximum(s, t), 1.0)

"""Curated by Paata Ivanisvili
Test of Theorem 4 for bodies K invariant under O(p) x O(q), n = p+q (evidence only).  M = (IK)^o up to a dilation: h_M = 1/G, G(phi) = mean of rho_K^{n-1} over the great
subsphere orthogonal to (sin phi xi, cos phi eta).  D(M) = -log(|M||M^o|/kappa_n^2) = -log <rho_M^n> - log <h_M^{-n}>;
delta(K,M) = n log(V_1(K,M)/|K|) + log(|K|/|M|), n V_1(K,M) = c int h_M(N) rho^{n-2} dm, N = (rho sin - rho' cos, rho cos + rho' sin) the outer normal of the meridian, scaled.
Checks: V_1(K,K) = |K|; delta >= 0; for ellipsoids delta = D = 0.  Printed: n^2 D/delta (bounded near the ball by the linear theory, about 6 for degree 4)."""
import numpy as np
from scipy.interpolate import CubicSpline
X20, W20 = np.polynomial.legendre.leggauss(20)
def gl(cuts, N):
    ed = np.unique(np.concatenate([np.linspace(a, b, N//20+1) for a, b in zip(cuts[:-1], cuts[1:])])); return (ed[:-1, None]+(X20+1)/2*np.diff(ed)[:, None]).ravel(), (W20/2*np.diff(ed)[:, None]).ravel()
def lse(l, axis=None): M = l.max(axis=axis, keepdims=True); return (np.log(np.sum(np.exp(l-M), axis=axis, keepdims=True))+M).squeeze()
def run(p, q, lr, dlr, corner=None, Nph=400):
    """lr = log rho_K(theta), dlr its derivative; theta = angle from the q-block; corner: angle of a corner of the meridian."""
    n = p+q; cuts = [0, np.pi/2] if corner is None else [0, corner, np.pi/2]; th, w = gl(cuts, 2400); lm = (p-1)*np.log(np.sin(th))+(q-1)*np.log(np.cos(th)); ln = lse(lm+np.log(w)); L, dL = lr(th), dlr(th)
    lK = lse(lm+np.log(w)+n*L)-ln                                        # log <rho_K^n>
    ph = (np.arange(Nph)+0.5)*np.pi/2/Nph; lG = np.empty(Nph); X, W = np.polynomial.legendre.leggauss(24)
    if q == 1: Bs, lB = np.array([0.0]), np.array([0.0])
    else:
        cb = [0, np.pi/2] if corner is None else [0, np.pi/2-corner, np.pi/2]; be, wb = gl(cb, 160); Bs = np.sin(be)**2; lB = (q-2)*np.log(np.sin(be))+(p-1)*np.log(np.cos(be))+np.log(wb); lB -= lse(lB); k = lB > -900; Bs, lB = Bs[k], lB[k]
    a0, wa0 = gl([0, np.pi/2], 1000); lz = lse((p-2)*np.log(np.sin(a0))+np.log(wa0)); v0 = None if corner is None else np.cos(corner)**2
    for i, f in enumerate(ph):
        s2 = np.sin(f)**2; c0 = np.full(len(Bs), np.pi/4) if v0 is None else np.arcsin(np.sqrt(np.clip((v0-Bs)/((1-Bs)*s2), 0, 1))); out = []
        for lo, hi, side in ((0*c0, c0, 1), (c0, 0*c0+np.pi/2, 0)):
            K = 5; ed = np.linspace(0, 1, K+1); u = (ed[:-1, None]+(X+1)/2/K).ravel(); wu = np.tile(W/2/K, K); g, dg = (1-(1-u)**3, 3*(1-u)**2) if side else (u**3, 3*u**2)
            al = lo[:, None]+(hi-lo)[:, None]*g[None]; v = Bs[:, None]+(1-Bs)[:, None]*np.sin(al)**2*s2
            out.append(lse((lB[:, None]+(p-2)*np.log(np.cos(al)+1e-300)+np.log((hi-lo)[:, None]*(dg*wu)[None]+1e-300)+(n-1)*lr(np.arccos(np.sqrt(np.clip(v, 0, 1))))).ravel()))
        lG[i] = lse(np.array(out))-lz
    psi = CubicSpline(np.r_[-ph[::-1], ph, np.pi-ph[::-1]], np.r_[-lG[::-1], -lG, -lG[::-1]])
    # rho_M by global minimum on a grid + Newton
    gr = np.linspace(0, np.pi/2, 1201); pg = psi(gr); t2, w2 = gl([0, np.pi/2], 1200); ph0 = np.empty(len(t2)); st = np.empty(len(t2))
    for i, x in enumerate(t2): c = np.cos(gr-x); val = np.where(c > 1e-2, pg-np.log(np.maximum(c, 1e-2)), 1e9); j = val.argmin(); ph0[i] = val[j]; st[i] = gr[j]
    for _ in range(40): st = np.clip(st-np.clip((psi(st, 1)+np.tan(st-t2))/(psi(st, 2)+1/np.cos(st-t2)**2), -2e-3, 2e-3), 0, np.pi/2)
    phi = np.minimum(ph0, psi(st)-np.log(np.cos(st-t2))); l2 = (p-1)*np.log(np.sin(t2))+(q-1)*np.log(np.cos(t2))+np.log(w2); l2 -= lse(l2)
    lM, lMo = lse(l2+n*phi), lse(l2-n*psi(t2)); D = -lM-lMo
    Ns, Nt = np.sin(th)-dL*np.cos(th), np.cos(th)+dL*np.sin(th)             # normal/rho
    hM = psi(np.arctan2(np.abs(Ns), np.abs(Nt)))+0.5*np.log(Ns**2+Nt**2)    # log h_M(N/rho)
    lV = lse(lm+np.log(w)+hM+(n-1)*L)-ln; delta = n*(lV-lK)+lK-lM
    chk = lse(lm+np.log(w)+(n-1)*L+L)-ln-lK
    return D, delta, chk
if __name__ == "__main__":
    for n in (12, 20, 50, 200):
        for q in (1, 2, n//2):
            p = n-q; rows = []
            g4 = lambda x: np.cos(4*x)
            for e in (1e-3, 1e-2) if n < 100 else (1e-4, 1e-3): rows.append((f"log rho = {e} cos 4th", (lambda x, e=e: e*g4(x)), (lambda x, e=e: -4*e*np.sin(4*x)), None))
            rows.append(("ellipsoid 1:1.3", lambda x: -0.5*np.log(np.sin(x)**2+(np.cos(x)/1.3)**2), lambda x: -0.5*(2*np.sin(x)*np.cos(x)*(1-1/1.69))/(np.sin(x)**2+np.cos(x)**2/1.69), None))
            for r in (1.5, 4.0): rows.append((f"l_{r}-sum", (lambda x, r=r: -np.log(np.sin(x)**r+np.cos(x)**r)/r), (lambda x, r=r: -(np.sin(x)**(r-1)*np.cos(x)-np.cos(x)**(r-1)*np.sin(x))/(np.sin(x)**r+np.cos(x)**r)), None))
            c = np.sqrt(3/(p+2)) if q == 1 else np.sqrt((q+2)/(p+2)); A = np.arctan2(1.0, c)             # product, near isotropic: |x_p| <= 1, |x_q| <= c
            rows.append(("product B^p x B^q", (lambda x, c=c, A=A: np.where(x > A, -np.log(np.sin(x)), np.log(c)-np.log(np.maximum(np.cos(x), 1e-300)))), (lambda x, A=A: np.where(x > A, -1/np.tan(x), np.tan(x))), A))
            for nm, f, df, co in rows:
                D, d, chk = run(p, q, f, df, co); print(f"n={n:3d} q={q:3d} {nm:24s} delta={d:.3e}  D(M)={D:.3e}  n^2 D/delta={n*n*D/d if d > 1e-9 else float('nan'):.3f}  check V_1(K,K)/|K|-1={chk:.0e}", flush=True)

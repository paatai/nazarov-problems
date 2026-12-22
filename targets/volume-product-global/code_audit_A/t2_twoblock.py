"""Curated by Paata Ivanisvili
Audit test 2: the key inequalities for bodies invariant under O(p) x O(q), n = p+q (everything is a function of theta, w = (sin th xi, cos th eta)).
Position (P): the scaling tau of the second block with E[r |w_q|^2] = q/n.  All integrals in the log domain.  G and dG/dphi are computed DIRECTLY from the
section integral, v = B+(1-B)c^2 sin^2 phi, B ~ Beta((q-1)/2, p/2), c = one coordinate on S^{p-1}, dG/dphi = int r'(v) dv/dphi; every integral is split at the
corner v0 of the meridian (r is Lipschitz, with a corner of width 1/n there).  Harmonics r_k independently, by orthogonal polynomials in v.
Printed (all should stay bounded in n if the powers of n in the constructor file are right):
  A4 = ||r_4||^2/n (Lemma 4),  T6 = n^2 sum_{k>=6} E_k lam_k^2 ||r_k||^2,  T8 = n^3 sum_{k>=8} (Lemma 3),  U4 = sum_{k>=4} E_k^2 lam_k^2||r_k||^2 (Lemma 3, second),
  n^2 S (4.1) with S from the direct dG/dphi, chk = S(expansion)/S(direct),  b/S and b/(S+(nS)^2) (Lemma 5),  n^2 b (Theorem 2),  range of G (Lemma 2(d)),
  L5a = min of <grad psi, grad phi>-(1-e^{-d}) (Lemma 5(a)),  var = E<X,e>^2 in the blocks, scaled to E|X|^2 = n (Lemma 1)."""
import sys
import numpy as np
from scipy.optimize import brentq
from scipy.interpolate import CubicHermiteSpline
X20, W20 = np.polynomial.legendre.leggauss(20)
def gl(cuts, N):
    ed = np.unique(np.concatenate([np.linspace(a, b, N//20+1) for a, b in zip(cuts[:-1], cuts[1:])])); return (ed[:-1, None]+(X20+1)/2*np.diff(ed)[:, None]).ravel(), (W20/2*np.diff(ed)[:, None]).ravel()
def lse(l, axis=None): M = l.max(axis=axis, keepdims=True); return (np.log(np.sum(np.exp(l-M), axis=axis, keepdims=True))+M).squeeze()
def run(name, p, q, F, corner=None, J=12, Nph=500, out=sys.stdout):
    """F(s,t) gauge of the meridian body; corner = t/s at the corner of the unscaled body (None: smooth)."""
    n = p+q
    def setup(tau):
        v0 = None if corner is None else (corner*tau)**2/(1+(corner*tau)**2); cuts = [0, np.pi/2] if v0 is None else [0, np.arccos(np.sqrt(v0)), np.pi/2]
        th, wt = gl(cuts, 3000); s, t = np.sin(th), np.cos(th); lm = (p-1)*np.log(s)+(q-1)*np.log(t)+np.log(wt); return v0, th, s, t, lm-lse(lm)
    la = lambda s, t, tau: -(n-1)*np.log(F(s, t/tau))
    def bal(x): v0, th, s, t, lm = setup(np.exp(x)); l = lm+la(s, t, np.exp(x)); l -= lse(l); return np.exp(l)@(t*t)-q/n
    tau = np.exp(brentq(bal, -6, 6, xtol=1e-13)); v0, th, s, t, lm = setup(tau); A = la(s, t, tau); lEr = lse(lm+A); mr = np.exp(lm+A-lEr); m = np.exp(lm)
    Av = lambda v: la(np.sqrt(np.clip(1-v, 1e-300, 1)), np.sqrt(np.clip(v, 1e-300, 1)), tau)
    def dAv(v):
        h = 1e-7*np.minimum(np.maximum(v, 1e-12), np.maximum(1-v, 1e-12)); a, b = v-h, v+h
        if v0 is not None: a = np.where((v > v0) & (a < v0), v, a); b = np.where((v < v0) & (b > v0), v, b)
        return (Av(b)-Av(a))/np.maximum(b-a, 1e-300)*(b > a)
    ph = (np.arange(Nph)+0.5)*np.pi/2/Nph; lG = np.empty(Nph); dl = np.empty(Nph)
    if q == 1: Bs, lB = np.array([0.0]), np.array([0.0])
    else:
        cuts = [0, np.pi/2] if v0 is None else [0, np.arcsin(np.sqrt(v0)), np.pi/2]; be, wb = gl(cuts, 200); Bs = np.sin(be)**2; lB = (q-2)*np.log(np.sin(be))+(p-1)*np.log(np.cos(be))+np.log(wb); lB -= lse(lB); k = lB > -800; Bs, lB = Bs[k], lB[k]
    lnorm = lse((p-2)*np.log(np.sin(gl([0, np.pi/2], 2000)[0]))+np.log(gl([0, np.pi/2], 2000)[1]))
    for i, f in enumerate(ph):
        s2 = np.sin(f)**2; vals, ders = [], []
        c0 = np.full(len(Bs), np.pi/2) if v0 is None else np.arcsin(np.sqrt(np.clip((v0-Bs)/((1-Bs)*s2), 0, 1)))      # corner in the variable c = sin(alpha)
        for lo, hi in ((np.zeros(len(Bs)), c0), (c0, np.full(len(Bs), np.pi/2))):
            K = 6; ed = np.linspace(0, 1, K+1); u = (ed[:-1, None]+(X20+1)/2/K).ravel(); wu = np.tile(W20/2/K, K)
            # cluster the nodes at the corner end (substitution u^3), because r varies on the scale 1/n there
            g, dg = (1-(1-u)**3, 3*(1-u)**2) if lo is not c0 else (u**3, 3*u**2)
            al = lo[:, None]+(hi-lo)[:, None]*g[None, :]; wa = (hi-lo)[:, None]*(dg*wu)[None, :]; c2 = np.sin(al)**2
            v = Bs[:, None]+(1-Bs)[:, None]*c2*s2; L = lB[:, None]+(p-2)*np.log(np.cos(al)+1e-300)+np.log(wa+1e-300)+Av(v)-lnorm-lEr
            e = np.exp(L); vals.append(e.sum()); ders.append((e*dAv(v)*(1-Bs)[:, None]*c2).sum())
        G0 = sum(vals); lG[i] = np.log(G0); dl[i] = sum(ders)*2*np.sin(f)*np.cos(f)/G0
    cs = CubicHermiteSpline(np.r_[-ph[::-1], ph, np.pi-ph[::-1]], np.r_[lG[::-1], lG, lG[::-1]], np.r_[-dl[::-1], dl, -dl[::-1]]); Np = 6000; ps = (np.arange(Np)+0.5)*np.pi/2/Np
    lg, dg = cs(ps), cs(ps, 1); H = ps[1]-ps[0]; lmu = (p-1)*np.log(np.sin(ps))+(q-1)*np.log(np.cos(ps)); mu = np.exp(lmu-lse(lmu)); G = np.exp(lg); EG = mu@G; S = mu@(G*dg)**2
    psi, dpsi = -lg, -dg; phi = np.empty(Np); arg = np.empty(Np)
    for i in range(0, Np, 200):
        c0 = np.cos(ps[None, :]-ps[i:i+200, None]); val = np.where(c0 > 1e-3, psi[None, :]-np.log(np.maximum(c0, 1e-3)), 1e9); j = val.argmin(1); jj = np.clip(j, 1, Np-2); r0 = np.arange(len(j))
        y0, y1, y2 = val[r0, jj-1], val[r0, jj], val[r0, jj+1]; den = y0-2*y1+y2; sh = np.where(den > 0, np.clip((y0-y2)/2/np.where(den > 0, den, 1), -1, 1), 0)
        phi[i:i+200] = np.minimum(val[r0, j], y1-(y0-y2)*sh/4); arg[i:i+200] = ps[jj]+sh*H
    d = np.maximum(psi-phi, 0); b = mu@d; l5 = dpsi*np.tan(ps-arg)-(1-np.exp(-d))
    v = t*t; P = [np.ones_like(v)]; b_, cf = [0.0], [1.0]
    for j in range(J):
        aj = m@(v*P[j]**2); u = (v-aj)*P[j]-(b_[j]*P[j-1] if j else 0); bj = np.sqrt(m@(u*u)); P.append(u/bj); b_.append(bj); cf.append(mr@P[-1])
    lam = np.ones(J+1); E = np.zeros(J+1); nr = np.array(cf)**2
    for j in range(1, J+1): lam[j] = -lam[j-1]*(2*j-1)/(n-1+2*(j-1)); E[j] = 2*j*(2*j+n-2)
    T = lambda j0, e: np.sum(E[j0:]**e*lam[j0:]**2*nr[j0:])
    z = lm+(n+2)/(n-1)*A; z -= lse(z); z = np.exp(z); e2, e1 = (z@(t*t))*n/q, (z@(s*s))*n/p
    print(f"{name:30s} n={n:4d} p={p:4d} q={q:3d} A4={nr[2]/n:.3f} T6={n**2*T(3,1):.3f} T8={n**3*T(4,1):.3f} U4={T(2,2):.3f} n^2S={n*n*S:.3f} chk={T(2,1)/S if S > 1e-13 else 1:.4f} b/S={b/S if S > 1e-13 else .5:.3f} b/(S+(nS)^2)={b/(S+(n*S)**2) if S > 1e-13 else .5:.3f} n^2b={n*n*b:.3f} EG={EG:.6f} G in [{G.min():.3f},{G.max():.3f}] L5a={l5[2:-2].min():+.1e} var=({e1:.3f},{e2:.3f})", file=out, flush=True)
    return dict(n=n, A4=nr[2]/n, S=S, b=b, r2=cf[1])
if __name__ == "__main__":
    prod = (lambda s, t: np.maximum(s, t), 1.0); l1 = (lambda s, t: s+t, None); l4 = (lambda s, t: (s**4+t**4)**.25, None)
    for n in (20, 50, 200):
        for q in (1, 2, 5, n//2): run("product B^p x B^q", n-q, q, *prod); run("l1-sum (double cone if q=1)", n-q, q, *l1)
        run("l4-sum", n-1, 1, *l4); run("l4-sum", n//2, n//2, *l4)
        for h in (0.5, 1.0, 2.0): run(f"ball cut at |t|<={h}/sqrt(n)", n-1, 1, lambda s, t, h=h/np.sqrt(n): np.maximum(np.hypot(s, t), t/h), (h/np.sqrt(n))/np.sqrt(1-h*h/n))
        for h in (1.5, 4.0): run(f"conv(ball, +-{h} e)", n-1, 1, lambda s, t, h=h: np.where(t > np.hypot(s, t)/h, t/h+s*np.sqrt(1-1/h**2), np.hypot(s, t)), None)

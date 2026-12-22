"""Curated by Paata Ivanisvili
Audit test 2: the key inequalities for bodies invariant under O(p) x O(q), n = p+q (everything is a function of theta, w = (sin th xi, cos th eta)).
Position (P): the scaling tau of the second block with E[r |w_q|^2] = q/n.  r = rho^{n-1}/E rho^{n-1}, r_k from Jacobi polynomials in v = cos^2 th.
Printed (all should stay bounded in n if the powers of n in the constructor file are right):
  A4 = ||r_4||^2/n (Lemma 4),  T6 = n^2 sum_{k>=6} E_k lam_k^2 ||r_k||^2,  T8 = n^3 sum_{k>=8} (Lemma 3),  U6 = n sum_{k>=6} E_k^2 lam_k^2||r_k||^2 (Lemma 3, second),
  S2 = n^2 S (4.1),  b/S, b/(S+(nS)^2) (Lemma 5),  n^2 b (Theorem 2),  minG, maxG (Lemma 2(d)),  L5a = min of <grad psi, grad phi>-(1-e^{-d}) (Lemma 5(a)),
  and E<X,e>^2 in both blocks (scale: E|X|^2 = n)."""
import numpy as np
from scipy.optimize import brentq
from scipy.special import gammaln
def grid(p, q, N=6000):
    x, w = np.polynomial.legendre.leggauss(20); ed = np.linspace(0, np.pi/2, N//20+1)
    th = (ed[:-1, None]+(x+1)/2*np.diff(ed)[:, None]).ravel(); wt = (w/2*np.diff(ed)[:, None]).ravel()
    lw = (p-1)*np.log(np.sin(th))+(q-1)*np.log(np.cos(th))+np.log(wt); lw -= lw.max(); m = np.exp(lw); return th, m/m.sum()
def basis(th, m, J):
    """orthonormal polynomials in v = cos^2 th for the weight m, degree 0..J (Stieltjes)."""
    v = np.cos(th)**2; P = np.zeros((J+1, len(v))); P[0] = 1.0; al = np.zeros(J+1); be = np.zeros(J+1)
    for j in range(J):
        al[j] = np.sum(m*v*P[j]**2); u = (v-al[j])*P[j]-(be[j]*P[j-1] if j else 0); be[j+1] = np.sqrt(np.sum(m*u*u)); P[j+1] = u/be[j+1]
    return P, al, be
def lamE(n, J):
    lam = np.ones(J+1); E = np.zeros(J+1)
    for j in range(1, J+1): lam[j] = -lam[j-1]*(2*j-1)/(n-1+2*(j-1)); E[j] = 2*j*(2*j+n-2)
    return lam, E
def run(name, p, q, F, J=None, verbose=True):
    """F(s,t): gauge of the meridian body (s=|x_p|, t=|x_q|), homogeneous of degree 1."""
    n = p+q; th, m = grid(p, q); s, t = np.sin(th), np.cos(th); J = J or min(60, 3*n)
    def lr(tau): return -np.log(F(s, t/tau))
    def bal(lt):
        a = (n-1)*lr(np.exp(lt)); a -= a.max(); r = np.exp(a); return np.sum(m*r*t*t)/np.sum(m*r)-q/n
    lt = brentq(bal, -12, 12, xtol=1e-13); L = lr(np.exp(lt)); a = (n-1)*L; mx = a.max(); r = np.exp(a-mx); Er = np.sum(m*r); r /= Er
    P, al, be = basis(th, m, J); c = P@(m*r); lam, E = lamE(n, J); nr = c**2
    S = np.sum(E*lam**2*nr); T = lambda j0, e: np.sum(E[j0:]**e*lam[j0:]**2*nr[j0:])
    G = (lam*c)@P; dP = np.gradient(np.eye(1)) if False else None
    # derivative of the orthonormal polynomials with respect to v by the recurrence
    v = np.cos(th)**2; D = np.zeros_like(P)
    for j in range(J): D[j+1] = (P[j]+(v-al[j])*D[j]-(be[j]*D[j-1] if j else 0))/be[j+1]
    Gt = ((lam*c)@D)*(-2*np.sin(th)*np.cos(th)); psi = -np.log(G); dpsi = -Gt/G
    # radial function of M: log rho_M(th) = min_phi psi(phi) - log cos(phi-th)
    phi = np.empty_like(psi); arg = np.empty(len(th), int)
    for i in range(0, len(th), 200):
        c0 = np.cos(th[None, :]-th[i:i+200, None]); val = np.where(c0 > 1e-3, psi[None, :]-np.log(np.maximum(c0, 1e-3)), np.inf); arg[i:i+200] = val.argmin(1); phi[i:i+200] = val.min(1)
    # refine by the normal condition: at the minimum psi'(ph) = -tan(ph-th) -> grad log rho_M(th) = tan(ph-th)... use parabola on the grid
    d = np.maximum(psi-phi, 0); b = np.sum(m*d); dphi = np.tan(th-th[arg])*(-1)*(-1)    # d/dth of the minimum value: -tan(ph-th) = tan(th-ph)
    l5 = (dpsi*dphi-(1-np.exp(-d)))
    # covariance of X (uniform in K): E<X,e>^2 ~ E[rho^{n+2} t^2]/E rho^n, common scale so that E|X|^2 = n
    z = np.exp((n+2)*(L-L.max())); e2 = np.sum(m*z*t*t)/np.sum(m*z)*n/q; e1 = np.sum(m*z*s*s)/np.sum(m*z)*n/p
    out = dict(A4=nr[2]/n, T6=n**2*T(3, 1), T8=n**3*T(4, 1), U6=n*T(3, 2), S2=n*n*S, bS=b/S if S > 1e-14 else np.nan, bL=b/(S+(n*S)**2), n2b=n*n*b, minG=G.min(), maxG=G.max(), L5a=l5[m > 1e-13].min(), var=(e1, e2), logr=(a.max()-a[m > 1e-250].min()))
    if verbose:
        print(f"{name:34s} n={n:4d} p={p:4d} q={q:3d} A4={out['A4']:.3f} T6={out['T6']:.3f} T8={out['T8']:.3f} U6={out['U6']:.3f} n^2S={out['S2']:.3f} b/S={out['bS']:.3f} b/(S+(nS)^2)={out['bL']:.3f} n^2b={out['n2b']:.3f} G in [{out['minG']:.3f},{out['maxG']:.3f}] L5a={out['L5a']:.1e} var=({e1:.3f},{e2:.3f}) log(max r/min r)={out['logr']:.0f}", flush=True)
    return out
if __name__ == "__main__":
    fam = {"product B^p x B^q": lambda s, t: np.maximum(s, t), "l1-sum (double cone if q=1)": lambda s, t: s+t, "l4-sum": lambda s, t: (s**4+t**4)**.25,
           "l_{1.2}-sum": lambda s, t: (s**1.2+t**1.2)**(1/1.2)}
    for n in (20, 50, 200):
        for q in sorted({1, 2, 5, n//2}):
            for nm, F in fam.items(): run(nm, n-q, q, F)
        for h in (0.5, 1.0, 1.5, 2.0):       # ball with two caps cut off at height h/sqrt(n)
            run(f"ball cut at |t|<={h}/sqrt(n)", n-1, 1, lambda s, t, h=h/np.sqrt(n): np.maximum(np.hypot(s, t), t/h))
        for h in (2.0, 4.0): run(f"conv(ball, +-{h} e)", n-1, 1, lambda s, t, h=h: np.where(t/np.hypot(s, t) > 1/h, t/h+s*np.sqrt(1-1/h**2), np.hypot(s, t)))

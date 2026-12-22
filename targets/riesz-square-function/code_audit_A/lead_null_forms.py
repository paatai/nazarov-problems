# Curated by Paata Ivanisvili
"""Hostile audit A, script 7: a LEAD for the bad pairs (numerical evidence, NOT a proof).

Null forms.  P=|x-y|^2, Q=|x-z|^2, R=|y-z|^2.  V_x = P d_P - Q d_Q + (P-Q) d_R  is d/dt, t=log(|x-y|/|x-z|), at a fixed
angle at x; V_y, V_z are its cyclic rotations.  Then  R V_x + Q V_y + P V_z = 0  and  V_x R + V_y Q + V_z P = 0.
So for every antisymmetric function lam(P,Q,R), homogeneous of degree -(s+1),
        N_lam(x;y,z) := V_x (lam R)
is symmetric in y,z and its sum over the three vertices vanishes: adding it to B_x does not change the triple integral.
It is a t-derivative, so its multipliers vanish at tau=0 for all l (needed: planes must stay in the null space).
Take lam = antisymmetrization of P^{-H+u} Q^{-H+v} R^{-H+w}, H=(s+1)/2, u+v+w=H, u,v,w>=0 (at most one of them 0).
With x_l=(l-1)/2, y_l=(l+d+1)/2, eta=tau/2, C(b)=pi^{d/2} Gam((d-b)/2)/Gam(b/2) put
        T(u,v;w) = C(s-1-2w) Im{ Gam(x_l+v+i eta) Gam(x_l+u-i eta) / [ Gam(y_l-u+i eta) Gam(y_l-v-i eta) ] }.
Then the multiplier of B is 2 tau T(0,H;0), and the one of -N_lam is 2 tau [T(u,v;w)+T(v,w;u)+T(w,u;v)].
Question: are there weights c_j with  T(0,H;0) + sum_j c_j [T(u_j,v_j;w_j)+T(v_j,w_j;u_j)+T(w_j,u_j;v_j)] >= 0  for all l, tau?

 (1) exact check that the three-vertex sum of N_lam vanishes (sympy);
 (2) direct quadrature of the kernel against the multiplier formula, l=0,2,3;
 (3) linear programme with the one-parameter family u=0 and weights c>=0;
 (4) linear programme with the two-parameter family (weights of any sign).
 The programme maximizes m with total >= m*row on a grid in (l,tau); m>0 means: positive on the grid.
"""
import numpy as np, sys, time
from numpy.polynomial.legendre import leggauss
from scipy.special import loggamma, gamma, eval_gegenbauer
from scipy.optimize import linprog

def rg(z):
    if abs(z-round(z)) < 1e-12 and z <= 0: return 0.0
    return np.exp(-loggamma(complex(z))).real

def T(u, v, w, l, eta, s, d, norm=0.0):
    x = (l-1)/2; y = (l+d+1)/2; b = s-1-2*w
    e = (loggamma(x+v+1j*eta)+loggamma(x+u-1j*eta)-loggamma(y-u+1j*eta)-loggamma(y-v-1j*eta)
         + loggamma((d-b)/2+0j).real + d/2*np.log(np.pi) - norm)
    return np.exp(e).imag*rg(b/2)

def cyc(u, v, w, *a):
    return T(u, v, w, *a)+T(v, w, u, *a)+T(w, u, v, *a)

def check_exact():
    import sympy as sp, random
    P, Q, R = sp.symbols('P Q R', positive=True); s = sp.Rational(7, 3); a, b = sp.Rational(-13, 10), sp.Rational(-9, 10); g = -(s+1)-a-b
    f = lambda p, q, r: p**a*q**b*r**g
    lam = f(P, Q, R)+f(Q, R, P)+f(R, P, Q)-f(Q, P, R)-f(P, R, Q)-f(R, Q, P)
    N = P*sp.diff(lam*R, P)-Q*sp.diff(lam*R, Q)+(P-Q)*sp.diff(lam*R, R)
    random.seed(1); w = 0
    for _ in range(3):
        v = [sp.Float(random.uniform(.5, 2), 30) for _ in range(3)]
        n = lambda p, q, r: N.subs({P: p, Q: q, R: r}, simultaneous=True).evalf(25)
        w = max(w, abs(n(*v)+n(v[2], v[0], v[1])+n(v[1], v[2], v[0]))/abs(n(*v)), abs(n(*v)-n(v[1], v[0], v[2]))/abs(n(*v)))
    print("(1) three-vertex sum of N_lam and symmetry in y,z: largest relative defect %.1e" % w)

def direct(l, tau, s, d, v, c):
    """multiplier of B - c N_lam for (u,v,w)=(0,v,H-v) by quadrature: tau int M sin(tau t) with kernel d/dt M"""
    H = (s+1)/2; w = H-v; om = 2*np.pi**((d-1)/2)/gamma((d-1)/2); la = (d-2)/2; x, wt = leggauss(60); tot = 0
    def M(t, c0):
        P = np.exp(t); Q = np.exp(-t); R = 4*np.sinh(t/2)**2+2*(1-c0)
        MB = (Q**-H-P**-H)*R**((1-s)/2)-2*np.sinh(t)
        MN = (P**-H*Q**-w-Q**-H*P**-w)*R**(1-v)+(P**-w*Q**-v-Q**-w*P**-v)*R**(1-H)+(P**-v*Q**-H-Q**-v*P**-H)*R**(1-w)
        return MB-c*MN
    tE = [0, .02, .05, .1, .2, .4, .7, 1, 1.5, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14]; hE = [0, .02, .05, .1, .2, .4, .7, 1, 1.5, 2, 2.5, np.pi]
    for a, b in zip(tE[:-1], tE[1:]):
        t = a+(b-a)*(x+1)/2
        for e, f in zip(hE[:-1], hE[1:]):
            th = e+(f-e)*(x+1)/2; TT, TH = np.meshgrid(t, th, indexing='ij')
            g = M(TT, np.cos(TH))*np.sin(tau*TT)*eval_gegenbauer(l, la, np.cos(TH))/eval_gegenbauer(l, la, 1.0)*np.sin(TH)**(d-2)
            tot += ((b-a)/2*(f-e)/2*np.outer(wt, wt)*g).sum()
    return 2*tau*om*tot

def grid(lmax, tmax, n):
    t = np.concatenate([np.linspace(0.01, 3, n//2), np.geomspace(3.1, tmax, n-n//2)])
    L, E = np.meshgrid(np.arange(lmax+1.), t/2, indexing='ij'); return L.ravel(), E.ravel()

def programme(s, d, trip, cpos, lmax=50, tmax=1000, n=80, box=1e6):
    H = (s+1)/2; L, E = grid(lmax, tmax, n); x = (L-1)/2; y = (L+d+1)/2
    nm = ((loggamma(x+H+1j*E)+loggamma(x-1j*E)-loggamma(y+1j*E)-loggamma(y-H-1j*E)).real
          + loggamma((d-s+1)/2+0j).real-loggamma((s-1)/2+0j).real+d/2*np.log(np.pi))
    TB = T(0, H, 0, L, E, s, d, nm); row = E/np.sqrt((1+L/2)**2+E**2)/(1+(L+E)/2); A = []; keep = []
    for u, v in trip:
        w = H-u-v
        if w <= v: continue
        with np.errstate(all='ignore'): c = cyc(u, v, w, L, E, s, d, nm)
        sc = np.max(np.abs(c/row))
        if np.isfinite(sc) and sc > 0: A.append(c/row/sc); keep.append((u, v, w, sc))
    A = np.array(A).T; m = A.shape[1]
    r = linprog(np.r_[np.zeros(m), -1.0], A_ub=np.c_[-A, np.ones(len(L))], b_ub=TB/row, bounds=[(0 if cpos else -box, box)]*m+[(None, 1.0)], method='highs')
    if r.status: print("   s=%g d=%d status %d" % (s, d, r.status)); return
    act = [(round(k[0], 2), round(k[1], 2), round(k[2], 2), float('%.3g' % (q/k[3]))) for k, q in zip(keep, r.x[:-1]) if abs(q) > 1e-9]
    print("   s=%g d=%d: %d null forms, min(T_B/row)=%.3f, best min(total/row)=%.4f %s" % (s, d, m, (TB/row).min(), -r.fun, ("weights (u,v,w,c): %s" % act) if cpos else ""), flush=True)

if __name__ == "__main__":
    t0 = time.time(); check_exact()
    print("(2) quadrature of B - c N_lam against 2 tau [T(0,H;0)+c cyc(0,v,w)]")
    for s, d, v, c in [(6., 12, 1.575, 5.24), (2.5, 5, 0.6, 0.7), (4., 8, 0.9, 1.3)]:
        for l in (0, 2, 3):
            for tau in (0.7, 2.0, 5.0):
                H = (s+1)/2; f = 2*tau*(T(0, H, 0, l, tau/2, s, d)+c*cyc(0, v, H-v, l, tau/2, s, d)); g = direct(l, tau, s, d, v, c)
                print("   s=%g d=%d l=%d tau=%.1f direct %.7e formula %.7e (B alone %.3e)" % (s, d, l, tau, g, f, 2*tau*T(0, H, 0, l, tau/2, s, d)))
    print("(3) one-parameter family u=0, weights c>=0")
    for s, d in [(5., 11), (6., 12), (6.5, 13), (5., 14), (7., 14), (4., 16), (8., 16), (5., 20), (10., 20), (12.5, 25), (4., 30), (5., 30), (8., 30), (15., 30), (4., 200), (15., 60), (30., 60)]:
        H = (s+1)/2; g = [x for x in (0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1, 1.5, 2.2, 3.3, 5, 8, 13) if x < 0.48*H]+[0.3*H, 0.4*H, 0.48*H]
        programme(s, d, [(0.0, v) for v in g], True)
    print("(4) two-parameter family, weights of any sign (|c| bounded)")
    for s, d in [(15., 60), (30., 60)]:
        H = (s+1)/2; g = sorted(set([0, 0.25, 0.5, 1.0, 1.5, 2.5, 4]+[H*f for f in (0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.36, 0.42)])); g = [q for q in g if q < H/2]
        programme(s, d, [(u, v) for i, u in enumerate(g) for v in g[i+1:]], False)
    print("%.0f s" % (time.time()-t0))

# Curated by Paata Ivanisvili
"""Evidence only (no proof uses this file): the pointwise inequality of Question 1.6 for two finite unions of intervals.

For f in PW_Sigma let K(x) = sup |f(x)|^2 / int_{R minus E} |f|^2 = <v_x, (1-A)^{-1} v_x> on L^2(Sigma),
A(xi,eta) = int_E e(x(eta-xi)) dx, v_x(xi) = e(-x xi).  The table shows the largest value of
    excess(x) = log K(x)/(2 pi) - |Sigma| u_E(x),   x in E,
for random pairs with |E| = 2 and |E||Sigma| = T (the excess depends on this normalization), over a grid that contains the end points
of the components of E.  Question 1.6 asks whether the excess is at most o(T) for fixed shapes.
u_E is computed from u_E' = -P/sqrt|prod(x-a_j)(x-b_j)| with a monic polynomial P whose integrals over the components of E vanish;
it is checked against sqrt(a^2-x^2) for one interval and against the bound u_E <= |E|/2.  One thread, double precision (T <= 8)."""
import numpy as np
from numpy.polynomial.legendre import leggauss
pi = np.pi; rng = np.random.default_rng(5)

def nodes(iv, n):
    x, w = leggauss(n)
    return np.concatenate([(a+b)/2+(b-a)/2*x for a, b in iv]), np.concatenate([(b-a)/2*w for a, b in iv])

def martin(E, n=400):
    """values of u_E at Chebyshev points of every component"""
    M = len(E); th = (np.arange(n)+.5)*pi/n; pts = []; W = []
    for j, (a, b) in enumerate(E):
        x = (a+b)/2-(b-a)/2*np.cos(th); r = np.ones(n)
        for i, (c, d) in enumerate(E):
            if i != j: r *= np.sqrt(np.abs((x-c)*(x-d)))
        pts.append(x); W.append(1/r)                          # dx/sqrt(...) = dtheta / r
    sg = [(-1)**(M-1-j) for j in range(M)]                     # sign of the root of the other factors
    mat = np.array([[(pts[j]**k*W[j]).sum() for k in range(M)] for j in range(M)]); rhs = np.array([-(pts[j]**M*W[j]).sum() for j in range(M)])
    co = np.linalg.solve(mat, rhs); out = []
    for j in range(M):
        g = -sg[j]*(pts[j]**M+sum(co[k]*pts[j]**k for k in range(M)))*W[j]   # du/dtheta
        u = np.array([(g[:i].sum()+g[i]/2) for i in range(n)])*pi/n
        out.append((pts[j], u))
    return out

def union(m, tot, gap):
    l = rng.dirichlet(np.ones(m))*tot; g = rng.exponential(gap, m)*tot+1e-3*tot; S = []; p = 0.
    for a, b in zip(l, g): S.append((p, p+a)); p += a+b
    c = (S[0][0]+S[-1][1])/2
    return [(a-c, b-c) for a, b in S]

def excess(E, Sig):
    le = sum(b-a for a, b in E); ls = sum(b-a for a, b in Sig); de = E[-1][1]-E[0][0]
    n = 24+int(3.5*max(b-a for a, b in Sig)*de); xi, w = nodes(Sig, n); q = np.sqrt(w); d = xi[None, :]-xi[:, None]; A = np.zeros((len(xi),)*2, complex)
    for a, b in E: A += np.exp(1j*pi*(a+b)*d)*(b-a)*np.sinc((b-a)*d)
    Q = np.eye(len(xi))-q[:, None]*A*q; inv = np.linalg.inv(Q); best = -9
    for (x, u), (a, b) in zip(martin(E), E):
        if b-a < 1e-3: continue
        y = np.concatenate([[a], x[5::13], [b]]); uy = np.concatenate([[0.], u[5::13], [0.]])   # grid with both end points, u_E = 0 there
        V = q[:, None]*np.exp(-2j*pi*np.outer(xi, y)); k = np.einsum('ij,ik,kj->j', V.conj(), inv, V).real; best = max(best, (np.log(k)/(2*pi)-ls*uy).max())
    return best

if __name__ == "__main__":
    x, u = martin([(-1.5, 1.5)])[0]; print("check, one interval: error of u_E %.1e" % abs(u-np.sqrt(2.25-x**2)).max())
    mx = 0; mn = 9
    for _ in range(300):
        for _, uu in martin(union(rng.integers(2, 5), 2., rng.choice([.05, .3, 1.]))): mx = max(mx, uu.max()); mn = min(mn, uu.min())
    print("check, 300 random unions with |E| = 2: max u_E = %.4f (bound 1), min u_E = %.1e" % (mx, mn))
    for T in (4, 6, 8):
        r = {'general': [], 'Sigma interval': [], 'E interval': []}
        for k in range(200):
            g = rng.choice([.03, .3, 1.]); E = union(rng.integers(2, 4), 2., g); S = union(rng.integers(2, 4), T/2, g)
            r['general'].append(excess(E, S)); r['Sigma interval'].append(excess(E, [(-T/4, T/4)])); r['E interval'].append(excess([(-1., 1.)], S))
        print("T = %d, 200 random pairs each, largest excess: " % T+", ".join("%s %.3f" % (a, max(b)) for a, b in r.items()))

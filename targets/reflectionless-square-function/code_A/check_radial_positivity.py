# Curated by Paata Ivanisvili
"""Minimization of J_kappa(rho) = int R^s rho . R^{s+kappa} rho drho over non-negative radial densities in R^3
(normalized by (int rho)^3 at fixed support [0,1]).  By Theorem 4(c) of constructor_A.md, J_kappa >= 0 for 1<s<=3, 0<=kappa<2,
s+kappa<3.  This is a consistency check of the sign, not a proof."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np, sys

def field_matrix(s, edges, nq=12):
    # E[i,j] = radial component at midpoint a_i of the field of density 1 on cell j (d=3)
    a = 0.5*(edges[1:]+edges[:-1])
    n = len(a)
    xg, wg = np.polynomial.legendre.leggauss(nq)
    E = np.zeros((n, n))
    for j in range(n):
        lo, hi = edges[j], edges[j+1]
        b = 0.5*(hi-lo)*xg+0.5*(hi+lo)
        w = 0.5*(hi-lo)*wg
        A = a[:, None]
        B = b[None, :]
        c = 1.0/(2*(3-s)*(1-s))
        P = np.abs(A+B)**(3-s)-np.abs(A-B)**(3-s)
        dP = (3-s)*(np.abs(A+B)**(2-s)-np.sign(A-B)*np.abs(A-B)**(2-s))
        val = c*(dP/(A*B)-P/(A**2*B))
        E[:, j] = (val*(4*np.pi*B**2)*w[None, :]).sum(1)
    return a, E

def J_and_grad(g, w, E1, E2):
    F1 = E1@g
    F2 = E2@g
    J = np.sum(w*g*F1*F2)
    grad = w*F1*F2 + E1.T@(w*g*F2) + E2.T@(w*g*F1)
    return J, grad

def minimise(s, kap, n=120, trials=30, iters=4000, seed=0):
    rng = np.random.default_rng(seed)
    edges = np.linspace(0, 1, n+1)
    a, E1 = field_matrix(s, edges)
    a, E2 = field_matrix(s+kap, edges)
    w = 4*np.pi*a**2*(edges[1]-edges[0])
    best = 1e9
    bg = None
    for t in range(trials):
        typ = t % 3
        if typ == 0:
            h = np.abs(rng.normal(size=n))
        elif typ == 1:
            c, wd = rng.uniform(0, 1), rng.uniform(0.02, .5)
            h = np.exp(-((a-c)/wd)**2)+rng.uniform(0, 1)*np.exp(-((a-rng.uniform(0, 1))/rng.uniform(0.02, .5))**2)
        else:
            h = (a**rng.uniform(-1.5, 3))
        h = np.sqrt(h)
        lr = 0.05
        val = None
        for it in range(iters):
            g = h**2
            m = np.sum(w*g)
            J, gr = J_and_grad(g, w, E1, E2)
            f = J/m**3
            gf = gr/m**3-3*J*w/m**4
            gh = 2*h*gf
            step = lr*gh/(np.linalg.norm(gh)+1e-30)*np.linalg.norm(h)
            h2 = h-step
            g2 = h2**2
            f2 = J_and_grad(g2, w, E1, E2)[0]/np.sum(w*g2)**3
            if f2 < f:
                h = h2
                lr = min(lr*1.3, .3)
            else:
                lr *= .5
                if lr < 1e-9:
                    break
        g = h**2
        m = np.sum(w*g)
        f = J_and_grad(g, w, E1, E2)[0]/m**3
        if f < best:
            best, bg = f, g/m
    return a, best, bg

if __name__ == "__main__":
    for s, kap in [(1.2, 0.5), (1.2, 1.2), (1.5, 1.0), (1.5, 1.45), (1.8, 1.15)]:
        a, best, bg = minimise(s, kap, trials=9, iters=1500)
        i = np.argsort(-bg)[:5]
        print(s, kap, "min J/m^3 =", best, " main cells", np.round(a[i], 3), np.round(bg[i], 3), flush=True)

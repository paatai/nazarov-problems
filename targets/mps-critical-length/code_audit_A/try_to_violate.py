"""Curated by Paata Ivanisvili

Attempt to violate Theorem 1 / Corollary 1 of constructor_A.md numerically (not a proof of anything).
R(lambda, a) = int_{-L/2}^{L/2} |sum a_j e(lambda_j t)| dt / sum a_j/j   over 1-separated lambda and a_j >= 0.
 (1) all a_j = 1: fixed families (integers, dilations T, tapered dilations, clusters, random gaps), N up to 4096: R/L should stay away from 0;
 (2) local minimisation (L-BFGS-B, bounds gap_j in [1, gmax], a_j >= 0) of log R from many starts, for growing N;
 (3) the same with phases in |theta_j| <= alpha ;
 (4) control: at alpha = pi/2 and L < 1 the inequality must FAIL: a_j = (-1)^(j-1) binom(n, j-1), lambda_j = j, |f| = (2|sin pi t|)^n.
Quadrature: midpoint rule with at least 12 points per period of the largest frequency; each reported minimum is recomputed on a grid 4 times finer.
"""
import sys, time
import numpy as np
from math import comb
from scipy.optimize import minimize

rng = np.random.default_rng(12345)

def grid(L, span, over=12):
    M = max(400, int(over*L*span)); return (np.arange(M)+.5)*L/M-L/2, L/M

def l1(lam, c, L, over=12, chunk=2_000_000):
    lam = np.asarray(lam, float); t, dt = grid(L, lam[-1]-lam[0]+1, over); lam = lam-lam.mean(); s = 0.0; b = max(1, chunk//len(lam))
    for i in range(0, len(t), b): s += np.abs(np.exp(2j*np.pi*np.outer(t[i:i+b], lam))@c).sum()
    return s*dt

def ratio(lam, c, L, over=12): return l1(lam, c, L, over)/np.sum(np.abs(c)/np.arange(1, len(lam)+1))

def objective(p, N, L, alpha, t, dt):
    g = p[:N-1]; r = p[N-1:2*N-1]; th = p[2*N-1:] if alpha else np.zeros(N); lam = np.concatenate([[0.0], np.cumsum(g)]); w = 1/np.arange(1, N+1)
    ph = np.exp(1j*th); mid = lam[-1]/2; E = np.exp(2j*np.pi*np.outer(t, lam-mid)); f = E@(r*ph); a = np.abs(f)+1e-300; I = a.sum()*dt; S = (r*w).sum()
    u = np.conj(f)/a; T = (u@E)*ph*dt; X = ((u*t)@E)*ph*dt                                             # d int|f| = Re sum (dr_j + i r_j dth_j + 2 pi i t r_j dlam_j) ...
    dr = T.real; dth = (1j*r*T).real; dl = (2j*np.pi*r*X).real                                          # |f| does not depend on the common shift mid
    dg = np.cumsum(dl[::-1])[::-1][1:]
    gr = np.concatenate([dg/I, dr/I-w/S]+([dth/I] if alpha else []))
    return np.log(I/S), gr

def minimise(N, L, alpha, starts, gmax, maxit=300):
    best = (np.inf, None)
    for q in range(starts):
        kind = q % 5
        g = (np.ones(N-1) if kind == 0 else np.full(N-1, min(gmax, 2/L-.05)) if kind == 1 else np.full(N-1, rng.uniform(1, min(2, gmax))) if kind == 2
             else rng.uniform(1, gmax, N-1) if kind == 3 else 1+(gmax-1)*(rng.random(N-1) < .2))
        g = np.clip(g+rng.uniform(0, .05, N-1), 1, gmax); r = rng.uniform(.5, 1.5, N)*np.arange(1, N+1)**(-rng.uniform(0, .5))
        p = np.concatenate([g, r]+([rng.uniform(-alpha, alpha, N)] if alpha else [])); bd = [(1, gmax)]*(N-1)+[(0, None)]*N+([(-alpha, alpha)]*N if alpha else [])
        t, dt = grid(L, gmax*(N-1)+1, 6)
        o = minimize(objective, p, args=(N, L, alpha, t, dt), jac=True, method="L-BFGS-B", bounds=bd, options={"maxiter": maxit, "maxfun": 2*maxit})
        lam = np.concatenate([[0.0], np.cumsum(o.x[:N-1])]); c = o.x[N-1:2*N-1]*(np.exp(1j*o.x[2*N-1:]) if alpha else 1)
        if np.sum(np.abs(c)) == 0: continue
        v = ratio(lam, c, L, 48)
        if v < best[0]: best = (v, (lam, c, kind))
    return best

if __name__ == "__main__":
    t0 = time.time()
    x = np.array([rng.uniform(1, 2, 7), rng.uniform(.5, 1, 7)]).ravel(); x = np.concatenate([x, [.7], rng.uniform(-1, 1, 8)])   # gradient test, N = 8
    t, dt = grid(1.0, 20, 50); f0, g0 = objective(x, 8, 1.0, 1.0, t, dt)
    num = np.array([(objective(x+1e-6*e, 8, 1.0, 1.0, t, dt)[0]-objective(x-1e-6*e, 8, 1.0, 1.0, t, dt)[0])/2e-6 for e in np.eye(len(x))]); print(f"gradient test: max error {np.abs(num-g0).max():.1e}")
    print("(1) a_j = 1: R/L for N = 16, 64, 256, 1024, 4096")
    for L in (1.0, .5, .1):
        fam = {"integers": lambda N: np.arange(N)*1.0, "dilation 1.5/L": lambda N: 1.5/L*np.arange(N), "dilation 1.97/L": lambda N: 1.97/L*np.arange(N),
               "tapered 2/L": lambda N: np.cumsum(np.maximum(1, 2/L*(1-2/(np.minimum(np.arange(N), N-1-np.arange(N))+3.0)))), "random gaps [1,2]": lambda N: np.cumsum(rng.uniform(1, 2, N)),
               "clusters": lambda N: np.cumsum(np.where(rng.random(N) < .1, rng.uniform(1, 9, N), 1.0))}
        for nm, fn in fam.items(): print(f"  L={L:4} {nm:18s}", *[f"{ratio(fn(N), np.ones(N), L)/L:.3f}" for N in (16, 64, 256, 1024, 4096) if L*fn(N)[-1] < 12000], flush=True)
    for al in (0.0, 1.2):
        print(f"({2 if al == 0 else 3}) minimisation over gaps in [1,gmax], a_j >= 0, |arg a_j| <= {al}: min R/(L cos alpha)")
        for L, gmax in ((1.0, 3.0), (.5, 5.0), (.2, 11.0)):
            for N, st in ((2, 5), (4, 10), (8, 10), (16, 10), (32, 5), (64, 5)):
                v, (lam, c, kind) = minimise(N, L, al, st, gmax); g = np.diff(lam)
                print(f"  L={L:4} N={N:3d}: {v/L/np.cos(al):.4f}   start type {kind}, gaps {g.min():.2f}..{g.max():.2f} median {np.median(g):.2f}, nonzero a_j {np.sum(np.abs(c) > 1e-6*np.abs(c).max())}   [{time.time()-t0:.0f}s]", flush=True)
    print("(4) control, alpha = pi/2: a_j = (-1)^(j-1) binom(n,j-1), lambda_j = j")
    for L in (1.0, .9, .5):
        out = []
        for n in (4, 8, 16, 32):
            c = np.array([(-1)**i*comb(n, i) for i in range(n+1)], float); t, dt = grid(L, n+1, 400); I = np.sum((2*np.abs(np.sin(np.pi*t)))**n)*dt; out.append(f"{I/np.sum(np.abs(c)/np.arange(1, n+2)):.2e}")
        print(f"  L={L}: R for n = 4, 8, 16, 32:", *out)

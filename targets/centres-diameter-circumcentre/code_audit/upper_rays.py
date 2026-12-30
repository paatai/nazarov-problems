# Curated by Paata Ivanisvili
"""Upper bound for h_{m,d} (floating point): T symmetric after Steiner symmetrisations; H = D_m T(centre).  In Q_0 = {w_0 >= w_i} use rays from p_0 through (q,sigma), q in the far boundary {w_0 = w_1 >= w_k}, (p,tau) = (p_0+t(q-p_0), t sigma):
J = int (F^(N+1)/(N+1)-g F^N/N) = const E_q int sigma^(N-1) t*^d (t* sigma/(d+1)-g/d) dsigma,  t* = exit parameter.  The pyramid over P with apex height H forces t* = 1 for sigma <= H(m+1) min q_k; for larger sigma
the term is at most max(0, value at t_up), t_up = min(1, H/sigma, exit from the unit ball).  If the bound is <= 0 for all H in [(d+1)g/d, 1], then h_{m,d} <= g/D_m."""
import numpy as np
from scipy.stats import qmc
from scipy.optimize import brentq
gx, gw = np.polynomial.legendre.leggauss(24)
def far(m, k, seed=3):                                                                          # uniform points q of {q_0 = q_1 >= q_k}
    if m == 2: x = (gx+1)/2; x = np.r_[x/2, .5+x/2]; a = 1/3+x/6; return np.c_[a, a, 1-2*a], np.r_[gw, gw]/4
    u = np.sort(qmc.Sobol(m-1, seed=seed).random(1<<k), axis=1); v = np.diff(np.c_[np.zeros(len(u)), u, np.ones(len(u))], axis=1)                           # v uniform on the (m-1)-simplex; q = (v_0/2, v_0/2, v_1, ...)
    q = np.c_[v[:, :1]/2, v[:, :1]/2, v[:, 1:]]; q = q[(q[:, 1:2] >= q[:, 2:]-1e-15).all(1)]; return q, np.full(len(q), 1/len(q))
def J(m, d, g, H, Q, W, ns=60):
    N = d-m; D2 = 2+2/m; mu = Q.min(1); low = H*(m+1)*mu; r2 = D2*((Q[:, 1:]**2).sum(1)+(Q[:, 1:].sum(1))**2)/2; lin = D2*Q[:, 1:].sum(1)                       # |q-p_0|^2 and 2<p_0,p_0-q>
    a = low**(N+1)/((N+1)*(d+1))-g*low**N/(N*d)*1.
    top = 40.; tot = a.copy(); br = [low, np.maximum(low, H), np.maximum(low, 2*H), np.maximum(low, 5*H), np.maximum(low, 14*H), np.maximum(low, top)]
    for lo, hi in zip(br[:-1], br[1:]):
        for k in range(ns):
            for x, w in ((k+.5-.5/np.sqrt(3), .5), (k+.5+.5/np.sqrt(3), .5)):
                s = lo+(hi-lo)*x/ns; t = np.minimum(np.minimum(1., H/s), lin/(r2+s*s)); tot += (hi-lo)/ns*w*s**(N-1)*np.maximum(0, t**d*(t*s/(d+1)-g/d))
    return (W*tot).sum()
def bound(m, d, k=11):
    Q, W = far(m, k); D = np.sqrt(2+2/m)
    def worst(g): e = (d+1)*g/d; Hs = np.linspace(min(e, 1), 1, 25); v = [J(m, d, g, H, Q, W) for H in Hs]; i = int(np.argmax(v)); return v[i], Hs[i]
    lo, hi = .8*np.sqrt(m/(2*(m+2)))*(d-m)/(d-m+1)*D, min(d/(d+1), np.sqrt(m/(2*(m+1)))*(d-m)/(d-m+1)*D)
    for _ in range(18): mid = (lo+hi)/2; pos = worst(mid)[0] > 0; lo, hi = (mid, hi) if pos else (lo, mid)
    return hi/D, worst(lo)[1]
if __name__ == "__main__":
    for m, d in ((2, 3), (2, 4), (2, 5), (2, 6), (2, 7), (2, 8), (3, 4), (3, 5), (3, 6), (3, 7), (3, 8), (4, 8), (3, 9), (4, 9), (4, 11), (5, 11)): b, H = bound(m, d); print("h_{%d,%d} <= %.5f (worst H = %.3f)"%(m, d, b, H), flush=True)

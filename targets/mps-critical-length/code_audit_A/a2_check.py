"""Curated by Paata Ivanisvili

Attempt to violate the statements of constructor_A2.md numerically (evidence only).  f(t) = sum_j r_j e^{i theta_j} e(lambda_j (t - tau_{i(j)})), r_j >= 0, on I = [-1/2,1/2].
 T2: dyadic blocks with random centres |tau_i| <= 1/4 and opposite or random directions theta_i;     weights 1/j
 T5: one measure mu = delta_tau + delta_{-tau}, real a_k with the sign of cos(2 pi lambda_k tau), only k with |2cos| >= 1/2;   weights 1/j (fixed random gaps)
 T3: one centre tau = 1/2, sector |theta_j| <= 1, gaps up to 30;                                      weights 1/(1+lambda_j-lambda_1)
 P5: real r_j of any sign, tau = 1/2, 1/4, 1/10 and, for comparison, tau = 0 (the open case);           weights 1/j
Local minimisation (L-BFGS-B) over r (and over the gaps in [1, gmax] when they are free) of int_I |f| / sum w_j |r_j|;  minima recomputed on a grid 6 times finer.
"""
import time
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(11)

def value(g, r, th, tau, wt, over):
    lam = np.concatenate([[0.0], np.cumsum(g)]); M = max(400, int(over*(lam[-1]+2))); t = (np.arange(M)+.5)/M-.5; s = t[:, None]-tau[None, :]
    E = np.exp(2j*np.pi*s*lam[None, :]+1j*th[None, :]); f = E@r; w = 1/np.arange(1, len(r)+1) if wt == "rank" else 1/(1+lam); return np.abs(f).mean()/np.sum(w*np.abs(r)), lam, s, E, f, w, M

def obj(x, N, th, tau, wt, gfree, g0, signed):
    g = x[:N-1] if gfree else g0; r = x[-N:]; v, lam, s, E, f, w, M = value(g, r, th, tau, wt, 6); a = np.abs(f)+1e-300; u = np.conj(f)/a; I = a.mean(); S = np.sum(w*np.abs(r))
    dr = (u@E).real/M/I-w*(np.sign(r) if signed else 1)/S; out = [dr]
    if gfree:
        dl = ((u[:, None]*E*s).sum(0)*2j*np.pi*r).real/M/I
        if wt != "rank": dl = dl+w**2*np.abs(r)/S
        out = [np.cumsum(dl[::-1])[::-1][1:], dr]
    return np.log(v), np.concatenate(out)

def best(N, make, wt, gmax, starts, signed=False, gfree=True):
    b = np.inf
    for q in range(starts):
        g0 = np.clip(rng.uniform(1, min(2.2, gmax), N-1) if q % 2 else np.full(N-1, 1.7)+rng.uniform(-.1, .1, N-1), 1, gmax)
        if wt != "rank": g0 = np.clip(g0*np.exp(rng.exponential(1.0, N-1)*(rng.random(N-1) < .3)), 1, gmax)
        th, tau, keep = make(N, np.concatenate([[0.0], np.cumsum(g0)])); r0 = rng.uniform(.5, 1.5, N)*(np.where(rng.random(N) < .5, -1, 1) if signed else 1)*keep
        x0 = np.concatenate([g0, r0]) if gfree else r0; bd = ([(1, gmax)]*(N-1) if gfree else [])+[((None, None) if signed else (0, None)) if k else (0, 0) for k in keep]
        o = minimize(obj, x0, args=(N, th, tau, wt, gfree, g0, signed), jac=True, method="L-BFGS-B", bounds=bd, options={"maxiter": 250})
        r = o.x[-N:]
        if np.sum(np.abs(r)) > 0: b = min(b, value(o.x[:N-1] if gfree else g0, r, th, tau, wt, 36)[0])
    return b

def dy(N): return np.floor(np.log2(np.arange(1, N+1))).astype(int)

if __name__ == "__main__":
    t0 = time.time(); on = lambda N: np.ones(N, bool)
    def t2(N, lam): m = dy(N); c = rng.uniform(-.25, .25, m.max()+1); d = np.pi*(np.arange(m.max()+1) % 2) if rng.random() < .5 else rng.uniform(0, 2*np.pi, m.max()+1); return d[m], c[m], on(N)
    def t5(N, lam): c = 2*np.cos(2*np.pi*lam*.2); return np.pi*(c < 0), np.zeros(N), np.abs(c) >= .5
    def t3(N, lam): return rng.uniform(-1, 1, N), np.full(N, .5), on(N)
    def p5(tau): return lambda N, lam: (np.zeros(N), np.full(N, tau), on(N))
    for N in (8, 16, 32, 64):
        row = [("T2", best(N, t2, "rank", 3.0, 8)), ("T5", best(N, t5, "rank", 3.0, 8, gfree=False)), ("T3", best(N, t3, "freq", 30.0, 6))]+[(f"P5 tau={x}", best(N, p5(x), "rank", 3.0, 8, signed=True)) for x in (.5, .25, .1, 0.0)]
        print(f"N={N:3d}: "+"  ".join(f"{a}: {b:.4f}" for a, b in row)+f"   [{time.time()-t0:.0f}s]", flush=True)

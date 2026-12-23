# Finite-r bracket for log P{n(r) >= m} (m > r^2) and log P{n(r) <= m} (m < r^2), written from the
# STATEMENTS of the lemmas of constructor_A.md (own code):
#   upper:  P <= exp(1-e^{2u}/2) + min_M exp(-2Ms+M) (1+2s)^M / det Gamma_M,  s = s_0-u,
#           det Gamma_M = prod_l M*sum_{k=l mod M} lambda_k   (circulant, computed exactly)
#   lower:  P >= P(Omega_m) = e^{-1} prod_{k != m} (1-exp(-t_k^2)),  t_k^2 = lambda_m/(16 (k-m)^4 lambda_k)
# Everything is divided by the claimed leading term (2/3) b^3/r^2, b = |m-r^2|.
import numpy as np, sys
from scipy.special import gammaln, xlogy

def loglam(k, r):
    return -r*r + 2*k*np.log(r) - gammaln(k+1.0)

def psi(x):
    return xlogy(x, x) - x + 1

def log_lower(r, m):
    r2 = r*r; b = abs(m-r2)
    K = int(6*b + 60*r + 200)
    k = np.arange(max(0, int(r2)-K), int(r2)+K+1, dtype=float)
    k = k[k != m]
    lt = loglam(float(m), r) - np.log(16.) - 4*np.log(np.abs(k-m)) - loglam(k, r)   # log t_k^2
    t2 = np.exp(np.minimum(lt, 7.0))
    with np.errstate(divide="ignore"):
        val = np.where(lt < -30, lt, np.log(-np.expm1(-t2)))
    # the omitted k have t_k^2 astronomically large (checked by the values at the ends)
    assert (lt[0] > 5 or k[0] <= 1) and lt[-1] > 5, (lt[0], lt[-1])
    return -1 + val.sum()

def logdetGamma(r, M):
    r2 = r*r
    reps = max(3, int(np.ceil(80*r/M)) | 1)
    c = int(round(r2))
    lo = c - (reps*M)//2
    k = np.arange(lo, lo+reps*M, dtype=float)
    ll = np.where(k >= 0, loglam(np.maximum(k, 0.), r), -np.inf).reshape(reps, M)
    mx = ll.max(axis=0)
    return np.sum(np.log(M) + mx + np.log(np.exp(ll-mx).sum(axis=0)))

def log_lemma3(r, s, M):
    return -2*M*s + M + M*np.log(1+2*s) - logdetGamma(r, M)

def best_lemma3(r, s):
    # crude search over M (the bound is valid for every M)
    M0 = 2*r*np.sqrt(2*s)
    best = (0.0, 0)
    for f in np.linspace(0.3, 1.3, 41):
        M = max(1, int(f*M0))
        v = log_lemma3(r, s, M)
        if v < best[0]: best = (v, M)
    return best

def log_upper(r, m):
    s0 = 0.5*r*r*psi(m/(r*r))
    best = 0.0; arg = None
    for u in np.array([0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 2.5, 3.0])*np.log(r):
        s = s0-u
        if s < 1: continue
        a = 1-np.exp(2*u)/2
        v, M = best_lemma3(r, s)
        t = np.logaddexp(a, v)
        if t < best: best, arg = t, (u/np.log(r), M, s)
    return best, arg

if __name__ == "__main__":
    print("alpha delta     r        b   sign  s_0      lower/lead  upper/lead   Sigma_Q/lead   (all -> 1)")
    for alpha in (1.2, 1.3333333333, 1.5, 1.8):
        for delta in (1.0,):
            for r in (30., 100., 300., 1000., 3000., 10000.):
                b = delta*r**alpha
                if b > 0.45*r*r or b > 4.1e6: continue
                for sg in (+1, -1):
                    m = (np.floor(r*r+b)+1) if sg > 0 else (np.ceil(r*r-b)-1)
                    bb = abs(m-r*r); lead = 2*bb**3/(3*r*r)
                    L = log_lower(r, m); U, arg = log_upper(r, m)
                    Q = r*r*psi(m/(r*r))
                    K = int(3*bb+10*r); k = np.arange(max(0, int(r*r)-K), int(r*r)+K+1, dtype=float)
                    SQ = np.maximum(Q - r*r*psi(k/(r*r)), 0).sum()
                    print(f"{alpha:5.3f} {delta:4.1f} {r:8.0f} {bb:9.0f}  {'+' if sg>0 else '-'}  {Q/2:9.2f}   {-L/lead:9.4f}   {-U/lead:9.4f}   {SQ/lead:9.4f}   {arg}", flush=True)

# Curated by Paata Ivanisvili
# Audit of Part B, Consequence 1: sum |c_j| <= 2^{N/m} exp(m^{-1} int_F log|f|), |F| = m, f with N+1 integer frequencies.
# For given m the worst F is the sublevel set of |f| of measure m. rho = (LHS/RHS)^{1/N} must be <= 1.
# The integral of log|f| is computed on a grid; the grid is shifted by random amounts and averaged, because a zero of f on a
# grid point gives a wrong (too small) mean of log|f| (a first run without shifts produced the artefact rho = 1.0095 at m = 1).
import numpy as np
from math import log, exp, pi, comb
from scipy.optimize import minimize, brentq
rng = np.random.default_rng(7)
def meanlog(c, freq, m, M, th):
    a = np.zeros(M, complex); a[np.array(freq) % M] = c*np.exp(2j*pi*np.array(freq)*th/M)
    L = np.sort(np.log(np.maximum(np.abs(np.fft.fft(a)), 1e-300)))
    return L[:int(round(m*M))].mean()
def rho(c, freq, m, M, shifts):
    N = len(freq)-1
    I = np.mean([meanlog(c, freq, m, M, th) for th in shifts])
    return exp((log(np.abs(c).sum()) - I)/N)/2**(1/m)
def cl2(x, K=100000):
    k = np.arange(1, K+1); return np.sum(np.sin(k*x)/k**2)
print("binomial (1+z)^N, exact base 2^{1-1/m} exp(Cl_2(pi m)/(pi m)):")
for m in (1.0, 0.9, 0.75, 0.5, 0.3, 0.1): print("  m=%.2f  %.6f" % (m, 2**(1-1/m)*exp(cl2(pi*m)/(pi*m))))
best = {}
for m in (0.9, 0.75, 0.5, 0.3, 0.155, 0.1):
    b = 0
    for t in range(300):
        N = int(rng.integers(1, 9)); D = int(rng.integers(N, 60))
        freq = np.sort(rng.choice(D+1, N+1, replace=False))
        c = (rng.normal(size=N+1)+1j*rng.normal(size=N+1))*np.exp(rng.normal(size=N+1)*rng.integers(0, 3))
        b = max(b, rho(c, freq, m, 2048, (0.5,)))
    best[m] = b
print("random sparse polynomials (N<=8, degree<=60), max rho:", {k: round(v, 4) for k, v in best.items()}, flush=True)
fine = rng.random(8)
for m in (0.9, 0.75, 0.5, 0.3):
    b = 0; arg = None
    for t in range(8):
        N = int(rng.integers(2, 5)); D = int(rng.integers(N, 14))
        freq = np.sort(rng.choice(D+1, N+1, replace=False)) if t % 2 else np.arange(N+1)
        x0 = rng.normal(size=2*N+2); sh = rng.random(3)
        g = lambda x: -rho(x[:N+1]+1j*x[N+1:], freq, m, 256, sh)
        r = minimize(g, x0, method="Nelder-Mead", options=dict(maxiter=1200, xatol=1e-6, fatol=1e-8))
        x = r.x; c = x[:N+1]+1j*x[N+1:]; val = rho(c, freq, m, 2**14, fine)
        if val > b: b = val; arg = (N, freq.tolist(), np.round(np.abs(c)/np.abs(c).max(), 3).tolist())
    print("local search m=%.2f  max rho = %.5f  at" % (m, b), arg, flush=True)
w = 0; w1 = 0
for t in range(1500):   # m = 1: exact, Mahler measure from the roots
    N = int(rng.integers(1, 9)); D = int(rng.integers(N, 60))
    freq = np.sort(rng.choice(D+1, N+1, replace=False))
    c = (rng.normal(size=N+1)+1j*rng.normal(size=N+1))*np.exp(rng.normal(size=N+1)*rng.integers(0, 3))
    p = np.zeros(D+1, complex); p[freq] = c
    p = np.trim_zeros(p[::-1], 'f'); r = np.roots(p); M = abs(p[0])*np.prod(np.maximum(1, np.abs(r)))
    w = max(w, max(abs(c[j])/(comb(N, j)*M) for j in range(N+1))); w1 = max(w1, (np.abs(c).sum()/M)**(1/N)/2)
print("m=1 exact (roots), 1500 random sparse polynomials: max |c_j|/(C(N,j)M(f)) = %.6f, max rho = %.6f" % (w, w1))
print("2^{1/m} = 16e/(pi m) at m = %.5f" % brentq(lambda m: log(2)/m - log(16*exp(1)/(pi*m)), 0.05, 0.5))
print("8 log 2 = %.5f, 4 log 2 = %.5f" % (8*log(2), 4*log(2)))

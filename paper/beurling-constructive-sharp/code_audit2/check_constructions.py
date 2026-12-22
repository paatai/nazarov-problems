# Curated by Paata Ivanisvili
# Numerical run of the constructions in Theorem 1(b) and Theorem 5 for lambda_n = 5 sqrt(n/n_0) (evidence only).
import numpy as np
from scipy.stats import binom
from math import log, exp, pi, e, ceil, sqrt

def lengths(m, n0, nmax):                    # a_j = e/xi_j, xi_j = first n>=n0 with M(n)=ceil(2 m_n+3 log n) >= j
    a, prev, n = [], 0, n0
    while n < nmax:
        M = ceil(2*m(n)+3*log(n))
        a += [e/n]*(M-prev); prev = max(M, prev)
        # jump to the next n at which M increases (bisection; M is nondecreasing)
        lo, hi = n, 2*n
        while ceil(2*m(hi)+3*log(hi)) <= prev: lo, hi = hi, 2*hi
        while hi-lo > 1:
            mid = (lo+hi)//2
            if ceil(2*m(mid)+3*log(mid)) <= prev: lo = mid
            else: hi = mid
        n = hi
    return np.array(a)

def ghat(a, K):                              # 2 pi * ghat(k), k=0..K
    k = np.arange(K+1); out = np.ones(K+1)
    for aj in a: out *= np.sinc(aj*k/pi)
    return out

def synth(c, G):                             # sum_{|k|<=K} c_k e^{ikx}/(2 pi) on a grid of G points
    s = np.zeros(G); s[:len(c)] = c
    return (2*np.fft.fft(s).real - c[0])/(2*pi)

# ---- Theorem 1(b), Lambda = infinity ----------------------------------------------------------------------
n0 = 400; lam = lambda n: 5*sqrt(n/n0)
S = sum(min(lam(n), n)/n**2 for n in range(n0, 2_000_000)) + 10/sqrt(n0*2e6)
a = lengths(lam, n0, 1e9); K = 6000; c = ghat(a, K); G = 2**15; g = synth(c, G); x = 2*pi*np.arange(G)/G; x = (x+pi) % (2*pi)-pi
nrm = np.abs(g).max(); out = np.abs(x) >= pi/2
tail = np.cumsum(np.abs(c[::-1]))[::-1]/pi    # tail[n+1] = sum_{|k|>n}|ghat(k)|
okE = all(tail[n+1]/nrm <= exp(-lam(n)) for n in range(n0, 5000))
print('Thm 1(b): S(inf)=%.4f <= 0.1, sigma=%.4f < pi/2, ||g||=%.4f >= 1/pi, max|f| on |x|>=pi/2: %.1e, E_n bound ok: %s' % (S, a.sum(), nrm, np.abs(g[out]).max()/nrm, okE))

# ---- Theorem 5, A=2, B=3, Lambda_1=10 ---------------------------------------------------------------------
n0 = 4000; lam = lambda n: 5*sqrt(n/n0); B = 3; L1 = 10.0
S1 = sum(min(lam(n), L1, n)/n**2 for n in range(n0, 4_000_000)) + L1/4e6
n0p = ceil(n0/2); lamp = lambda n: B*lam(max(n, n0)); mm = lambda n: min(lamp(n), B*L1)
Sp = sum(min(mm(n), n)/n**2 for n in range(n0p, 4_000_000)) + B*L1/4e6
a = lengths(mm, n0p, 1e13); N = next(n for n in range(n0p, 10**6) if lamp(n) > B*L1)
c = ghat(a, N-1); G = 2**17; g1 = synth(c, G); x = 2*pi*np.arange(G)/G; x = (x+pi) % (2*pi)-pi
f0 = g1/np.abs(g1).max(); out = np.abs(x) >= pi/2
m = ceil(8*B*L1); k = m//4; y = np.cos(x/2)**2; q = binom.sf(k-1, m, y); omq = binom.cdf(k-1, m, y)
F = f0*q; nF = np.abs(F).max(); f = F/nF
fh = np.abs(np.fft.fft(f))/G; t = np.cumsum((2*fh[:G//2])[::-1])[::-1]
worst = max(log(max(t[n+1], 1e-300)) + lam(n) for n in range(n0, 40000, 7))
print('Thm 5: S(Lam1)=%.5f <= c(A)=%.5f, S1prime=%.4f <= min(0.1, 9B S)=%.4f, deg f0 <= %d, m=%d, k=%d' % (S1, 1/(100*B), Sp, min(0.1, 9*B*S1), N-1, m, k))
print('   max|f0| outside: %.1e (e^-30=%.1e; rounding 1e-16), max|f0(1-q)|=%.1e, ||F||=%.6f' % (np.abs(f0[out]).max(), exp(-30), np.abs(f0*omq).max(), nF))
print('   max over n of log(bound of E_n(f)) + lambda_n = %.2f (must be <= 0)' % worst)
tt = np.geomspace(1e-12, pi/2, 200001); lq = binom.logsf(k-1, m, np.sin(tt/2)**2)
ok = True
for Lam in np.geomspace(5, 700, 60):
    meas = pi if Lam <= L1 else 2*tt[np.searchsorted(lq + log(2) - B*L1, -Lam)-1]
    ok &= meas >= exp(-Lam/L1)
print('   |L_Lambda(f)| >= exp(-Lambda/Lambda_1) for 60 values of Lambda in [5,700]:', bool(ok))

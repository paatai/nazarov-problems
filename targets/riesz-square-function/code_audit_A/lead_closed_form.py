# Curated by Paata Ivanisvili
"""Hostile audit A, script 8: one explicit null form for the bad pairs (numerical evidence, NOT a proof).

Take in lead_null_forms.py the single null form u=0, v=1, w=(s-1)/2 with weight c=1.  Then (exact algebra, checked below)
   multiplier of B_x - N_lam  =  2 tau C(s-1) Im[ G Z ],
   G = Gam(x+H-1+i eta) Gam(x-i eta) / [ Gam(x+H+N+i eta) Gam(x+N+1-i eta) ],
   Z = (x+H-1+i eta)(x+N-i eta) + (x-i eta)(x+H+N-1+i eta) - N(H-2),
x=(l-1)/2, H=(s+1)/2, N=(d-s+1)/2, eta=tau/2, C(b)=pi^{d/2}Gam((d-b)/2)/Gam(b/2).
arg G = theta_l(s-2,d) (the phase of Theorem 1 for the pair (s-2,d)).  Positivity <=> phi_l := arg G + arg Z in (0,pi) mod 2pi.
Near tau=0, l=0 the slope of phi_0 is  kappa = 2 + 2/(d-s) - D_G,  D_G = Psi(3/2)+Psi((d+1)/2)-Psi(s/2)-Psi((d-s)/2),
so for every bad pair (D_G<0) the critical direction of Theorem 1 becomes positive.
At large tau: phi_l ~ (H-1)N/eta > 0.
"""
import numpy as np, time, sys
sys.path.insert(0, '.')
from scipy.special import loggamma, digamma
from lead_null_forms import T, cyc

def A(a, e): return loggamma(a+1j*e).imag

def phase(s, d, l, e):
    H = (s+1)/2; N = (d-s+1)/2; x = (l-1)/2
    th = A(x+H-1, e)-A(x, e)-A(x+H+N, e)+A(x+N+1, e)
    Z = (x+H-1+1j*e)*(x+N-1j*e)+(x-1j*e)*(x+H+N-1+1j*e)-N*(H-2)
    ph = np.mod(th+np.angle(Z)+np.pi, 2*np.pi)-np.pi          # in (-pi, pi]
    return ph

def check_closed_form():
    w = 0
    for s, d in [(4.3, 9), (6., 12), (8.7, 20), (7.5, 15)]:
        H = (s+1)/2; N = (d-s+1)/2
        for l in (0, 1, 2, 5, 9):
            e = np.array([0.03, 0.6, 3.0, 11.0, 40.0]); x = (l-1)/2
            tot = T(0, H, 0, l, e, s, d)+cyc(0., 1.0, H-1, l, e, s, d)
            C = np.pi**(d/2)*np.exp(loggamma((d-s+1)/2)-loggamma((s-1)/2)).real
            G = np.exp(loggamma(x+H-1+1j*e)+loggamma(x-1j*e)-loggamma(x+H+N+1j*e)-loggamma(x+N+1-1j*e))
            Z = (x+H-1+1j*e)*(x+N-1j*e)+(x-1j*e)*(x+H+N-1+1j*e)-N*(H-2)
            w = max(w, np.max(np.abs(C*(G*Z).imag/tot-1)))
    print("closed form against T(0,H;0)+cyc(0,1,H-1): largest relative difference %.1e" % w)

if __name__ == "__main__":
    t0 = time.time(); check_closed_form()
    e = np.concatenate([np.geomspace(1e-4, 1e-2, 20), np.linspace(0.011, 6, 600), np.geomspace(6.05, 2e4, 300)])
    ls = list(range(0, 61))+[80, 120, 200, 400]
    print("max and min of phi_l/pi over l<=400, 1e-4<=eta<=2e4, for the bad pairs (step 0.05 in s, and the integers):")
    for d in range(12, 26):
        sd = None
        f = lambda s: digamma(1.5)+digamma((d+1)/2)-digamma(s/2)-digamma((d-s)/2)
        lo, hi = 3.0, d/2
        if f(d/2) >= 0: print("d=%d: no bad pairs" % d); continue
        for _ in range(60):
            m = (lo+hi)/2
            if f(m) > 0: lo = m
            else: hi = m
        ss = sorted(set(list(np.arange(lo+0.01, d/2+1e-9, 0.05))+[n for n in range(4, d) if lo < n <= d/2]))
        mx = -9; mn = 9; arg = None
        for s in ss:
            for l in ls:
                p = phase(s, d, l, e)
                if p.max() > mx: mx = p.max(); arg = (round(s, 2), l, float(e[np.argmax(p)]))
                mn = min(mn, p.min())
        k = [2+2/(d-s)-(-f(s)) for s in ss]
        print("d=%2d s_d=%.4f: %3d values of s, max phi/pi = %.4f (at s=%s, l=%d, eta=%.3g), min phi/pi = %.2e, min slope kappa = %.3f  (%.0f s)"
              % (d, lo, len(ss), mx/np.pi, arg[0], arg[1], arg[2], mn/np.pi, min(k), time.time()-t0), flush=True)

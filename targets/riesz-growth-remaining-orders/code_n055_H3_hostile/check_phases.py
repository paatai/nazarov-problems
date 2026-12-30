# Curated by Paata Ivanisvili
# Phases theta_l of Lemma 3.1 of the third report of constructor H (N055): exponents s-kappa_R and s, kappa_R = 2-2e.
# theta_l = A(a_l+M)+A(a_l+N)-A(a_l)-A(a_l+M+N), A(u) = Im log Gamma(u+i eta), a_l = (l-e)/2, M = (s-1)/2+e, N = (d+1-s)/2.
import numpy as np
from scipy.special import loggamma
eta = np.concatenate([np.logspace(-7, 5, 4801)])
def A(u): return loggamma(u + 1j*eta).imag
def phases(d, s, e, lmax=60):
    M = (s-1)/2+e; N = (d+1-s)/2
    lo = 1e9; hi = 1e9; mx = -1
    for l in range(lmax+1):
        a = (l-e)/2
        if e == 0 and l == 0: a = 1e-300
        th = A(a+M)+A(a+N)-A(a)-A(a+M+N)
        w = np.minimum(eta, 1.0)
        lo = min(lo, np.min(th/np.minimum(eta, 1/eta)*1.0))
        if l == 0: mg = np.min((np.pi-th)/w)
        else: mg = np.min(np.pi-th)
        hi = min(hi, mg); mx = max(mx, np.max(th[eta > 1e-2] if l == 0 else th))
    return lo, hi, mx
def C(d, s): return s <= 5 or s >= d-3 or d <= 15
if __name__ == "__main__":
    print("d s | e=0: max S_l/pi | largest e in the list with 0<theta_l<pi, margin min (pi-theta_0)/min(eta,1)")
    es = [0.25, 0.2, 0.15, 0.1, 0.05, 0.02, 0.01, 0.005, 0.002, 0.001]
    for d in [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 20, 30, 50, 100, 300, 1000]:
        ss = sorted(set([3.05, 3.5, 3.95, 4.05, 4.5, 4.95, 5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8, 9.5, 11.5, d-3, d-2.5, d-2, d-1.05]))
        for s in ss:
            if not (3 < s < d-1 and C(d, s)): continue
            _, _, m0 = phases(d, s, 0.0)
            best = None
            for e in es:
                lo, hi, mx = phases(d, s, e)
                if lo > 0 and hi > 0:
                    best = (e, round(lo, 5), round(hi, 5)); break
            print(d, s, "| %.4f" % (m0/np.pi), "|", best)

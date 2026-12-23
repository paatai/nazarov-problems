# Curated by Paata Ivanisvili
# Audit of constructor_A2.md (N180), Theorem B.
#  (1) the bounds m_nk >= 2/3 (k<n), m_nk <= 4^{-(k-n)} (k>n) of 4.3 for spectral measures spread over the intervals I_k, J_n (ratio 16);
#  (2) c_n >= 1/(6 sqrt n), n >= e^3, for the same data (point masses, ratio 16);
#  (3) the example proposed for the sheet, A = diag(1; 2^-k; -2^-n) (ratio 2: NOT covered by the choice of 4.1):
#      c_n >= eta_n ( (1/2) H_{n-1} - log 2 ) >= 1/(8 sqrt n) for n >= 16  [one-line proof in the audit];
#  (4) direct check by quadrature of <x_-(t), f_n> as t -> 0 on a finite interval (0,T_1): limit = delta^2 c_n + O(e^{-T_1/(2|b_n|)}).
import numpy as np
from scipy.integrate import quad
rng = np.random.default_rng(5)

def eta(k): return 1/(np.sqrt(k)*np.log(k+1))

def c_ratio2(n, K):
    k = np.arange(1, K+1, dtype=float); k = k[k != n]
    m = 1/(1+np.exp2(np.clip(k-n, -1000, 1000))+2.0**(-min(n, 1000)))
    return np.sum(eta(k)/(n-k)*m)

if __name__ == "__main__":
    # interlacing a_0>a_1>|b_1|>a_2>|b_2|>..., ratio 16;  log16 of the moduli: a_0:0, a_k:-(2k-1), b_n:-2n
    lo, hi = 1.0, 0.0
    for _ in range(4000):
        n, k = rng.integers(1, 9, 2)
        if n == k: continue
        a0 = rng.uniform(.5, 2, 4); wa0 = rng.dirichlet(np.ones(4))
        ak = 16.0**(-(2*k-1))*rng.uniform(.5, 2, 4); wa = rng.dirichlet(np.ones(4))
        bn = 16.0**(-2*n)*rng.uniform(.5, 2, 4); wb = rng.dirichlet(np.ones(4))
        # m = int w_n E_0 E_k = sum weights 1/(1+|b|/a0+|b|/ak)
        m = sum(wb[p]*wa0[q]*wa[r]/(1+bn[p]/a0[q]+bn[p]/ak[r]) for p in range(4) for q in range(4) for r in range(4))
        if k < n: lo = min(lo, m)
        else: hi = max(hi, m*4.0**(k-n))
    print("(1) min m_nk (k<n) = %.4f (claimed >= 2/3);  max m_nk 4^{k-n} (k>n) = %.4f (claimed <= 1)" % (lo, hi))
    bad = 0
    for n in range(21, 3000):
        k = np.arange(1, 4*n+50, dtype=float); k = k[k != n]
        m = 1/(1+16.0**(np.clip(2*k-1-2*n, -200, 200))+16.0**(-min(2*n, 200)))
        c = np.sum(eta(k)/(n-k)*m); bad += c < 1/(6*np.sqrt(n))
    print("(2) violations of c_n >= 1/(6 sqrt n), 21 <= n < 3000:", bad)
    r = [c_ratio2(n, 4*n+80)*np.sqrt(n) for n in range(16, 3000)]
    print("(3) min of c_n sqrt n over 16 <= n < 3000 (sheet example): %.4f (claimed >= 1/8)" % min(r))
    lb = [eta(n)*(0.5*np.sum(1/np.arange(1, n))-np.log(2)) for n in range(2, 400)]
    print("    c_n - eta_n(H_{n-1}/2 - log 2), minimum over 2 <= n < 400: %.2e (must be >= 0)" % min(c_ratio2(n, 2000)-lb[n-2] for n in range(2, 400)))
    T1 = 0.5; K = 60; k = np.arange(1, K+1, dtype=float)
    for n in (4, 8):
        kk = k[k != n]; w = lambda s: 2.0**n*np.exp(-2.0**n*s)
        g = lambda s: np.exp(-s)*np.sum(eta(kk)/(n-kk)*np.exp(-np.exp2(kk)*s))
        val = quad(lambda s: w(s)*g(s), 0, T1, limit=2000, points=list(2.0**(-np.arange(1, 40))))[0]
        print("(4) n=%d: int_0^T1 w_n g_n = %.8f, c_n = %.8f, exp(-T1 2^n) = %.1e" % (n, val, c_ratio2(n, K), np.exp(-T1*2.0**n)))

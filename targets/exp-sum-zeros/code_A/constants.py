"""Constants for A6/A7, using the concentration inequality P(F >= EF + t) <= exp(-n t^2/(12 L^2)) on U(n), HS metric
(Meckes-Meckes 2013, Corollary 17); 'kappa' = 12 is the cited constant, kappa = 24 a conservative variant.
|Y| is L-Lipschitz with L <= 2 sqrt(n) s, E|Y| <= (2/sqrt 3) s, so P(|Y| > m1 + t) <= exp(-t^2/(4 kappa s^2)).
B1(s) >= E psi(|Y|) (psi(x)=e^x-1-x), B2(s) >= E e^{|Y|}."""
import numpy as np
from scipy.integrate import quad

def bounds(s, kappa=12.0):
    m1 = 2 / np.sqrt(3) * s
    tail = lambda t: 1.0 if t <= m1 else np.exp(-(t - m1) ** 2 / (4 * kappa * s * s))
    B1 = quad(lambda t: (np.exp(t) - 1) * tail(t), 0, m1 + 60 * s * np.sqrt(kappa), points=[m1], limit=400)[0]
    B2 = 1 + quad(lambda t: np.exp(t) * tail(t), 0, m1 + 60 * s * np.sqrt(kappa), points=[m1], limit=400)[0]
    return B1, B2

for kappa in (12.0, 24.0):
    lo, hi = 1e-4, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if bounds(mid, kappa)[0] < 1 else (lo, mid)
    print("kappa=%g  eps_* = %.4f" % (kappa, lo))
    for s in (0.01, 0.02, 0.03, 0.05, 0.07, 0.1):
        B1, B2 = bounds(s, kappa)
        if B1 < 1:
            print("   s=%.3f  B1=%.4f  B2=%.4f  C1=log(B2/(1-B1))=%.4f" % (s, B1, B2, np.log(B2 / (1 - B1))))
# A6' check of the elementary Dirichlet constant: 2 sqrt2 c^2 sqrt(3+24/n) e^{8c^2} < 1 and sqrt(n) >= 16 c
for n in (64, 100, 1000):
    c = 0.29
    print("n=%d c=%.2f value=%.4f  sqrt(n)>=16c: %s" % (n, c, 2*np.sqrt(2)*c*c*np.sqrt(3+24/n)*np.exp(8*c*c), np.sqrt(n) >= 16*c))

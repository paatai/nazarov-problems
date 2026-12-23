# Curated by Paata Ivanisvili
# Theorem 4 (c), third alternative d <= 11: upper bounds for arg k_l(xi) used in the report.
# l >= 1: arg k_l <= Sigma(y) = sum_{i<H, j<D} A(i+j), A(x) = arctan((x+1)/y) - arctan(x/y), H = ceil(h), D = ceil(Delta);
# l = 0: arg k_0 <= pi - arctan(y/|a|) - arctan(y/(a+h)) + sum_{1<=j<D} sum_{i<H} A(a+i+j), a = a_2 in (-1/2,0).
# Direct check: arg k_l(xi) computed with loggamma on a grid for d = 7..11 (continuous branch from xi = 0+).
import numpy as np
from scipy.special import loggamma

y = np.concatenate([np.geomspace(1e-4, 1, 2000), np.linspace(1, 60, 6000)])
A = lambda x: np.arctan((x + 1) / y) - np.arctan(x / y)
for H, D in ((3, 3), (3, 4), (4, 4), (3, 5), (4, 5)):
    S = sum(A(i + j) for i in range(H) for j in range(D))
    print("l>=1: (ceil h, ceil Delta) = (%d,%d): max Sigma = %.4f at y = %.3f, pi - max = %.4f" % (H, D, S.max(), y[S.argmax()], np.pi - S.max()))
worst = -9
for H in (3, 4):
    for D in (3, 4, 5):
        for h in np.linspace(H - 1 + 1e-6, H, 11):
            for a in np.linspace(-0.4999, -1e-4, 41):
                if h + D - 1 > 6.5:
                    continue
                S = np.pi - np.arctan(y / -a) - np.arctan(y / (a + h)) + sum(A(a + i + j) for i in range(H) for j in range(1, D))
                m = (S - np.pi).max()
                if m > worst:
                    worst, w = m, (H, D, h, a, y[(S - np.pi).argmax()])
print("l=0: max over grid of (bound - pi) = %.4f at (H,D,h,a,y) = %s" % (worst, np.round(w, 4)))
xi = np.concatenate([np.geomspace(1e-3, 1, 200), np.linspace(1, 120, 2000)])
mx = (-9,)
for d in range(7, 12):
    for s in np.linspace(3.01, d - 3.02, 20):
        for kap in np.linspace(0.02, min(1.98, d - 3.01 - s), 12):
            if kap <= 0:
                continue
            sig = s + kap / 2
            for l in range(0, 12):
                L = loggamma((l + sig + 1j * xi) / 2) + loggamma((l - 1 + kap / 2 - 1j * xi) / 2) - loggamma((l + d - sig - 1j * xi) / 2) - loggamma((l + d + 1 - kap / 2 + 1j * xi) / 2)
                ph = np.unwrap(L.imag)
                ph0 = np.angle(np.exp(1j * ph[0]))
                ph = ph - ph[0] + (ph0 if ph0 > 0 else ph0 + 2 * np.pi)
                m = ph.max()
                if m > mx[0]:
                    mx = (m, d, s, kap, l)
                if ph.min() <= 0:
                    print("nonpositive phase", d, s, kap, l, ph.min())
print("direct: max arg k_l over grid (d = 7..11, s > 3, s' < d-3) = %.4f (pi = %.4f) at d=%d s=%.3f kappa=%.3f l=%d" % ((mx[0], np.pi) + mx[1:]))

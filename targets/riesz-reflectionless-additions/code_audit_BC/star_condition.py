# Curated by Paata Ivanisvili
# Condition (*): P(l/2+gamma/2; sigma, kappa/2) < pi/2 + T(gamma/2), gamma=(s-1-kappa)/2.
import numpy as np
from phase_checks import P, eta
T = lambda x: np.arctan2(eta, x)

def margin(d, s, kap, L=4):
    sg = (d+1-s)/2; g = (s-1-kap)/2
    m = 10
    for l in range(L):
        m = min(m, (np.pi/2 + T(g/2) - P(l/2+g/2, sg, kap/2, eta)).min())
    return m

# Lemma 2 (i): kappa = 4, s >= 5;  (ii) kappa = (s+1)/2, s >= max(3, d-7)
w1 = min(margin(d, s, 4.0) for d in (7, 8, 12, 20, 40, 80, 200) for s in np.linspace(5, d-1.001, 13))
print("Lemma 2(i): min margin", w1)
w2 = min(margin(d, s, (s+1)/2) for d in (5, 7, 10, 12, 20, 40, 80, 200) for s in np.linspace(max(3, d-7), d-1.001, 13))
print("Lemma 2(ii): min margin", w2)
# is Lemma 2 (ii) sharp?  sigma slightly larger than 4
for d in (30, 60, 200):
    for off in (7, 8, 9, 10, 12, 14):
        s = d-off
        ks = np.arange(s/2+0.05, s-1+1e-9, 0.25)
        good = [k for k in ks if margin(d, s, k, 2) > 0]
        print(f"d={d}, s=d-{off}: largest admissible kappa - s/2 = {max(good)-s/2 if good else None}")
# range d<=37
for d in (20, 25, 30, 34, 35, 36, 37, 38, 39, 40, 42, 45):
    bad = []
    for s in np.arange(8, d-7+1e-9, 0.5):
        ks = np.concatenate([[s/2+0.01, s/2+0.1], np.arange(s/2+0.25, s-1+1e-9, 0.5)])
        if not any(margin(d, s, k, 2) > 0 for k in ks):
            bad.append(float(s))
    print("d =", d, " s in [8,d-7] without admissible kappa>s/2:", bad)

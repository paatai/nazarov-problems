# Curated by Paata Ivanisvili
# constructor_A3.md, Lemma 1: for pairs that are not good, the multipliers b_l(tau) = c tau Im k_l(tau) of the kernel of
# riesz-square-function are negative only for (l, tau) in a compact set.
import numpy as np
from scipy.special import loggamma
def imk(l, t, s, d):
    z = loggamma((l+s+1j*t)/2) + loggamma((l-1-1j*t)/2+0j) - loggamma((l+d-s-1j*t)/2) - loggamma((l+d+1+1j*t)/2)
    return np.sin(z.imag)*np.sign(t)
t = np.concatenate([np.logspace(-3, 1, 400), np.linspace(10, 400, 8000), np.logspace(np.log10(400), 6, 2000)])
for s, d in ((6, 12), (8, 20), (13, 40), (20, 60), (31, 91), (50, 300)):
    L = list(range(0, 200)) + list(range(200, 4000, 20))
    bad = [(l, t[imk(l, t, s, d) <= 0].max()) for l in L if (imk(l, t, s, d) <= 0).any()]
    print(f"s={s} d={d}: largest l with a negative value (l < 4000 tested): {max(b[0] for b in bad)}; largest such tau (< 10^6 tested): {max(b[1] for b in bad):.1f}", flush=True)

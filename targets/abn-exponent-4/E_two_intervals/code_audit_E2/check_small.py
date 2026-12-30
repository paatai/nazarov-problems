# Curated by Paata Ivanisvili
# Two quoted facts: (9.7),(9.8): max_P u <= p/(2 a(r)) (1+C p) for a short interval P at distance r from an interval of length 1-p; Lemma 22: h(x) = x+(1+x^2) arctan x - pi x^2/2 > 0; f_r(p) >= p/4 for large r, all p (Section 17, "Sizes").
import numpy as np
from martin import Martin
a = lambda D: 2*np.sqrt(D*(1+D))/(1+2*D)
for r in (.066, .2, 1., 5., 50.): print(f'r={r}: 2a(r) max_P u / p for p = 1e-4, 1e-3, 1e-2:', [round(Martin([(0, 1-p), (1-p+r, 1+r)]).at(1)[1].max()*2*a(r)/p, 5) for p in (1e-4, 1e-3, 1e-2)])
x = np.exp(np.linspace(-14, 14, 400001)); h = x+(1+x*x)*np.arctan(x)-np.pi*x*x/2; h2 = np.where(x > 1e3, np.pi/2-2/(3*x), h); print('min of h(x)/min(x,1):', (h2/np.minimum(x, 1)).min())
for r in (.1, 1., 10., 100.): print(f'r={r}: min over p of (1/2-max_C u)/p:', round(min((.5-Martin([(0, 1-p), (1-p+r, 1+r)]).at(0)[1].max())/p for p in np.r_[np.linspace(.005, .995, 100)]), 4), '(needed: > 0 uniformly; the text uses 1/4 for large r)')

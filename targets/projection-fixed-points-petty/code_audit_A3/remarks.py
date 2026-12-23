# Curated by Paata Ivanisvili
"""Hostile audit A3: the numbers in Section 7 of the report, and the place where the hypothesis on the segments is sharp."""
import numpy as np
from exact_r4 import Sum, polygon, prism, kappa
rng = np.random.default_rng(3)
reg = lambda k: polygon(k, 0)
def q(L, w): w = np.asarray(w, float); return L.G_lemma4([w], 1.)[0]/L.Phi(w[None])[0], L.G_def([w])[0]/(16*vol(L.A)**2*L.Phi(w[None])[0])
from exact_r4 import vol
for name, a, b in (('two parallelograms', reg(2), reg(2)), ('hexagon + parallelogram', reg(3), reg(2)), ('two hexagons', reg(3), reg(3))):
    L = Sum([a, b]); r = [q(L, np.r_[x*a[0], y*b[0]]) for x, y in ((1, 1), (1, .2), (.3, 1))]
    print('%-26s w in the plane of two generators: Lemma 4 %s | definition, c_L = 16|L|^2: %s' % (name, ' '.join('%.6f' % v[0] for v in r), ' '.join('%.6f' % v[1] for v in r)))
P = prism(3); L = Sum([P, [[1.]]]); r = [L.G_lemma4([np.r_[x*P[3], y]], 1.)[0]/L.Phi(np.r_[x*P[3], y][None])[0] for x, y in ((1, 1), (1, .2), (.3, 1))]
print('hexagonal prism + segment, w in the plane of the two segments: %s' % ' '.join('%.6f' % v for v in r))
b = np.array([[1., 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1]])
print('Lemma 1, m = 3, four segments: e1, e2, e3, e1+e2+e3: %.4f' % (1+kappa(b)), '| other lengths:', ' '.join('%.4f' % (1+kappa(b*np.array([1, 1, 1, s])[:, None])) for s in (.03, .1, .3, 3., 10.)))

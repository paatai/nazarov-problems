# Curated by Paata Ivanisvili
# Order of the second visits predicted by the landscape formula l(c) = beta_c - sum_{c' visited} log|1-c/c'| (next site = smallest value, v constant),
# for the toy parameters of lab_thick_setup.py; and the smallest gain of a layer (B9, Lemma 4 needs p >= P_0, p alpha^2 <= 4).
import numpy as np, itertools, sys
def table(X, al, M, p, D):
    b = np.cos(al / 2); t = 2 * np.arccos(b * np.cos(np.pi * (np.arange(p) + .5) / p)); r = X ** (np.arange(M) - M * 1.0)
    s = [(l, i, r[l] * np.exp(1j * t[i])) for l in range(M) for i in range(p)]
    beta = [-D * l + sum(np.log(abs(1 - c / q[2])) for q in s if q[0] < l) for l, i, c in s]
    vis, order = [], []
    for step in range(M * p):
        val = [(beta[k] - sum(np.log(abs(1 - s[k][2] / s[q][2])) for q in vis), k) for k in range(M * p) if k not in vis]
        val.sort(); order.append((s[val[0][1]][0], s[val[0][1]][1], round(val[1][0] - val[0][0], 2) if len(val) > 1 else None)); vis.append(val[0][1])
    # smallest gain: for all S in layer 0 (not all), min over c in layer 1 of l(c) - y(0,S)
    g = 9e9
    if M > 1:
        for m in range(p):
            for S in itertools.combinations(range(p), m):
                y = min(-sum(np.log(abs(1 - s[k][2] / s[q][2])) for q in S) for k in range(p) if k not in S)
                for k in range(p, 2 * p): g = min(g, beta[k] - sum(np.log(abs(1 - s[k][2] / s[q][2])) for q in S) - y)
    return order, g
for par in ((3, 1.7, 2, 4, 1.), (4, 1.0, 2, 8, 1.), (3, 1.9, 1, 4, 1.)):
    o, g = table(*par); print("X=%g alpha=%g M=%d p=%d D=%g: predicted order (layer.site, margin to the next candidate):" % par, " ".join("%d.%d(%s)" % x for x in o), "| smallest l(c)-y(0,S), c in layer 1: %.2f" % g)

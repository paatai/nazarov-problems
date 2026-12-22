# Curated by Paata Ivanisvili
"""k = 3: two atoms at 1 and -1 with masses (12 +- sqrt 8)/2.  The average of |delta_{<3}|^2 over the measure exceeds the mean square norm (so the one-term
lemma behind constructor_A2.md of semi-one-sided-5, Proposition 5(c), fails), but the minimum over the atoms does not."""
import mpmath as mp
mp.mp.prec = 200
M = mp.mpf(12); r = mp.sqrt(8); m = [(M + r) / 2, (M - r) / 2]; z = [mp.mpf(1), mp.mpf(-1)]
mu = [sum(w * x ** q for w, x in zip(m, z)) for q in range(3)]            # mu^(q) (atoms real)
d = [mp.mpf(1), -2 * mu[1], 2 * mu[1] ** 2 - 2 * mu[2]]; G = sum(x * x for x in d)
p = [sum(d[i] * x ** i for i in range(3)) ** 2 for x in z]
print('G = %s, |p|^2 at the atoms / G = %s, average / G = %s' % (mp.nstr(G, 12), [mp.nstr(x / G, 8) for x in p], mp.nstr(sum(w * x for w, x in zip(m, p)) / M / G, 10)))

# Curated by Paata Ivanisvili
"""Is the lower bound of Prop. 7.1 an equality for several frequencies?  max and min of F - sum D|zeta|^4/(4 sin^2) over random zeta, exact frequencies (no rounding)."""
import numpy as np, itertools, math
from audit_forms import sym, afun, kap, inpi, poly_from_zeros
rng = np.random.default_rng(2)
def F(A, th, z):
    om = list(th) + [-t for t in th]; v = np.concatenate([z, np.conj(z)]); n = len(om); L = 0
    for w in itertools.combinations_with_replacement(range(n), 4):
        if inpi(sum(om[i] for i in w)):
            c = math.factorial(4)
            for i in set(w): c //= math.factorial(w.count(i))
            L += c * sym(A, [om[i] for i in w]) * np.prod([v[i] for i in w])
    T = [(om[i] + om[j] + s * np.pi, kap(s, om[i]) * kap(s, om[j]) * v[i] * v[j]) for i in range(n) for j in range(n) for s in (0, 1)]
    B = []
    for w, c in T:
        for b in B:
            if abs(np.exp(1j * b[0]) - np.exp(1j * w)) < 1e-9: b[1] += c; break
        else: B.append([w, c])
    return 0.5 * L - 0.5 * sum(afun(A, w) * abs(c / 8) ** 2 for w, c in B)
for ths in ([0.7, 1.9], [0.6, 1.2], [np.pi / 3, 2 * np.pi / 3], [np.pi / 4, np.pi / 2], [0.4, 0.8, 1.2], [np.pi / 7, 3 * np.pi / 7, 5 * np.pi / 7], [0.5, 1.1, 2.3]):
    A = poly_from_zeros([(2 * np.cos(t), 2) for t in ths], extra=np.array([1.5, 0.7, 0.4])); d = []
    for _ in range(4):
        z = rng.normal(size=len(ths)) + 1j * rng.normal(size=len(ths)); z /= np.linalg.norm(z)
        D = [2 * np.sin(t) ** 2 * np.polyval(np.polyder(np.polyder(A[::-1])), 2 * np.cos(t)) for t in ths]
        d.append(F(A, ths, z) - sum(a * abs(y) ** 4 / (4 * np.sin(t) ** 2) for a, y, t in zip(D, z, ths)))
    print("angles/pi", np.round(np.array(ths) / np.pi, 4), " max |F - bound| = %.1e" % max(abs(np.array(d))))

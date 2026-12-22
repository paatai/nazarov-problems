# Curated by Paata Ivanisvili
# Remark 1.1 (Theorem 6 without upper bounds for the multiplicities): energies of the periodic models at angles
# and multiplicities that are not covered by Theorem 6.  Expected: E ~ t^6 (alpha), O(t^8) (alpha') in case (a),
# E ~ t^2 s^4 (alpha), O(t^8+s^6) (alpha') in case (b).
from mpmath import mp, mpf
import importlib.util, io, contextlib, os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "formulas_own.py")).read().split("# (1) identity")[0]
exec(src)                                              # only the definitions
mp.dps = 60
wd = lambda m, N: mp.expjpi(-mpf(m) / N)


def E(coef, N, A):
    v = [sum(coef[h] * wd(h * n, N) for h in coef).real for n in range(2 * N)]
    return energy(geronimus(v), A)


for N, l, extra in ((7, 2, [-2, -2, -2, -2]), (5, 2, [2 * mp.cos(3 * pi / 5)] * 4 + [2, 2])):
    th = pi * l / N
    A = roots_poly([2 * mp.cos(th)] * 8 + extra)
    out = []
    for t in (mpf(1) / 200, mpf(1) / 400):
        c3 = -t**3 / (4 * mp.sin(th)**2)
        out.append((n10(E({l: t, -l: t}, N, A) / t**6, 4), n10(E({l: t, -l: t, 3 * l: c3, -3 * l: c3}, N, A) / t**8, 4)))
    print("(a) theta_0=%d pi/%d, mu(x_0)=8, A(2cos 3theta_0)=%s: (E/t^6 for alpha, E/t^8 for alpha') = %s" % (l, N, n10(ev(A, 2 * mp.cos(3 * th)), 4), out))
for N, l, m2, m0 in ((5, 2, 4, 6), (7, 3, 6, 4)):
    th = pi * l / N
    A = roots_poly([mpf(2)] * m2 + [2 * mp.cos(th)] * m0)
    out = []
    for t in (mpf(1) / 200, mpf(1) / 400):
        s = t**mpf('1.25')
        c2 = -t * s * s / (2 * mp.sin(th / 2)**2)
        out.append((n10(E({0: t, l: s, -l: s}, N, A) / (t**2 * s**4), 4), n10(E({0: t, l: s, -l: s, 2 * l: c2, -2 * l: c2}, N, A) / (t**8 + s**6), 4)))
    print("(b) theta_0=%d pi/%d, mu(2)=%d, mu(x_0)=%d: (E/(t^2 s^4) for alpha, E/(t^8+s^6) for alpha') = %s" % (l, N, m2, m0, out))

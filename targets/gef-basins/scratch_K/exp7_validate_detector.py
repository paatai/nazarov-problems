"""Experiment 7: validate the loop / double-edge detector of exp6 on a known double edge.

Use the Taylor polynomial of the pitchfork model g(z) = (z^2+1) exp(-(1/2+delta) z^2 + z^4)
(exp3), which has a degree-2 maximum at 0 with saddles +-sqrt(delta) both joined to +i and -i.
Runs exactly the exp6 pipeline (grid Newton for critical points, classification, tracing both
descending separatrices, loop / double-edge bookkeeping) in a small window.
"""
import sys
import numpy as np
from math import factorial
from gefpoly import Poly

delta = float(sys.argv[1]) if len(sys.argv) > 1 else 0.003
eps = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
pseed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
NT = 90
h2 = -0.5 - delta
# exp(h2 w + w^2), w = z^2
e = np.zeros(NT // 2 + 1)
for n in range(len(e)):
    e[n] = sum(h2 ** j / factorial(j) / factorial((n - j) // 2)
               for j in range(n + 1) if (n - j) % 2 == 0)
cz = np.zeros(NT + 1)
for n in range(len(e)):
    if 2 * n <= NT:
        cz[2 * n] += e[n]
    if 2 * n + 2 <= NT:
        cz[2 * n + 2] += e[n]
P = Poly(np.ones(NT + 1, dtype=complex))
k = np.arange(NT + 1)
# optional asymmetric GEF-type perturbation: c_k += eps * xi_k / sqrt(k!)
prng = np.random.default_rng(pseed)
pert = (prng.standard_normal(NT + 1) + 1j * prng.standard_normal(NT + 1)) / np.sqrt(2)
pert *= np.array([1 / np.sqrt(float(factorial(j))) for j in range(NT + 1)])
P.c = cz.astype(complex) + eps * pert
P.c1 = (P.c * k)[1:]
P.c2 = (P.c * k * (k - 1))[2:]

exact = lambda z: (z ** 2 + 1) * np.exp(h2 * z ** 2 + z ** 4)
for z in ([0.3, 1.0j, 0.8 + 0.8j, 1.2] if eps == 0 else []):
    print('truncation check', z, abs(P.f(z) - exact(z)) / abs(exact(z) + 1e-300))

R0, RMAX = 0.6, 1.8


def crit_points(P, R, h=0.03):
    pts = []
    xs = np.arange(-R - 0.1, R + 0.1, h)
    for x in xs:
        for y in xs:
            z = x + 1j * y
            if abs(z) > R + 0.1:
                continue
            for _ in range(60):
                f, f1, f2 = P.f(z), P.f1(z), P.f2(z)
                F = f1 - np.conj(z) * f
                A = f2 - np.conj(z) * f1
                B = -f
                det = abs(A) ** 2 - abs(B) ** 2
                if det == 0:
                    break
                u = (-F * np.conj(A) + B * np.conj(F)) / det
                z = z + u
                if abs(u) < 1e-14 or abs(z) > R + 2:
                    break
            if abs(z) < R and abs(P.f1(z) - np.conj(z) * P.f(z)) < 1e-9 * (1 + abs(P.f(z))):
                if all(abs(z - p) > 1e-7 for p in pts):
                    pts.append(z)
    return pts


pts = crit_points(P, R0)
sad, mx = [], []
for p in pts:
    f, f1, f2 = P.f(p), P.f1(p), P.f2(p)
    (sad if abs(f2 - np.conj(p) * f1) ** 2 - abs(f) ** 2 > 0 else mx).append(p)
print('maxima', np.round(mx, 6), ' saddles', np.round(sad, 6))
ends = []
for s in sad:
    q = P.q(s)
    hd = 1j * np.exp(-0.5j * np.angle(q))
    ee = []
    for sg in (1, -1):
        path, st, a = P.trace_desc(s + 1e-7 * sg * hd, rmax=RMAX, smax=20, max_step=0.002)
        ee.append(a if st == 'zero' else None)
        print(f'  saddle {s:.6f} sep {sg:+d}: {st} {a}')
    ends.append(tuple(sorted([(round(x.real, 6), round(x.imag, 6)) for x in ee])) if None not in ee else None)
seen, dbl, loops = {}, 0, 0
for s, en in zip(sad, ends):
    if en is None:
        continue
    if en[0] == en[1]:
        loops += 1
        continue
    if en in seen:
        dbl += 1
        print(f'DOUBLE EDGE: saddles {seen[en]:.6f}, {s:.6f} join {en}')
    else:
        seen[en] = s
print(f'delta={delta} eps={eps} seed={pseed}: #max={len(mx)} #sad={len(sad)} loops={loops} double edges={dbl}')

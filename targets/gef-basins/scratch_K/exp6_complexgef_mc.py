"""Experiment 6: Monte Carlo for the complex GEF (truncated, N terms).

For each sample: find all critical points in |z| < R0 (zeros of F = f' - conj(z) f, Newton on a
grid), classify, and for each saddle trace both descending separatrices (stop near a zero,
identify the zero by Newton).  Record loop saddles (both ends at the same zero) and double edges
(two saddles in the window with the same unordered pair of distinct end zeros).
Also checks Kac-Rice intensities (saddles 4/(3pi), maxima 1/(3pi)).
"""
import sys
import numpy as np
from gefpoly import Poly

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
NS = int(sys.argv[2]) if len(sys.argv) > 2 else 20
R0 = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0
N = 170
RMAX = 8.0
rng = np.random.default_rng(seed)


def crit_points(P, R, h=0.12):
    pts = []
    xs = np.arange(-R - 0.3, R + 0.3, h)
    for x in xs:
        for y in xs:
            z = x + 1j * y
            if abs(z) > R + 0.3:
                continue
            # Newton on F(z) = f'(z) - conj(z) f(z)
            for _ in range(40):
                f, f1, f2 = P.f(z), P.f1(z), P.f2(z)
                F = f1 - np.conj(z) * f
                A = f2 - np.conj(z) * f1  # dF/dz
                B = -f  # dF/dzbar
                det = abs(A) ** 2 - abs(B) ** 2
                if det == 0:
                    break
                u = (-F * np.conj(A) + B * np.conj(F)) / det
                z = z + u
                if abs(u) < 1e-13 or abs(z) > R + 2:
                    break
            if abs(z) < R and abs(P.f1(z) - np.conj(z) * P.f(z)) < 1e-8 * (1 + abs(P.f(z))):
                if all(abs(z - p) > 1e-6 for p in pts):
                    pts.append(z)
    return pts


tot = dict(sad=0, mx=0, loops=0, dbl=0, esc=0, area=0.0)
loop_examples = []
dbl_examples = []
for it in range(NS):
    xi = (rng.standard_normal(N) + 1j * rng.standard_normal(N)) / np.sqrt(2)
    P = Poly(xi)
    pts = crit_points(P, R0)
    sad = []
    for p in pts:
        f, f1, f2 = P.f(p), P.f1(p), P.f2(p)
        detF = abs(f2 - np.conj(p) * f1) ** 2 - abs(f) ** 2
        if detF > 0:
            sad.append(p)
        else:
            tot['mx'] += 1
    tot['sad'] += len(sad)
    tot['area'] += np.pi * R0 ** 2
    ends = []
    for s in sad:
        q = P.q(s)
        hd = 1j * np.exp(-0.5j * np.angle(q))
        e = []
        for sg in (1, -1):
            path, st, a = P.trace_desc(s + 1e-7 * sg * hd, rmax=RMAX, smax=80)
            e.append(a if st == 'zero' else None)
        if e[0] is None or e[1] is None:
            tot['esc'] += 1
            ends.append(None)
            continue
        if abs(e[0] - e[1]) < 1e-6:
            tot['loops'] += 1
            loop_examples.append((seed, it, s, e[0]))
            print(f"seed {seed} sample {it}: LOOP SADDLE at s={s:.5f}, zero {e[0]:.5f}", flush=True)
        ends.append(tuple(sorted([(round(e[0].real, 6), round(e[0].imag, 6)), (round(e[1].real, 6), round(e[1].imag, 6))])))
    seen = {}
    for s, e in zip(sad, ends):
        if e is None or e[0] == e[1]:
            continue
        if e in seen:
            tot['dbl'] += 1
            dbl_examples.append((seed, it, seen[e], s, e))
            print(f"seed {seed} sample {it}: DOUBLE EDGE saddles {seen[e]:.4f}, {s:.4f} both join {e}", flush=True)
        else:
            seen[e] = s
print('TOTAL', tot, ' saddle density', tot['sad'] / tot['area'], '(4/(3pi)=%.4f)' % (4 / (3 * np.pi)),
      ' max density', tot['mx'] / tot['area'], '(1/(3pi)=%.4f)' % (1 / (3 * np.pi)))
np.save(f'exp6_seed{seed}.npy', np.array([tot['sad'], tot['mx'], tot['loops'], tot['dbl'], tot['esc'], tot['area']]))

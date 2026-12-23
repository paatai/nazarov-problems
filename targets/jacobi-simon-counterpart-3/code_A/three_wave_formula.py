"""Third-order gap formula: real 2N-periodic Verblunsky coefficients alpha_n = c Sum_h a_h w_h^n (w_h 2N-th roots of
unity, the set closed under conjugation, a_{hbar} = conj a_h).  At every 2N-th root of unity z* = e^{i t*} that is not
one of the w_h, the gap of the image J at 2 cos t* is 8 |sin t*| |T| c^3 + O(c^5),
   T(z*) = Sum over (h1,h2,h3) with w1 w2 w3 = z* of a1 a2 a3 w1 w2 / ((1 - w2 w3)(1 - w1 w2)).
Compared with the gaps computed from the band edges, for random amplitudes."""
import itertools, random
import mpmath as mp
from gaps_periodic import spectrum_edges
from szego_family import geronimus
mp.mp.dps = 40
random.seed(7)


def test(N, ls):
    P = 2 * N
    w = lambda k: mp.expjpi(mp.mpf(2 * (k % P)) / P)
    amps = {}
    for l in ls:
        a = mp.mpc(random.uniform(-1, 1), random.uniform(-1, 1))
        amps[l % P] = a
        amps[(-l) % P] = mp.conj(a)
    H = sorted(amps)
    T = {}
    for k in range(P):
        if k in amps:
            continue
        s = mp.mpc(0)
        for h1, h2, h3 in itertools.product(H, repeat=3):
            if (h1 + h2 + h3 - k) % P == 0:
                s += amps[h1] * amps[h2] * amps[h3] * w(h1 + h2) / ((1 - w(h2 + h3)) * (1 - w(h1 + h2)))
        T[k] = s
    rows = []
    for e in (5, 6):
        c = mp.mpf(2) ** -e
        al = [mp.re(c * mp.fsum(amps[h] * w(h * n) for h in H)) for n in range(P)]
        ed = spectrum_edges(*geronimus(al))
        g = {i: ed[2 * i] - ed[2 * i - 1] for i in range(1, N)}
        rows.append((c, g, ed[0] + 2, ed[-1] - 2))
    worst = 0
    for i in range(1, N):
        k = N - i                              # gap i from the bottom is at 2cos(pi k/N) = 2 cos(2 pi k/P)
        if k in amps or (-k) % P in amps:
            continue
        pred = 8 * abs(mp.sin(mp.pi * k / N)) * abs(T[k])
        m1, m2 = rows[0][1][i] / rows[0][0] ** 3, rows[1][1][i] / rows[1][0] ** 3
        rich = (4 * m2 - m1) / 3                # Richardson for an O(c^2) relative error
        worst = max(worst, abs(rich - pred) / (1 + pred))
        if pred > 1e-20:
            print(f'   N={N} H={ls} gap at 2cos(pi {k}/{N}): predicted {float(pred):.6f}, measured {float(m2):.6f}, extrapolated {float(rich):.6f}')
    print(f'N={N} harmonics {ls}: largest relative deviation (extrapolated) {float(worst):.1e}')


for N, ls in ((5, (1,)), (5, (1, 2)), (6, (1, 4)), (7, (2, 3)), (8, (1, 3)), (9, (2, 5)), (10, (1, 3, 4))):
    test(N, ls)

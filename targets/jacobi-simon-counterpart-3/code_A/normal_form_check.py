"""Third-order normal form for several real harmonics: alpha = c Sum_h a_h w_h^n (2N-periodic, real).
Corrected sequence: alpha' = alpha + c^3 Sum over ordered triples with w1 w2 w3 not in {w_h} of
 a1 a2 a3 w1 w2 /((1 - w2 w3)(1 - w1 w2)) (w1 w2 w3)^n.
Check: every gap of the Szego image at a point that is not one of the w_h becomes O(c^5) (with the correction)."""
import itertools, random
import mpmath as mp
from gaps_periodic import spectrum_edges
from szego_family import geronimus
mp.mp.dps = 40
random.seed(11)


def seq(N, amps, c, corr):
    P = 2 * N
    w = lambda k: mp.expjpi(mp.mpf(2 * (k % P)) / P)
    H = sorted(amps)
    coef = {h: c * amps[h] for h in H}
    if corr:
        for h1, h2, h3 in itertools.product(H, repeat=3):
            k = (h1 + h2 + h3) % P
            if k in amps:
                continue
            coef[k] = coef.get(k, 0) + c ** 3 * amps[h1] * amps[h2] * amps[h3] * w(h1 + h2) / ((1 - w(h2 + h3)) * (1 - w(h1 + h2)))
    return [mp.re(mp.fsum(coef[k] * w(k * n) for k in coef)) for n in range(P)]


def test(N, ls):
    P = 2 * N
    amps = {}
    for l in ls:
        a = mp.mpc(random.uniform(-1, 1), random.uniform(-1, 1))
        amps[l % P] = a
        amps[(-l) % P] = mp.conj(a)
    res = {}
    for corr in (False, True):
        rows = []
        for e in (6, 7):
            c = mp.mpf(2) ** -e
            ed = spectrum_edges(*geronimus(seq(N, amps, c, corr)))
            rows.append((c, [ed[0] + 2] + [ed[2 * i] - ed[2 * i - 1] for i in range(1, N)] + [ed[-1] - 2]))
        o = []
        for i in range(N + 1):
            k = N - i
            if i not in (0, N) and (k in amps or (-k) % P in amps):
                continue
            a, b = rows[0][1][i], rows[1][1][i]
            o.append('closed' if abs(b) < 1e-25 else '%.2f' % float(mp.log(abs(a / b)) / mp.log(2)))
        res[corr] = o
    print(f'N={N} harmonics {ls}: orders of the gaps/edges at noncritical points, without: {" ".join(res[False])}   with: {" ".join(res[True])}', flush=True)


for N, ls in ((5, (1,)), (5, (1, 2)), (6, (1, 4)), (7, (2, 3)), (8, (1, 3)), (9, (2, 5)), (10, (1, 3, 4)), (12, (1, 5))):
    test(N, ls)

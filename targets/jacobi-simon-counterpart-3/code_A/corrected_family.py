"""alpha_n = 2c cos(theta_0 n + tau) - (c^3/(2 sin^2 theta_0)) cos(3(theta_0 n + tau)): the three-wave correction.
Checks: (1) without it the Jacobi gap at 2cos(3 theta_0) is kappa c^3, kappa = 2|sin 3theta_0|/sin^2 theta_0;
(2) with it that gap is of order c^5; prints the orders of all gaps."""
import mpmath as mp
from gaps_periodic import spectrum_edges
from szego_family import geronimus
mp.mp.dps = 50


def orders(N, l0, tau, corr, ks=range(5, 8)):
    th = mp.pi * l0 / N
    rows = []
    for k in ks:
        c = mp.mpf(2) ** -k
        al = [2 * c * mp.cos(th * n + tau) - (c ** 3 / (2 * mp.sin(th) ** 2) * mp.cos(3 * (th * n + tau)) if corr else 0)
              for n in range(2 * N)]
        e = spectrum_edges(*geronimus(al))
        rows.append((c, [e[0] + 2] + [e[2 * i] - e[2 * i - 1] for i in range(1, N)] + [e[-1] - 2]))
    res = []
    for i in range(N + 1):
        a, b = rows[-2][1][i], rows[-1][1][i]
        if abs(b) < mp.mpf(10) ** -35:
            res.append((i, 'closed', 0.0))
        else:
            pw = float(mp.log(abs(a / b)) / mp.log(2))
            res.append((i, pw, float(b / rows[-1][0] ** round(pw))))
    return res


for N, l0 in ((4, 1), (5, 1), (5, 2), (7, 1), (7, 2), (7, 3), (8, 3), (9, 2), (11, 3)):
    th = mp.pi * l0 / N
    kap = float(2 * abs(mp.sin(3 * th)) / mp.sin(th) ** 2)
    l3 = min((3 * l0) % (2 * N), 2 * N - (3 * l0) % (2 * N))      # gap index at 2cos(3 theta_0)
    for corr in (False, True):
        r = orders(N, l0, mp.mpf('0.3'), corr)
        it = N - l3
        lab = f'gap at 2cos3th: order {r[it][1]}, coeff {r[it][2]:.5f}' if r[it][1] != 'closed' else 'gap at 2cos3th closed'
        print(f'N={N} l0={l0} {"with   " if corr else "without"} correction: {lab}  (kappa = {kap:.5f});  other orders: '
              + ' '.join(('-' if x[1] == 'closed' else f'{x[1]:.2f}') for x in r if x[0] != it), flush=True)

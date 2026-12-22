"""alpha_n = b + 2c cos(theta_0 n + tau): one interior harmonic and a constant (critical point 0 of the circle weight,
i.e. the edge 2 of the Jacobi spectrum).  Is there a gap of order b c^2 at 2cos(2 theta_0)?"""
import mpmath as mp
from gaps_periodic import spectrum_edges
from szego_family import geronimus
mp.mp.dps = 40


def gaps(N, l0, b, c, tau, corr3=False):
    th = mp.pi * l0 / N
    al = [b + 2 * c * mp.cos(th * n + tau) for n in range(2 * N)]
    e = spectrum_edges(*geronimus(al))
    return [e[0] + 2] + [e[2 * i] - e[2 * i - 1] for i in range(1, N)] + [e[-1] - 2]


for N, l0 in ((7, 2), (5, 1), (9, 2), (8, 3)):
    th = mp.pi * l0 / N
    k2 = min((2 * l0) % (2 * N), 2 * N - (2 * l0) % (2 * N))
    it = N - k2
    for lam in (1, -1, 0.5):
        rows = []
        for e in (6, 7, 8):
            c = mp.mpf(2) ** -e
            rows.append(gaps(N, l0, lam * c, c, mp.mpf('0.3'))[it] / c ** 3)
        pred = 8 * abs(mp.sin(2 * th)) * abs(lam) / (2 * mp.sin(th / 2) ** 2)
        print(f'N={N} l0={l0} b = {lam} c: gap at 2cos(2 theta_0) / c^3 =', ' '.join('%.5f' % float(r) for r in rows),
              '  predicted %.5f' % float(pred))

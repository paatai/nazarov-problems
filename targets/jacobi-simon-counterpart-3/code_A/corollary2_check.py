"""Direct check of Corollary 2 for the actual sequences (Geronimus relations, local N-periodic matrices J_k):
(a) theta_0 = 2pi/7 (N = 7, l = 2): alpha_n = 2c r_n cos(theta_0 n), alpha' = alpha - c^3 r_n^3 cos(3 theta_0 n)/(2 sin^2 theta_0);
    gap at 2cos(3 theta_0) against 8 |sin 3theta_0| c^3 r^3/(4 sin^2 theta_0).
(b) theta_0 = 2pi/7: alpha_n = b_n + 2c_n cos(theta_0 n), alpha'' = alpha - b_n c_n^2 cos(2 theta_0 n)/sin^2(theta_0/2);
    gap at 2cos(2 theta_0) against 8 |sin 2theta_0| b c^2/(2 sin^2(theta_0/2))."""
import mpmath as mp
from local_gaps_check import local, floquet_edges
mp.mp.dps = 60
N, l = 7, 2
P = 2 * N
th = mp.pi * l / N
c0, s = mp.mpf('0.2'), mp.mpf('0.16')
b0, s0, s1 = mp.mpf('0.2'), mp.mpf('0.13'), mp.mpf('0.17')
r = lambda n: mp.mpf(n + 1) ** (-s)
A1 = lambda n: 2 * c0 * r(n) * mp.cos(th * n)
A1c = lambda n: A1(n) - (c0 * r(n)) ** 3 * mp.cos(3 * th * n) / (2 * mp.sin(th) ** 2)
bn = lambda n: b0 * mp.mpf(n + 1) ** (-s0)
cn = lambda n: c0 * mp.mpf(n + 1) ** (-s1)
A2 = lambda n: bn(n) + 2 * cn(n) * mp.cos(th * n)
A2c = lambda n: A2(n) - bn(n) * cn(n) ** 2 * mp.cos(2 * th * n) / mp.sin(th / 2) ** 2


def gap_at(al, k, ang):
    e0, g, e1 = local(al, N, k)
    j = int(mp.nint(N * mp.acos(mp.cos(ang)) / mp.pi))       # gap at 2cos(pi j/N), index N - j from below
    return g[N - j - 1]


for k in (10, 10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5):
    c = c0 * r(P * k)
    pred = 8 * abs(mp.sin(3 * th)) * c ** 3 / (4 * mp.sin(th) ** 2)
    ga, gb = gap_at(A1, k, 3 * th), gap_at(A1c, k, 3 * th)
    b, cc = bn(P * k), cn(P * k)
    pred2 = 8 * abs(mp.sin(2 * th)) * b * cc ** 2 / (2 * mp.sin(th / 2) ** 2)
    g2, g2c = gap_at(A2, k, 2 * th), gap_at(A2c, k, 2 * th)
    print(f'k=10^{int(mp.log10(k))}: (a) alpha gap/pred = {float(ga / pred):.5f}, alpha\' gap/pred = {float(gb / pred):.2e};   (b) alpha gap/pred = {float(g2 / pred2):.5f}, alpha\'\' gap/pred = {float(g2c / pred2):.2e}')

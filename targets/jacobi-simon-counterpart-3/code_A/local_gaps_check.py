"""Independent check of the chain of Theorems 1 and 2: the actual (not frozen) sequences alpha, alpha', alpha'' are
mapped by the Geronimus relations (alpha_{-1} = -1) to the half-line coefficients p_m, q_m; for block k the local
N-periodic matrix J_k (coefficients kN < m <= (k+1)N) gives the edges and gaps.  High precision (mpmath)."""
import mpmath as mp
mp.mp.dps = 60


def floquet_edges(p, q):
    """p[i] = bond (i-1,i) (p[0] = corner), q[i] = site i; band edges = sorted eigenvalues of M(0) and M(pi)"""
    N = len(q)
    out = []
    for eps in (1, -1):
        M = mp.matrix(N)
        for i in range(N):
            M[i, i] = q[i]
        for i in range(1, N):
            M[i, i - 1] += p[i]; M[i - 1, i] += p[i]
        M[0, N - 1] += eps * p[0]; M[N - 1, 0] += eps * p[0]
        out.append(sorted(mp.eigsy(M, eigvals_only=True)))
    return sorted(list(out[0]) + list(out[1]))


def local(al, N, k):
    a = lambda j: mp.mpf(-1) if j == -1 else al(j)
    p, q = [], []
    for m in range(k * N + 1, (k + 1) * N + 1):
        p.append(mp.sqrt((1 - a(2 * m - 3)) * (1 - a(2 * m - 2) ** 2) * (1 + a(2 * m - 1))))
        q.append((1 - a(2 * m - 1)) * a(2 * m) - (1 + a(2 * m - 1)) * a(2 * m - 2))
    ed = floquet_edges(p, q)
    # bands: [ed0,ed1],[ed2,ed3],...
    gaps = [ed[2 * i] - ed[2 * i - 1] for i in range(1, N)]
    return ed[0] + 2, gaps, ed[-1] - 2


print('Theorem 1 (N = 4), c0 = 1/4: gaps of J_k from below near -sqrt2, 0, sqrt2; ratio to the prediction at -sqrt2')
s = mp.mpf('0.16'); c0 = mp.mpf(1) / 4
al1 = lambda n: 2 * c0 * mp.mpf(n + 1) ** (-s) * mp.cos(mp.pi * n / 4)
al1c = lambda n: al1(n) - (c0 * mp.mpf(n + 1) ** (-s)) ** 3 * mp.cos(3 * mp.pi * n / 4)
for k in (10, 10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
    c = c0 * mp.mpf(8 * k + 1) ** (-s)
    e0, g, e1 = local(al1, 4, k)
    e0c, gc, e1c = local(al1c, 4, k)
    print(f'k=10^{int(mp.log10(k))}: alpha : gap(-sqrt2)/(2 sqrt2 c^3) = {float(g[0] / (2 * mp.sqrt(2) * c ** 3)):.4f}, gap(0) = {float(g[1]):.2e}, gap(sqrt2)/c = {float(g[2] / c):.4f}, edges {float(e0):+.2e} {float(e1):+.2e}')
    print(f'        alpha\': gap(-sqrt2) = {float(gc[0]):.2e} (c^7 = {float(c ** 7):.1e}, k^(-s-1) = {float(mp.mpf(k) ** (-s - 1)):.1e}), gap(0) = {float(gc[1]):.2e}, edges {float(e0c):+.2e} {float(e1c):+.2e}')

print('Theorem 2 (N = 3), b0 = c0 = 0.2, s0 = 0.13, s1 = 0.17: gaps of J_k near -1 and 1')
s0, s1, b0, c0 = mp.mpf('0.13'), mp.mpf('0.17'), mp.mpf('0.2'), mp.mpf('0.2')
bn = lambda n: b0 * mp.mpf(n + 1) ** (-s0)
cn = lambda n: c0 * mp.mpf(n + 1) ** (-s1)
al2 = lambda n: bn(n) + 2 * cn(n) * mp.cos(mp.pi * n / 3)
al2c = lambda n: al2(n) - 4 * bn(n) * cn(n) ** 2 * mp.cos(2 * mp.pi * n / 3)
for k in (10, 10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
    b, c = bn(6 * k), cn(6 * k)
    e0, g, e1 = local(al2, 3, k)
    e0c, gc, e1c = local(al2c, 3, k)
    print(f'k=10^{int(mp.log10(k))}: alpha  : gap(-1)/(sqrt192 b c^2) = {float(g[0] / (mp.sqrt(192) * b * c ** 2)):.4f}, gap(1)/c = {float(g[1] / c):.4f}, E_+ - 2 = {float(e1):+.2e} (-4b^2 = {float(-4 * b ** 2):+.2e}), E_- + 2 = {float(e0):+.2e}')
    print(f'        alpha\'\': gap(-1) = {float(gc[0]):.2e} (sqrt192 b^3 c^2 = {float(mp.sqrt(192) * b ** 3 * c ** 2):.1e}, k^(-s-1) = {float(mp.mpf(k) ** (-1 - s0)):.1e}), E_- + 2 = {float(e0c):+.2e} (16c^6/9 = {float(16 * c ** 6 / 9):.1e})')

# Audit A, Proposition 4.2: the measure-theoretic part of the expansion step, on unions of cells of length 1/N (exact integer arithmetic).
# For G with mu(G) = m_i in [m, mu_*), n >= 1/(m(1-mu_*)), nu0 = (m-m0)/(2n): sigma exists, sigma > 0, and for 0 < t < sigma/n
# the set G_t = intersection of G-kt, 0 <= k <= n, has measure > (m+m0)/2; also mu(E~ \\ (E~+s)) = mu(G \\ (G+s)), E~ = complement.
import numpy as np, math
rng = np.random.default_rng(7); N = 20160; done = 0; worst = 9
for J, R in ((2, 1), (2, 3), (3, 1)):
    mus = 1-1/(4*J*J*(1+R))
    for rep in range(40):
        m = float(rng.uniform(1-1/J+.03, mus-.01)); m0 = (m+1-1/J)/2; mi = float(rng.uniform(m, mus)); n = max(int(rng.integers(1, 12)), math.ceil(1/(m*(1-mus))))
        nu0 = (m-m0)/(2*n); k = int(rng.integers(1, 40)); cuts = np.sort(rng.choice(N, 2*k, replace=False)); G = np.zeros(N, bool)
        for a, b in zip(cuts[::2], cuts[1::2]): G[a:b] = True
        tgt = int(round(mi*N)); on, off = np.flatnonzero(G), np.flatnonzero(~G)          # adjust the measure at the ends of the list
        if G.sum() > tgt: G[on[tgt:]] = False
        else: G[off[:tgt-int(G.sum())]] = True
        mG = G.sum()/N
        if not (m <= mG < mus): continue
        psi = np.array([(G & ~np.roll(G, s)).sum() for s in range(N)])/N                  # psi is piecewise linear between the grid points
        psc = np.array([(~G & np.roll(G, s)).sum() for s in range(0, N, 97)])/N
        assert np.allclose(psc, psi[::97]); assert abs(psi.mean()-mG*(1-mG)) < 1e-12 and psi.mean() >= m*(1-mus)-1e-12 and 1/n > nu0
        ok = np.flatnonzero(psi >= nu0); assert len(ok) and ok[0] > 0
        s1 = ok[0]-1                                                                       # grid points s <= s1 satisfy psi(s) < nu0, and sigma >= s1/N
        for t in range(1, s1//n+1):
            Gt = G.copy()
            for q in range(1, n+1): Gt &= np.roll(G, -q*t)                                 # G - q t
            assert Gt.sum()/N > (m+m0)/2; worst = min(worst, Gt.sum()/N-(m+m0)/2)
            assert all((np.roll(Gt, q*t) <= G).all() for q in range(n+1))                  # G_t + q t is contained in G
        done += 1
print('expansion step: %d sets, smallest value of mu(G_t)-(m+m0)/2: %.4f' % (done, worst)); print('all checks passed')

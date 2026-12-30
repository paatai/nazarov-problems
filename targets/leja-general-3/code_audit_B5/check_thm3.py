# Curated by Paata Ivanisvili
# Own test of Section 5 of constructor_B5: hitting probabilities p_l of the discs D_l (radius kappa = delta/4m) for Brownian motion from y = x_0, killed on F_l = D_l u ... u D_m.
# For small discs the law w of the index satisfies sum_j w_j log|X_i-X_j| (kappa for i = j) = log|y-X_i| - g, sum w = 1.
import numpy as np
rev = lambda q, p: sum(((q >> i) & 1)*2.0**(-i-1) for i in range(p+1))
rng = np.random.default_rng(3)
def rings(R): return np.array([0j]+[s*np.exp(2j*np.pi*rev(q, int(np.ceil(np.log2(64*s))))) for s in range(1, R+1) for q in range(2**int(np.ceil(np.log2(64*s))))])/(2*R)
def test(name, x):
    y, X = x[0], x[1:]; m = len(X); d = np.abs(x[:, None]-x[None])+9*np.eye(m+1); delta = d.min(); ka = delta/4/m; lam = np.log(8*m/delta); L = np.log(np.abs(X[:, None]-X[None])+ka*np.eye(m)); b = np.log(np.abs(y-X))
    g = np.zeros(m); A = np.log(d[1:, 1:]); np.fill_diagonal(A, 0)                              # g_t: minimum over paths from X_1 (index 0), field-free greedy values c_t = g_t with ell = 0
    c = np.zeros(m)
    for t in range(1, m): S = np.cumsum(A[t, :t][::-1])[::-1]; c[t] = (c[:t]+S).min()
    Delta = c[-1]-b[:-1].sum(); p = np.empty(m); E = np.empty(m)
    for l in range(m):
        M = np.block([[L[l:, l:], np.ones((m-l, 1))], [np.ones((1, m-l)), np.zeros((1, 1))]]); w = np.linalg.solve(M, np.r_[b[l:], 1.])[:-1]; p[l] = w[0]
        if l: E[l] = w @ A[l:, l-1]-b[l-1]                                                          # E log|X_{W(l+1)}-X_l| - log|y-X_l| with l-1 as index l
    s1 = p[:-1].sum(); s2 = (p[:-1]**2).sum()
    print(f'{name:22s} m={m}: Delta = {Delta:7.2f} <= sum of (5.1) = {E[1:].sum():7.2f} <= (5.3) {1+2*lam*s1:8.2f} <= Theorem 3 {1+2*lam*np.sqrt(2*lam*m/np.log(2*m-1)):8.1f}; sum p_l^2 = {s2:.3f} <= {2*lam/np.log(2*m-1):.3f}; p in [{p.min():.1e},{p.max():.2f}]')
test('rings R=2', rings(2)); test('rings R=3', rings(3))
for k in range(3): test(f'random points {k}', np.r_[0j, (lambda Z: Z[np.argsort(rng.random(len(Z)))])((lambda G: .45*(G[np.abs(G) > .1]))((np.add.outer(np.linspace(-1, 1, 17), 1j*np.linspace(-1, 1, 17)).ravel()+.02*rng.normal(size=(289, 2)) @ [1, 1j])))])

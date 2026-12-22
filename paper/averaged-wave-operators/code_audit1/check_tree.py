# Curated by Paata Ivanisvili
# Sections 11-14 of the paper on a finite tree (own code, evidence only).
# Points: words of length D over {0,1,2,3}, equal masses 4^-D. The series for x, g, h, a are cut off after D terms.
# (1) formula (11.5) for k is checked against the definition (11.4) for a random family z;
# (2) the equations E_n s_n = E_n s*_n = 0, n <= D, are solved by Newton's method (minimum norm steps) with start z^0;
#     then ||z-z^0||, the exact cancellation (13.3), the rank of the commutator, the norm of X and the mean of D_N are computed;
# (3) the mean of (D_N 1,1) over one period of log N is compared with pi/16 * (-11/9) / E xi_1 * (number of levels per unit of log N),
#     and lambda_1 is compared with the formula at the end of Section 14.2.
import numpy as np, itertools, sys
t = np.array([-12., -3., 4., 6.]); a0 = np.array([6., 7., 0., 0.]); g0 = 1 / t; h0 = np.array([86., 15., 22., 40.])
z0 = np.concatenate([a0, g0, h0])

def tree(D, kap):
    ks = np.array([kap, kap, kap, kap ** np.sqrt(2)])
    words = [()]; idx = {(): 0}
    for m in range(1, D):
        for w in itertools.product(range(4), repeat=m): idx[w] = len(words); words.append(w)
    rho = np.array([kap * np.prod(ks[list(w)]) if w else kap for w in words]); G = np.sqrt(4. ** np.array([len(w) for w in words]) * rho)
    pts = list(itertools.product(range(4), repeat=D)); P = np.array(pts)
    pre = np.array([[idx[p[:m]] for m in range(D)] for p in pts])      # index of omega|m, m=0..D-1
    x = (rho[pre] * t[P]).sum(1)
    n = len(pts); ell = np.full((n, n), D + 1)
    for m in range(D, 0, -1): ell[P[:, None, m - 1] != P[None, :, m - 1]] = m
    return words, rho, G, P, pre, x, ell, ks

def kernel(z, T):                                                      # z: array (number of words, 12)
    words, rho, G, P, pre, x, ell, ks = T; D = P.shape[1]
    A = np.stack([z[pre[:, m], P[:, m]] for m in range(D)], 1); g_ = np.stack([z[pre[:, m], 4 + P[:, m]] for m in range(D)], 1); h_ = np.stack([z[pre[:, m], 8 + P[:, m]] for m in range(D)], 1)
    Gm = G[pre]; g = (Gm * g_).sum(1); h = (Gm * h_).sum(1); hpart = np.cumsum(Gm * h_, 1) - Gm * h_
    a = (Gm ** 2 * A - hpart * Gm * g_).sum(1)
    k = a[:, None] - a[None, :] + h[None, :] * (g[:, None] - g[None, :])
    with np.errstate(all='ignore'): K = k / (2 * np.sin((x[:, None] - x[None, :]) / 2))
    np.fill_diagonal(K, 0); return k, K, a, g, h

def expansion(z, T, i, j):                                             # right-hand side of (11.5)
    words, rho, G, P, pre, x, ell, ks = T; D = P.shape[1]; l = ell[i, j]; v = pre[i, l - 1]
    def parts(p):
        r = c = al = si = 0.; hh = []
        for m in range(l + 1, D + 1):
            w = pre[p, m - 1]; d = P[p, m - 1]; gt = G[w] * z[w, 4 + d]; ht = G[w] * z[w, 8 + d]
            si += sum(hh) * gt; hh.append(ht); r += gt; c += ht; al += G[w] ** 2 * z[w, d]
        return r, c, al, si
    r, c, al, si = parts(i); r2, c2, al2, si2 = parts(j); I, J = P[i, l - 1], P[j, l - 1]; zz = z[v]
    n = zz[I] - zz[J] + zz[8 + J] * (zz[4 + I] - zz[4 + J])
    return G[v] ** 2 * n + (al - si) - (al2 - si2) + G[v] * r * (zz[8 + J] - zz[8 + I]) + c2 * (G[v] * (zz[4 + I] - zz[4 + J]) + r - r2)

def residual(z, T):
    k, K, *_ = kernel(z, T); P, ell = T[3], T[6]; D = P.shape[1]; n = len(P); out = []
    for m in range(1, D + 1):                                          # E_m s_m and E_m s*_m on the 4^m cells
        Km = np.where(ell <= m, K, 0) / n; blk = n // 4 ** m
        out += [Km.sum(1).reshape(-1, blk).mean(1), Km.sum(0).reshape(-1, blk).mean(1)]
    return np.concatenate(out)

rng = np.random.default_rng(5)
T = tree(3, 0.005); z = z0 + rng.uniform(-.3, .3, (len(T[0]), 12)); k = kernel(z, T)[0]
dev = max(abs(k[i, j] - expansion(z, T, i, j)) / max(1e-12, abs(k[i, j])) for i, j in (rng.integers(0, 64, 2) for _ in range(300)) if i != j)
print(f"(1) formula (11.5): largest relative deviation {dev:.1e}")

D = int(sys.argv[1]) if len(sys.argv) > 1 else 3
for kap in (3e-3, 1e-3, 3e-4, 1e-4):          # smaller kappa: the differences at the third level (scale kappa^3) are lost in double precision
    T = tree(D, kap); words, rho, G, P, pre, x, ell, ks = T; n = len(P)
    z = np.tile(z0, (len(words), 1)).astype(float)
    for it in range(12):
        F = residual(z, T)
        if np.abs(F).max() < 1e-9: break
        J = np.empty((len(F), z.size)); eps = 1e-6
        for q in range(z.size):
            y = z.copy().ravel(); y[q] += eps; J[:, q] = (residual(y.reshape(z.shape), T) - F) / eps
        z = z - np.linalg.lstsq(J, F, rcond=1e-10)[0].reshape(z.shape)
    k, K, a, g, h = kernel(z, T); delta = 2 * np.sqrt(kap)
    canc = max(abs(K[np.ix_(b, b)][ell[np.ix_(b, b)] == m + 1].sum()) / n ** 2 * 4 ** m for m in range(D) for b in [np.arange(q * 4 ** (D - m), (q + 1) * 4 ** (D - m)) for q in range(4 ** m)])
    X = K / n; U = np.exp(1j * x); C = X * U[None, :] - U[:, None] * X; s = np.linalg.svd(C, compute_uv=False)
    X = X.astype(complex); tt = x[:, None] - x[None, :]
    def DN(N):
        with np.errstate(all='ignore'): E = (1 - np.cos(N * tt)) / np.tan(tt / 2) + np.sin(N * tt)
        np.fill_diagonal(E, 0); return (1j / N * K * E).sum() / n ** 2
    Exi = np.log(1 / kap) * (3 + np.sqrt(2)) / 4; lam = np.pi / 16 * (-11 / 9) / Exi
    # integral over log N of (D_N 1,1)/i = sum over the D levels of int Phi_v^1 dr/r = D * pi/16 * (-11/9 + O(delta))
    lN = np.linspace(-3, np.log(1 / rho.min()) + 6, 6000); val = np.array([DN(np.exp(u)).imag for u in lN]); integral = np.trapezoid(val, lN) / D
    print(f"(2) D={D} kappa={kap:.0e}: residual {np.abs(residual(z, T)).max():.1e}, ||z-z0||/delta = {np.abs(z - z0).max() / delta:.2f}, "
          f"cancellation (13.3) {canc:.1e}, singular values of the commutator {s[0]:.2e} {s[1]:.2e} {s[2]:.2e} {s[3]:.1e}, norm of X {np.linalg.norm(X, 2):.2f}")
    print(f"    (3) mean over the levels of int Phi_v^1 dr/r divided by i: {integral:.5f}; formula pi/16*(-11/9) = {np.pi / 16 * (-11 / 9):.5f}")

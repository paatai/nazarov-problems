# Curated by Paata Ivanisvili
# Log-mean functional J(z_1..z_N) = log|p(0)| - int log|p| dmu_E for p = det(e^{i lam_j t}; t, z_1..z_N), Lambda fixed, |Lambda|=N+1,
# mu_E = arcsine law transplanted to E.  Question: is the maximum over real zeros z_k attained when all z_k coincide?   (N = 2, full grid)
import sys, numpy as np
seed0, ntest, L = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
M = 160                       # quadrature points on E
q = (np.arange(M) + 0.5) / M
for sd in range(seed0, seed0 + ntest):
    rng = np.random.default_rng(sd)
    lam = np.array([0, rng.uniform(0.1, 1), 0.0]) * L; lam[2] = lam[1] + rng.uniform(0.1, 1) * L
    k = rng.integers(1, 4); w = rng.uniform(0.3, 1, size=k); g = rng.uniform(0.3, 1, size=k); d = rng.uniform(0.05, 0.6)
    w = w / w.sum() * d; g = g / g.sum() * (1 - d)
    a = np.cumsum(g + np.concatenate([[0], w[:-1]])); cw = np.concatenate([[0], np.cumsum(w)])
    def chi(s):
        i = np.clip(np.searchsorted(cw, s, side='right') - 1, 0, k - 1); return a[i] + (s - cw[i])
    s = d * np.sin(np.pi * q / 2) ** 2; t = chi(s)        # equal weights 1/M in the arcsine law
    zz = chi(d * (np.arange(60) + 0.5) / 60)
    e = np.exp(1j * np.outer(t, lam)); ez = np.exp(1j * np.outer(zz, lam)); dz = ez * (1j * lam)
    e0 = np.ones(3)
    def J(r1, r2):
        c = np.cross(r1, r2); n0 = np.abs(c @ e0) + 1e-300; v = np.abs(e @ c)
        return np.log(n0) - np.log(np.maximum(v, 1e-14)).mean()
    n = len(zz); A = np.full((n, n), -np.inf)
    for i in range(n):
        A[i, i] = J(ez[i], dz[i])
        for j in range(i + 1, n): A[i, j] = A[j, i] = J(ez[i], ez[j])
    im = np.unravel_index(np.argmax(A), A.shape); dm = np.max(np.diag(A))
    # mixed convexity: A_ii + A_jj - 2 A_ij >= 0 ?
    D = np.add.outer(np.diag(A), np.diag(A)) - 2 * A
    print(sd, 'lam', np.round(lam, 2), 'E', [(round(a[i], 3), round(a[i] + w[i], 3)) for i in range(k)], 'max %.4f at z=(%.3f,%.3f)' % (A.max(), zz[im[0]], zz[im[1]]),
          'diag %.4f' % dm, 'excess %.4f' % (A.max() - dm), '2log(4/d) %.4f' % (2 * np.log(4 / d)), 'min(Jii+Jjj-2Jij) %.4f' % D.min(), flush=True)

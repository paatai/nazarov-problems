# Curated by Paata Ivanisvili
# Paper "when tests on polynomials are not enough" (N017): own numerical checks of audit 1. Evidence only.
# Coordinates: F_i = u_i^(1-p') f(y_i), G_j = h_j^(1-p) g(x_j), k(x_j,y_i) = h_j u_i kap_ij. Then
#   ||f||^p = s sum|F|^p, ||Tf||^p = r sum_j |s sum_i kap_ij F_i|^p, ||g||^p' = r sum|G|^p', ||T*g||^p' = s sum_i |r sum_j kap_ij G_j|^p'.
import numpy as np, mpmath as mp
rng = np.random.default_rng(1)
def basis(ex, L, pw=0):                             # orthonormal basis of span{ i^a 2^(e i) } on L consecutive indices (the space is shift invariant)
    i = np.arange(L); cols = []
    for e in ex:
        for a in range(pw + 1):
            c = (i/max(L, 1))**a*np.exp2(e*(i - (L - 1 if e > 0 else 0))); cols.append(c/np.linalg.norm(c))
    q, r = np.linalg.qr(np.array(cols).T[:, :max(1, min(L, len(cols)))]); return q
def l1l2(ex, L, pw=0):
    B = basis(ex, L, pw); best = 0
    for _ in range(12):
        c = rng.normal(size=B.shape[1])
        for _ in range(60): v = B.T @ np.sign(B @ c); c = v/np.linalg.norm(v)
        best = max(best, np.abs(B @ c).sum()/np.linalg.norm(B @ c))
    return best
print('Lemma 2.1: sup of l1/l2 over intervals of length L = 5, 20, 80, 320')
for name, ex in (('m/(p-1) = 1/2, D = 3', [.5 - l for l in range(4)]), ('m/(p-1) = 0.9, D = 3', [.9 - l for l in range(4)]), ('m/(p-1) = 2 (integer: exponent 0 occurs), D = 3', [2. - l for l in range(4)])):
    print('  %-50s' % name, ['%.2f' % l1l2(ex, L) for L in (5, 20, 80, 320)])
print('  flat case, Lambda = {-(p\'-1)}, p = 3, D = 3       ', ['%.2f' % l1l2([-.5/np.log(2)], L, 3) for L in (5, 20, 80, 320)])

def ratio(A, F, c_in, c_out, p):                    # F: columns = functions of the family; quadratic test quotient
    return (c_out*((np.abs(A @ F)**2).sum(1)**(p/2)).sum())**(1/p)/(c_in*((np.abs(F)**2).sum(1)**(p/2)).sum())**(1/p)
def tests(A, ex, c_in, c_out, p, tries=60, fam=5):  # random families of intervals and polynomials, then ascent in the coefficients
    N = A.shape[1]; best = 0
    for _ in range(tries):
        m = rng.integers(1, fam + 1); Bs = []
        for _ in range(m):
            a = rng.integers(0, N); b = rng.integers(a, N) + 1
            if rng.random() < .3: a, b = 0, N
            B = np.zeros((N, min(b - a, len(ex)))); B[a:b] = basis(ex, b - a)[:, :B.shape[1]]; Bs.append(B)
        C = [rng.normal(size=B.shape[1])*10**rng.uniform(-1, 1) for B in Bs]; val = 0; st = .5
        for _ in range(60):
            C2 = [c + st*np.linalg.norm(c)*rng.normal(size=c.size) for c in C]; v2 = ratio(A, np.array([B @ c for B, c in zip(Bs, C2)]).T, c_in, c_out, p)
            if v2 > val: val, C = v2, C2
            else: st = max(st*.9, .02)
        best = max(best, val)
    return best
print('Blocks for one Riesz transform in R^2 (m = 1, n = 2, theta_0 = e_2): norm quotient of u^(p\'-1) for T; largest quadratic test quotients found, D = 2')
n = 2; m = 1
for p in (3., 2.5, 4.):
    q = p/(p - 1)
    for K in (4, 16, 64):
        K1, K2 = K, int(np.ceil(K**(p/2))); i = np.arange(1, K1 + 1)[None]; j = np.arange(1, K2 + 1)[:, None]; tau = np.maximum(np.exp2(-np.minimum(i + j, 1000).astype(float)), 1e-300); t = np.arctan(tau)    # no underflow
        kap = np.sin(t)/tau*(1 + tau**2)**(-n/2); s, r = 1/K, 1.
        nT = ratio(s*kap, np.ones((K1, 1)), s, r, p)
        a = tests(s*kap, [m*(q - 1) - l for l in range(3)], s, r, p); b = tests(r*kap.T, [(n + m)*(p - 1) + l for l in range(3)], r, s, q)
        print('  p = %.1f, K = %2d: norm >= %.2f (K^(1/2) = %.0f); tests for T: %.2f, for T*: %.2f' % (p, K, nT, K**.5, a, b))
print('The same construction for p = 2 (m/(p-1) = 1 is an integer): the test with a linear polynomial sees the norm')
for K in (4, 16, 64):
    i = np.arange(1, K + 1)[None]; j = np.arange(1, K + 1)[:, None]; tau = np.exp2(-(i + j).astype(float)); kap = np.sin(np.arctan(tau))/tau/(1 + tau**2)
    print('  K = %2d: norm >= %.2f, largest test quotient found for T: %.2f' % (K, ratio(kap/K, np.ones((K, 1)), 1/K, 1., 2.), tests(kap/K, [1., 0., -1.], 1/K, 1., 2.)))

print('Lemma 4.1: z_0 = z and lambda = f\'(z) with the smallest margin, checked on 200 points')
mp.mp.dps = 60
for name, f, df in (('-1/t', lambda t: -1/t, lambda t: 1/t**2), ('-t^(-1/4)', lambda t: -t**(-mp.mpf(1)/4), lambda t: t**(-mp.mpf(5)/4)/4), ('-(log 1/t)^2', lambda t: -mp.log(1/t)**2, lambda t: 2*mp.log(1/t)/t)):
    for kap_ in (2, 20, 272):
        z = mp.mpf('0.05'); found = None
        while found is None:
            lam = df(z)
            if z + kap_/lam < mp.mpf('0.1') and df(z + kap_/lam) >= (1 - mp.mpf(1)/kap_)*lam: found = z
            else: z = z/2 if name != '-(log 1/t)^2' else z**mp.mpf('1.2')
        g = [f(found + k*kap_/(lam*200)) - f(found) - mp.mpf(k)*kap_/200 for k in range(201)]
        print('  f = %-13s kappa = %3d: z_0 = %s, f(z_0+zeta)-f(z_0)-lambda zeta in [%s, %s]' % (name, kap_, mp.nstr(found, 3), mp.nstr(min(g), 4), mp.nstr(max(g), 3)))

print('Proposition 1.6 (p = 2, exact linear algebra): tests for T with D = 2 (all intervals J), tests for T* with indicators (all I), norm')
for n in (2, 3):
    N = n + 1
    for K in (4, 16, 64):
        i = np.arange(1, K + 1)[:, None]; j = np.arange(1, K + 1)[None]; kap = (1 + np.exp2(-2.*(i + j)))**(-N/2)      # k = 2^(-i) 2^(-jN) kap
        A = kap/np.sqrt(K)                           # L2-normalized matrix: sqrt(w_i) k sqrt(sigma_j)
        tT = max(np.linalg.norm(A[:, a:b] @ basis([N + l for l in range(3)], b - a), 2) for a in range(K) for b in range(a + 1, K + 1))
        tS = max(np.linalg.norm(A[a:b].T @ (np.exp2(np.arange(a, b) - b + 0.)))/np.linalg.norm(np.exp2(np.arange(a, b) - b + 0.)) for a in range(K) for b in range(a + 1, K + 1))
        print('  n = %d, K = %2d: tests for T %.3f, for T* on indicators %.3f, norm %.3f (K^(1/2) = %.0f)' % (n, K, tT, tS, np.linalg.norm(A, 2), K**.5))

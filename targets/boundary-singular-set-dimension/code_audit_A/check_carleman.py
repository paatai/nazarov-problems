# Curated by Paata Ivanisvili
# Audit of Lemma 3.1 (Carleman inequality).
# (1) symbolic: conjugation formula and commutator [S,A] in dimensions 2 and 3;
# (2) numerical, d=2: smallest value of |e^{-n phi} Delta (e^{n phi} g)|^2 / (n^3 |g|^2) over functions g supported in a box
#     around (0,1), i.e. smallest singular value of S+A on clamped grid functions (4th order differences),
#     for the weight of Section 4.5 with kappa>0 (hypothesis (3.1) holds) and for the opposite sign (hypothesis fails).
import sympy as sp, numpy as np, scipy.sparse as ss, scipy.sparse.linalg as sla
for d in (2, 3):
    x = sp.symbols('x1:%d' % (d + 1), real=True); n = sp.symbols('n', positive=True)
    phi = sp.Function('phi')(*x); g = sp.Function('g')(*x)
    D = lambda f, i: sp.diff(f, x[i]); lap = lambda f: sum(sp.diff(f, xi, 2) for xi in x)
    gradsq = sum(D(phi, i)**2 for i in range(d))
    S = lambda f: lap(f) + n**2 * gradsq * f
    A = lambda f: 2 * n * sum(D(phi, i) * D(f, i) for i in range(d)) + n * lap(phi) * f
    conj = sp.expand(sp.simplify(sp.exp(-n * phi) * lap(sp.exp(n * phi) * g))) - sp.expand(S(g) + A(g))
    com = S(A(g)) - A(S(g))
    text = n * (4 * sum(D(sum(sp.diff(phi, x[j], x[k]) * D(g, k) for k in range(d)), j) for j in range(d)) + lap(lap(phi)) * g) \
        - 4 * n**3 * sum(sp.diff(phi, x[j], x[k]) * D(phi, j) * D(phi, k) for j in range(d) for k in range(d)) * g
    print('d=%d conjugation:' % d, sp.simplify(sp.expand(conj)) == 0, ' commutator:', sp.simplify(sp.expand(com - text)) == 0)

def smin(kap, n, M, L=0.25):
    h = L / M; s = -L / 2 + h * np.arange(M + 1); N1 = M + 1
    d1 = ss.diags([1/12, -8/12, 8/12, -1/12], [-2, -1, 1, 2], shape=(N1, N1)) / h
    d2 = ss.diags([-1/12, 16/12, -30/12, 16/12, -1/12], [-2, -1, 0, 1, 2], shape=(N1, N1)) / h**2
    I = ss.identity(N1); Dx, Dy = ss.kron(d1, I), ss.kron(I, d1); Lp = ss.kron(d2, I) + ss.kron(I, d2)
    X, Y = [a.ravel() for a in np.meshgrid(s, s, indexing='ij')]; r2 = X**2 + (1 + Y)**2
    px = X / r2 - 2 * kap * X; py = (1 + Y) / r2 + kap / 4 * Y
    P = Lp + ss.diags(n**2 * (px**2 + py**2)) + n * (ss.diags(px) @ Dx + Dx @ ss.diags(px) + ss.diags(py) @ Dy + Dy @ ss.diags(py))
    i = np.arange(N1); keep = np.outer((i > 2) & (i < M - 2), (i > 2) & (i < M - 2)).ravel()
    Q = P.tocsc()[:, keep]; G = (Q.T @ Q).tocsc()
    v = sla.eigsh(G, k=1, sigma=0, which='LM', return_eigenvectors=False, tol=1e-6)
    return v[0]
for kap, name in ((1.0, 'hypothesis (3.1) holds, kappa=1'), (-1.0, 'opposite sign, kappa=-1')):
    print(name)
    for n in ((50, 100, 200, 400) if kap > 0 else (50, 100, 200)):
        v = smin(kap, n, 160 if n < 400 else 240)
        print('   n=%d   min = %.4g   min/n^3 = %.4g' % (n, v, v / n**3), flush=True)

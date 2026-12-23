# Curated by Paata Ivanisvili
"""Independent checks of the analytic identities and constants of the paper.

A. Product formula (2.5), hence the volume formulas (4.1), (4.2), for n=3, k_i=1, l=3, three different non-constant f_i:
   left side with T_1 f(theta) = (1/2) * integral of f over the great circle theta^perp (geometry, no Fourier transform);
   right side by direct integration of the convolution in prolate spheroidal coordinates with foci 0 and x.
B. Bilinear identity (Lemma 6.1) for N=2, k=1 (n=4), F, Gamma powers of two unrelated quadratic forms (no symmetry).
C. Constants: C_{n,k} (Section 1.1), (2.3), (2.11), formulas of Remark 1.1 on the ball and on an ellipsoid, and the number 1.12 in Section 7.3.
D. Lemma 5.1: (5.4) versus exp(3k^3/n^2) for all n <= 1500.   E. Lemma 5.2: the exponent C in Lambda_k <= n^C.
F. Multipliers mu_j of Section 7.3 against (2.9) for (N,k) = (4,3).
"""
import numpy as np
from math import lgamma, pi, exp, log, sqrt, gamma
from scipy.special import roots_legendre
from scipy.integrate import quad
rng = np.random.default_rng(7)
lam = lambda n, z: exp((n / 2 - z) * log(pi) + lgamma(z / 2) - lgamma((n - z) / 2))
loglam = lambda n, z: (n / 2 - z) * log(pi) + lgamma(z / 2) - lgamma((n - z) / 2)
kap = lambda d: exp(0.5 * d * log(pi) - lgamma(d / 2 + 1))


def part_A():
    A = [rng.normal(size=(3, 3)) for _ in range(3)]
    A = [0.25 * (a + a.T) for a in A]
    v = [rng.normal(size=3) for _ in range(3)]
    v = [0.9 * a / np.linalg.norm(a) for a in v]
    f = [lambda x, i=i: 1.5 + np.einsum('...i,ij,...j->...', x, A[i], x) + (x @ v[i]) ** 4 for i in range(3)]

    def frame(x):
        a = np.where(np.abs(x[..., :1]) < 0.6, np.array([1., 0, 0]), np.array([0, 1., 0]))
        u = np.cross(x, a); u /= np.linalg.norm(u, axis=-1, keepdims=True)
        return u, np.cross(x, u)
    # product rule on S^2
    ct, wt = roots_legendre(24); ph = 2 * pi * np.arange(48) / 48
    X = np.array([[sqrt(1 - c * c) * np.cos(p), sqrt(1 - c * c) * np.sin(p), c] for c in ct for p in ph])
    W = np.repeat(wt / 2, 48) / 48
    psi = 2 * pi * np.arange(32) / 32
    u, w = frame(X)
    circ = np.cos(psi)[:, None, None] * u[None] + np.sin(psi)[:, None, None] * w[None]
    T = [0.5 * 2 * pi * f[i](circ).mean(axis=0) for i in range(3)]
    left = np.sum(W * T[0] * T[1] * T[2])
    # convolution: x a unit vector, y = foci coordinates; |y|+|x-y| = 1/q, |y|-|x-y| = eta ; density 2/(1-q^2 eta^2)
    s, ws = roots_legendre(60)
    # variable changes that resolve the corner singularity q=1, |eta|=1
    q = 1 - ((1 - s) / 2) ** 4; wq = ws * 2 * ((1 - s) / 2) ** 3
    eta = np.sin(pi / 2 * np.sin(pi / 2 * s)); we = ws * (pi / 2) ** 2 * np.cos(pi / 2 * np.sin(pi / 2 * s)) * np.cos(pi / 2 * s)
    Q, E = np.meshgrid(q, eta, indexing='ij'); WW = np.outer(wq, we) * 2 / (1 - Q ** 2 * E ** 2)
    r1 = (1 / Q + E) / 2; r2 = (1 / Q - E) / 2
    z = (r1 ** 2 - r2 ** 2 + 1) / 2                      # component of y along x
    rad = np.sqrt(np.maximum(r1 ** 2 - z ** 2, 0))
    ph2 = 2 * pi * np.arange(24) / 24
    right = 0
    for x, uu, vv, wx in zip(X, u, w, W):
        phi = 0
        for p in ph2:
            d = np.cos(p) * uu + np.sin(p) * vv
            y = z[..., None] * x + rad[..., None] * d
            a = y / r1[..., None]; b = (x - y) / r2[..., None]
            phi += np.sum(WW * f[1](a) * f[2](b))
        right += wx * f[0](x) * phi * 2 * pi / 24
    print(f"A  product formula n=3, k=(1,1,1): left {left:.10f}  right {right:.10f}  rel.diff {left / right - 1:.1e}")
    bound = np.prod([lam(3, 1) * np.sum(W * f[i](X) ** 1.5) ** (2 / 3) for i in range(3)])
    print(f"   Theorem 3.1: {right:.8f} <= {bound:.8f}: {right <= bound}")


def part_B():
    N, k, n = 2, 1, 4
    def spd():
        M = rng.normal(size=(4, 4)); return M @ M.T / 4 + 0.6 * np.eye(4)
    Q1, Q2 = spd(), spd()
    # left side: int_{S^3} (T_1 f) g, T_1 f = |Q1|^{-1/2} lambda_4(1) (xi Q1^{-1} xi)^{-1/2}, g = (x Q2 x)^{-3/2}
    t, w = roots_legendre(60); a = (t + 1) * pi / 4; wa = w * pi / 4 * np.sin(a) * np.cos(a)
    p = 2 * pi * np.arange(80) / 80
    P, S = np.meshgrid(p, p, indexing='ij')
    left = 0
    for ai, wi in zip(a, wa):
        x = np.stack([np.cos(ai) * np.cos(P), np.cos(ai) * np.sin(P), np.sin(ai) * np.cos(S), np.sin(ai) * np.sin(S)], -1)
        Tf = lam(4, 1) / sqrt(np.linalg.det(Q1)) * np.einsum('...i,ij,...j->...', x, np.linalg.inv(Q1), x) ** -0.5
        g = np.einsum('...i,ij,...j->...', x, Q2, x) ** -1.5
        left += wi * (Tf * g).sum() * (2 * pi / 80) ** 2
    # right side; hat of (c^2+(w-a)D(w-a))^{-3/2} on R^2 is |D|^{-1/2} (2 pi/c) exp(-2 pi i a.xi - 2 pi c |D^{-1/2} xi|)
    def data(A, B, D, e):                                 # form e A e + 2 e B w + w D w in w
        Di = np.linalg.inv(D); aa = -(e @ B) @ Di
        c = np.sqrt(np.einsum('...i,ij,...j->...', e, A - B @ Di @ B.T, e)); return aa, c, Di, np.linalg.det(D)
    m = 160; th = 2 * pi * np.arange(m) / m; e = np.stack([np.cos(th), np.sin(th)], -1)
    A1, B1, D1 = Q1[:2, :2], Q1[:2, 2:], Q1[2:, 2:]
    A2, B2, D2 = Q2[:2, :2], Q2[:2, 2:], Q2[2:, 2:]
    ae, ce, D1i, d1 = data(A1, B1, D1, e)                 # phi_e(w) = F(e,w)
    bz, cz, A2i, d2 = data(D2, B2.T, A2, e)               # chi_zeta(w) = Gamma(w,zeta)
    nz = np.sqrt(np.einsum('...i,ij,...j->...', e, D1i, e)); ne = np.sqrt(np.einsum('...i,ij,...j->...', e, A2i, e))
    al = 2 * pi * (np.outer(ce, nz) + np.outer(ne, cz)); be = 2 * pi * (ae @ e.T + (bz @ e.T).T)
    C = (2 * pi) ** 2 / sqrt(d1 * d2) / np.outer(ce, cz)
    right = (C / (al + 1j * be)).sum() * (2 * pi / m) ** 2
    print(f"B  Lemma 6.1, N=2, k=1: left {left:.12f}  right {right.real:.12f} (imag {right.imag:.1e})  rel.diff {left / right.real - 1:.1e}")


def part_C():
    e1 = max(abs(k * kap(k) * lam(n, k) / ((n - k) * kap(n - k)) - 1) for n in range(2, 60) for k in range(1, n))
    e2 = max(abs(lam(n, k) * lam(n, n - k) - 1) for n in range(2, 60) for k in range(1, n))
    # Section 1.1: |I_kB_K|^k = C_{n,k}|K|^{n-k}
    e3 = 0
    for n in range(2, 30):
        for k in range(1, n):
            R = 1.3; rho = (kap(n - k) / kap(k) * R ** (n - k)) ** (1 / k)
            lhs = k * log(kap(n) * rho ** n); rhs = (2 * k - n) * log(kap(n)) + n * log(kap(n - k)) - n * log(kap(k)) + (n - k) * log(kap(n) * R ** n)
            e3 = max(e3, abs(lhs - rhs))
    print(f"C  k kappa_k lambda_n(k)=(n-k)kappa_(n-k): {e1:.1e}; lambda_n(k)lambda_n(n-k)=1: {e2:.1e}; C_(n,k): {e3:.1e}")
    # Remark 1.1(i) on an ellipsoid with semi-axes a_i: A_xi(t) = kappa_{n-1} prod(a)/h (1-t^2/h^2)^{(n-1)/2}, h = |(a_i xi_i)|
    for n in (4, 5, 6, 7):
        a = np.exp(0.4 * rng.normal(size=n)); xi = rng.normal(size=n); xi /= np.linalg.norm(xi); h = np.linalg.norm(a * xi)
        A = lambda t: kap(n - 1) * np.prod(a) / h * max(0, 1 - t * t / h / h) ** ((n - 1) / 2)
        I = quad(lambda t: (A(0) - A(t)) / t ** 2, 1e-6, h, limit=400)[0] + A(0) / h
        # Lemma 2.5: I_kE = |det A|^{1/k} A^{-t} I_kB, so rho^k = prod(a) * h^{-k} * kappa_{n-k}/kappa_k
        r2 = np.prod(a) * h ** -2 * kap(n - 2) / kap(2); r3 = np.prod(a) * h ** -3 * kap(n - 3) / kap(3)
        App = -(n - 1) * kap(n - 1) * np.prod(a) / h ** 3
        print(f"   n={n}: Remark 1.1(i) k=2: {I / pi ** 2 / r2 - 1:+.1e}, k=3: {-3 / (8 * pi ** 2) * App / r3 - 1:+.1e}")
    L = 0.6 * loglam(5, 2.5) + 0.4 * loglam(5, 1.25) - loglam(5, 2)
    print(f"   (5,2): |I_2K|/|I_2B_K| <= {exp(2.5 * L):.5f}  (paper: 1.12)")


def part_D():
    worst = 0; worst2 = 0
    for n in range(3, 1501):
        for k in range(1, (n - 1) // 2 + 1):
            m = 2 * int(n / k / 2 + 1e-12); s0, s1 = n / m, n / (m + 2)
            assert s1 < k <= s0 + 1e-9
            t = (s0 - k) / (s0 - s1)
            L = (1 - t) * loglam(n, s0) + t * loglam(n, s1) - loglam(n, k)
            worst = max(worst, L / (3 * k ** 3 / n ** 2)); worst2 = max(worst2, L / ((s1 + 2) / (4 * m * m)) if L > 1e-12 else 0)
    print(f"D  max of log(5.4) / (3k^3/n^2) for n<=1500: {worst:.4f};  max of log(5.4)/((s1+2)/(4m^2)): {worst2:.4f}  (both must be <= 1)")


def part_E():
    c = 0
    for n in list(range(3, 400)) + [1000, 3000, 10 ** 4, 10 ** 5]:
        for k in range(1, (n - 1) // 2 + 1, max(1, n // 400)):
            y = k / n; a = n / 2 * (y * log(y) - (1 - y) * log(1 - y))
            L = log(8 * n) + (1 - 2 * y) * (n / 2 * log(pi) - lgamma(n / 2 + 1)) + a - loglam(n, k)
            c = max(c, L / log(n))
    print(f"E  Lemma 5.2: sup of log(bound)/log n over the tested (n,k): {c:.3f}  (a finite constant)")


def part_F():
    # zonal Y of degree 2j on S^3: Gegenbauer C^1_{2j}(t) = U_{2j}(t); check (2.9) for k=3, H = v^perp: int_{S cap H} T_3 Y = 2 Y(v)
    from scipy.special import eval_chebyu
    for j in range(1, 7):
        mu = (-1) ** j * exp((2 - 3) * log(pi) + lgamma(j + 1.5) - lgamma(j + 0.5))
        c = 0.37; s = sqrt(1 - c * c)                      # v.e = c, projection of e to H has length s
        # S(H) = S^2, u uniform: theta.e = s*u, u uniform on [-1,1], area 4 pi
        I = 4 * pi * 0.5 * quad(lambda u: eval_chebyu(2 * j, s * u), -1, 1)[0]
        print(f"F  j={j}: mu_j*int = {mu * I:+.10f}, 2Y(v) = {2 * eval_chebyu(2 * j, c):+.10f}, |mu_j| = {abs(mu):.4f}")


for p in (part_C, part_F, part_A, part_B, part_D, part_E):
    p()

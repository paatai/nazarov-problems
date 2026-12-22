"""Small numerical controls for the audit (not part of any proof).
 1. Lemma 2.1 for random real and complex x, h, t.
 2. The iteration of Section 2 for the space X = l^2 with doubled coordinates
    (c = 2^{-1/2}) and for an l^infinity-type space, with the exact constants of the paper:
    inequalities (2.3), (2.4), (1.3) with the constant kappa.
 3. Theorem 6 for Y_N = l^1_n (complex): the extremal vector and the lower bounds.
 4. Proposition 7: the covering by the intervals and the sums of the squares.
Usage: nice -n 10 python3 checks.py
"""
import numpy as np, math
rng = np.random.default_rng(7)

def lemma21(n=400000):
    worst1 = worst2 = -1e9
    for cplx in (False, True):
        sc = 10 ** rng.uniform(-2, 2, (3, n))
        def z(s):
            a = rng.standard_normal(n) * s
            return a * np.exp(2j * np.pi * rng.random(n)) if cplx else a
        x, h, t = z(sc[0]), z(sc[1]), np.abs(rng.standard_normal(n)) * sc[2]
        ph = lambda y: np.maximum(t - np.abs(y), 0) ** 2
        lhs = (ph(x + h) + ph(x - h)) / 2
        r1 = ph(x) + np.abs(h) ** 2
        r2 = r1 - 2 * t * np.maximum(np.abs(h) - np.abs(x), 0)
        scale = t ** 2 + np.abs(x) ** 2 + np.abs(h) ** 2
        worst1 = max(worst1, ((lhs - r1) / scale).max())
        m = np.abs(x) <= t
        worst2 = max(worst2, ((lhs - r2) / scale)[m].max())
    print(f"1. Lemma 2.1: largest (left - right)/scale: {worst1:.2e}, second statement {worst2:.2e}")

class Doubled:
    """X = l^2_m, x_{2i-1} = x_{2i} = 2^{-1/2} e_i^*, c = 2^{-1/2}; complex scalars"""
    c = 2 ** -0.5
    def __init__(s, m): s.m = m; s.J = 2 * m
    def coef(s, F): return np.repeat(F, 2) / math.sqrt(2)
    def dual(s, b):
        g = (b[0::2] + b[1::2]) / math.sqrt(2)
        return (g / np.linalg.norm(g)).astype(complex)      # the worst phases are not chosen: all equal to 1
    def norm(s, F): return np.linalg.norm(F)

class Sup:
    """X = C^n with the sup norm, x_j(f) = (1/n) sum f_i conj(chi_j(i)), chi_j the characters; Bessel in L^2(1/n)"""
    def __init__(s, n):
        s.n = n; s.J = n; s.c = 2 / math.pi                 # E|sum eps b chi| >= ... : checked below for the vectors used
        s.W = np.exp(-2j * np.pi * np.outer(np.arange(n), np.arange(n)) / n) / n
    def coef(s, F): return s.W @ F
    def dual(s, b):
        best = None
        for _ in range(60):
            e = np.exp(2j * np.pi * rng.random(s.n))
            g = s.n * (s.W.conj().T @ (e * b)); f = g / np.maximum(np.abs(g), 1e-300)
            v = b @ np.abs(s.coef(f))
            if best is None or v > best[0]: best = (v, f)
        return best[1]
    def norm(s, F): return np.abs(F).max()

class Frame:
    """X = real l^2_m, x_j = rows of a random isometry R^m -> R^{2m} (a tight frame); for given b the first random f that
    satisfies the dual condition with the constant c is taken, so that many coefficients of f are small"""
    def __init__(s, m):
        s.m = m; s.J = 2 * m; Q, _ = np.linalg.qr(rng.standard_normal((2 * m, m))); s.A = Q
        s.c = 0.999 * np.linalg.norm(Q, axis=1).min()
    def coef(s, F): return s.A @ F
    def dual(s, b):
        while True:
            g = s.A.T @ (rng.choice([-1.0, 1.0], s.J) * b) + 0.3 * rng.standard_normal(s.m) / math.sqrt(s.m)
            f = g / np.linalg.norm(g)
            if b @ np.abs(s.A @ f) >= s.c: return f
    def norm(s, F): return np.linalg.norm(F)

def theorem2(sp, a, z, ss):
    """first bound of Theorem 2 with the constants of the paper: |F| <= 9 c^-3 s^-1/2, bad mass <= s"""
    c0 = (8 / 9) ** (1 / 3) * sp.c; R = 4 / c0 ** 2; mu = 2 * R; out = []
    for s in ss:
        F = np.zeros(sp.m); k = 0
        while True:
            u = z + sp.coef(F); bad = np.abs(u) < a; w = (a[bad] ** 2).sum()
            if w <= s: break
            b = np.where(bad, a, 0) / math.sqrt(w); h = R * c0 * math.sqrt(w) * sp.dual(b)
            D = lambda G: (np.maximum(R * a - np.abs(z + sp.coef(G)), 0) ** 2).sum()
            d0, dp, dm = D(F), D(F + h), D(F - h); assert min(dp, dm) <= d0 - mu * w + 1e-9
            F = F + h if dp <= dm else F - h; k += 1
        out.append(f"s={s:g}: |F|={np.linalg.norm(F):.2f} <= {9 * sp.c ** -3 * s ** -0.5:.0f}, steps {k}")
    print("2b. Theorem 2, first bound (random frame): " + "; ".join(out))

def iteration(sp, a, z, gamma, name):
    c = sp.c; g0 = 2 + 4 * math.log2(1 / c); assert gamma > g0
    # a choice with (2.2) and (2.6)
    ok = None
    for t in np.linspace(0.001, 0.5, 500):
        c0 = c * (1 - t / 10); R = 2 / c0 ** 2 * (1 + t); th = 2 - t
        if 2 * math.log(R) / math.log(th) <= gamma: ok = (c0, R, th)
    c0, R, th = ok; mu = R * (R * c0 ** 2 - 2); C1 = R * R * c0 / mu; C2 = C1 * R / (R - 1)
    C3 = 2 / (2 - th) * (1 + math.log(1 + 2 * C2)); kappa = 0.5 * (2 * C3) ** (-gamma / 2)
    F = np.zeros(sp.m if hasattr(sp, 'm') else sp.n, float if isinstance(sp, Frame) else complex); steps = 0; worst_mass = worst_cost = 0.0
    u = lambda F: z + sp.coef(F)
    n = 0; total = 0.0
    while math.exp(-th ** n) > 1e-30 and n < 60:
        rho = math.exp(-th ** n)
        mass = (a[np.abs(u(F)) < R ** (-n) * a] ** 2).sum(); worst_mass = max(worst_mass, mass / rho)
        al = R ** (-n - 1) * a; tgt = R ** (-2 * n - 2) * math.exp(-th ** (n + 1)); G = F.copy()
        while True:
            bad = np.abs(u(G)) < al; w = (al[bad] ** 2).sum()
            if w <= tgt: break
            b = np.where(bad, al, 0) / math.sqrt(w); f = sp.dual(b)
            assert abs(sp.norm(f) - 1) < 1e-9 and b @ np.abs(sp.coef(f)) >= c0 - 1e-12
            h = R * c0 * math.sqrt(w) * f
            D = lambda F: (np.maximum(R * al - np.abs(u(F)), 0) ** 2).sum()
            D0, Dp, Dm = D(G), D(G + h), D(G - h)
            assert min(Dp, Dm) <= D0 - mu * w + 1e-12 * D0
            G = G + h if Dp <= Dm else G - h; steps += 1
        cost = sp.norm(G - F); total += cost; worst_cost = max(worst_cost, cost / (C1 * R ** (-n) * rho ** (1 - th / 2)))
        F = G; n += 1
    low = np.abs(u(F)) / (a * np.log(math.e / a) ** (-gamma / 2))
    print(f"2. {name}: c={c:.3f} gamma={gamma:.2f} R={R:.2f} theta={th:.3f}; stages {n}, steps {steps}; "
          f"max mass/rho_n {worst_mass:.3f}, max cost/bound {worst_cost:.3f}, |F|={sp.norm(F):.3f} <= C2={C2:.1f}; "
          f"min |u_j|/(a_j ln^(-gamma/2)) = {low.min():.3f} >= kappa = {kappa:.1e}")

def theorem6(n=12, N=5):
    # X = l^infinity_n (complex), x_j(f) = sum_i f_i psi_j(i)/n, psi_j orthonormal in L^2(1/n); Y = l^1_n, T = id, k = 1/2
    Q, _ = np.linalg.qr(rng.standard_normal((n, N)) + 1j * rng.standard_normal((n, N))); psi = Q.T * math.sqrt(n)
    u = psi / n; beta = np.abs(u).sum(1).min(); a = rng.random(N); a /= np.linalg.norm(a)
    best = None
    for _ in range(30):                                   # coordinate ascent over the torus with restarts
        z = np.exp(2j * np.pi * rng.random(N))
        for _ in range(60):
            for j in range(N):
                r = (z * a) @ u - z[j] * a[j] * u[j]
                gr = np.exp(2j * np.pi * np.arange(2000) / 2000)
                v = np.abs(r[None, :] + gr[:, None] * a[j] * u[j][None, :]).sum(1); z[j] = gr[v.argmax()]
        y = (z * a) @ u; nn = np.abs(y).sum()
        if best is None or nn > best[0]: best = (nn, y, z)
    nn, y, z = best; phi = np.conj(y) / np.abs(y)
    val = np.abs(u @ phi); bound = 0.5 * a * np.abs(u).sum(1) ** 2 / (2 * nn)
    print(f"3. Theorem 6 (one block, l^1_{n}, N={N}): |y|={nn:.3f} <= 1; min |phi(u_j)|/bound = {(val / bound).min():.3f} >= 1; beta={beta:.3f}")

def prop7():
    ok = True; S = 0.25
    for n in range(1, 13):
        r = 2 ** (n + 4) * n * n; S += (2 * r + 1) * (n / r) ** 2
        t = min(n, 5) * rng.uniform(0.2, 1, 4000) * rng.choice([-1, 1], 4000); u = t * rng.uniform(-1, 1, 4000) * (1 - 1e-12)
        l = np.rint(-u * r / t); ok &= bool((np.abs(l) <= r).all() and (np.abs(l * t / r + u) < n / r).all())
    print(f"4. Proposition 7: covering of |u_n|<|t| for n>=|t|: {ok}; sum of squares up to n=12: {S:.5f} <= 7/16 = {7/16:.5f}")

if __name__ == '__main__':
    lemma21()
    m = 400; a = 1 / (np.arange(1, 2 * m + 1) ** 0.55); a *= math.exp(-0.5) / np.linalg.norm(a); rng.shuffle(a)
    iteration(Doubled(m), a, np.zeros(2 * m, complex), 4.6, "l^2 with doubled coordinates, z=0")
    iteration(Doubled(m), a, 0.3 * (rng.standard_normal(2 * m) + 1j * rng.standard_normal(2 * m)) * a, 4.6, "the same, random shifts of size a_j")
    fr = Frame(300); a = 1 / (np.arange(1, fr.J + 1) ** 0.55); a *= math.exp(-0.5) / np.linalg.norm(a); rng.shuffle(a)
    g = 2 + 4 * math.log2(1 / fr.c) + 0.5
    iteration(fr, a, np.zeros(fr.J), g, "real l^2_300, random tight frame of 600 functionals, z=0")
    iteration(fr, a, 0.2 * a * rng.standard_normal(fr.J), g, "the same frame, random shifts")
    theorem2(fr, a * math.exp(0.5), np.zeros(fr.J), (0.3, 0.1, 0.03, 0.01))
    n = 128; a = 1 / (np.arange(1, n + 1) ** 0.6); a *= math.exp(-0.5) / np.linalg.norm(a); rng.shuffle(a)
    iteration(Sup(n), a, np.zeros(n, complex), 5.2, "sup norm on Z/128 with the characters, z=0")
    theorem6(); prop7()

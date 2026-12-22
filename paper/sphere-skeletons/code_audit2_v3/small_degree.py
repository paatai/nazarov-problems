# Curated by Paata Ivanisvili
# Second paper audit of version 3: tests for Theorem 1.13 (Sections 9.3 and 9.4).
from fractions import Fraction as Fr
import mpmath as mp
import numpy as np
from scipy.integrate import quad
from numpy.polynomial import legendre as L, polynomial as P
from flow import field, hessian, skeleton, to_sphere

rng = np.random.default_rng(913)
chart = lambda y: (y[0] + 1j * y[1]) / (1 - y[2])


def part_a(N, eta, perturb=0.0, spread=1e-4):
    """Zeros of F and N-4 points near infinity; returns the degree of the maximum near 0."""
    B, b = N * (N - 2) / 8, N * np.sqrt((N - 2) / 6)
    assert abs(9 * b * b - 12 * N * B) < 1e-9
    z = np.roots([-B, b, -(N / 2 - eta), 0, 1]).astype(complex)
    real = np.sort(z[np.abs(z.imag) < 1e-9].real)
    assert len(real) == 2
    z = z + perturb * (rng.normal(size=4) + 1j * rng.normal(size=4))
    pts = to_sphere(z)
    if N > 4:
        e = spread * (rng.normal(size=N - 4) + 1j * rng.normal(size=N - 4))   # points 1/e near infinity
        far = to_sphere(e)
        far[:, 2] *= -1
        far[:, 1] *= -1
        pts = np.vstack([pts, far])
    M, s, out = skeleton(pts, rng, starts=3000, near=-5)
    ok = len(M) - len(s) == 2 - N
    m0 = int(np.abs([chart(q) for q in M]).argmin())
    ends = [(z_, q) for (z_, q) in out if m0 in q]
    deg = sum(q.count(m0) for (_, q) in out)
    pairs = [tuple(sorted(int(i) for i in z_)) for (z_, _) in ends]
    conn = sum(-1 in z_ + q for (z_, q) in out)
    y_eta = np.sqrt(eta / (2 * B))
    near = sorted([chart(y) for (y, _, _) in s], key=abs)[:2]
    print(f"(a) N = {N}, eta = {eta}, perturbation {perturb}: M = {len(M)}, S = {len(s)}, complete {ok}, |m| = {abs(chart(M[m0])):.4f}, degree {deg},"
          f" zero pairs of its two saddles {pairs}, |s| / y_eta = {[round(float(abs(c) / y_eta), 3) for c in near]}, unresolved separatrices {conn}")
    return deg == 2 and len(set(pairs)) == 1 and ok and conn == 0


def legendre_data(N, eps):
    n = (N - 1) // 2
    c = np.zeros(n + 1)
    for j in range(n % 2, n + 1, 2):
        c[j] = 2 * j + 1
    p = L.leg2poly(c)                                     # p = sum (2j+1) P_j
    dh = P.polyadd(P.polymul(p, p), [eps])
    h = P.polyint(dh)                                     # h(x) = x R(1-2x^2), odd
    Lam = (2 * n + 1) * (1 - (2 * n + 1) / (2 * N))
    return n, p, dh, h, Lam


def largest_eps(N):
    """h'(1)/(4 h(1)) > Lambda holds exactly for eps < this number."""
    n, p, dh, h, Lam = legendre_data(N, 0.0)
    q = (n + 1) * (n + 2) / 2
    return (q * q - 4 * Lam * q) / (4 * Lam - 1)


def exact_check(nmax=60):
    """Exact arithmetic: p(1) = int_0^1 p^2 = (n+1)(n+2)/2, and (n+1)(n+2)/8 > Lambda exactly for n >= 6."""
    P0, P1 = [Fr(1)], [Fr(0), Fr(1)]
    leg = [P0, P1]
    for j in range(1, nmax):
        c = [Fr(0)] * (j + 2)
        for i, x in enumerate(leg[j]):
            c[i + 1] += Fr(2 * j + 1, j + 1) * x
        for i, x in enumerate(leg[j - 1]):
            c[i] -= Fr(j, j + 1) * x
        leg.append(c)
    for n in range(1, nmax + 1):
        p = [Fr(0)] * (n + 1)
        for j in range(n % 2, n + 1, 2):
            for i, x in enumerate(leg[j]):
                p[i] += (2 * j + 1) * x
        q = Fr((n + 1) * (n + 2), 2)
        assert sum(p) == q
        assert sum(x * y / (i + k + 1) for i, x in enumerate(p) if x for k, y in enumerate(p) if y) == q
        for N in (2 * n + 1, 2 * n + 2):
            Lam = (2 * n + 1) * (1 - Fr(2 * n + 1, 2 * N))
            diff = q / 4 - Lam
            assert diff == (Fr(n * n - 5 * n - 2, 8) if N == 2 * n + 1 else Fr((n + 1) * (n - 6), 8) + Fr(1, 4 * (n + 1)))
            assert (diff > 0) == (n >= 6)
    print(f"(b) exact: p(1) = int_0^1 p^2 = (n+1)(n+2)/2 for n <= {nmax}; (n+1)(n+2)/8 - Lambda is as in the paper and positive exactly for n >= 6")


def amplification(N, eps):
    """log10 of the factor by which deviations normal to |z| = 1 grow from s to z = 1 (linearised flow)."""
    n, p, dh, h, Lam = legendre_data(N, eps)
    U = lambda th: P.polyval(np.sin(th / 2), dh) / P.polyval(np.sin(th / 2), h) * 0.5 * np.cos(th / 2)
    t0, t1 = 0.15, np.pi - 0.05
    z = sorted(2 * np.arcsin(r.real) for r in np.roots(p[::-1]) if abs(r.imag) < 1e-9 and 0 < r.real < 1)
    b = [t0] + [q for q in z if t0 < q < t1] + [t1]
    return (sum(quad(lambda th: Lam / U(th), u, v, limit=400)[0] for u, v in zip(b[:-1], b[1:])) + np.log(U(t1) / U(t0))) / np.log(10)


def part_b(N, eps):
    """Double precision: the circle is invariant, s = -1 is a critical point, second derivatives."""
    n, p, dh, h, Lam = legendre_data(N, eps)
    m0 = N - 1 - 2 * n
    R = np.zeros(1)
    for a in h[1::2][::-1]:                               # h(x)/x as polynomial in u = x^2 = (1-t)/2
        R = P.polyadd(P.polymul(R, [0.5, -0.5]), [a])
    t = np.roots(R[::-1])
    beta = t - np.sqrt(t - 1 + 0j) * np.sqrt(t + 1 + 0j)
    beta = np.where(np.abs(beta) < 1, beta, 1 / beta)
    vs = np.sqrt(N / (n + 0.5) - 1)
    A = to_sphere(np.concatenate([[1], beta, 1 / beta.conj()]) / vs)
    if m0:
        A = np.vstack([A, [0, 0, 1.0]])
    assert len(A) == N
    mind = min(np.linalg.norm(A[i] - A[j]) for i in range(N) for j in range(i))
    v = field(to_sphere(np.exp(1j * np.linspace(0.05, 2 * np.pi - 0.05, 400)) / vs), A)
    inv = np.abs(v[:, 2]).max() / np.abs(v).max()
    s = to_sphere(np.array([-1 / vs]))[0]
    w = np.sort(np.linalg.eigvalsh(hessian(s, A)[0])) * (2 / (1 + vs ** -2) / vs) ** 2      # in the variable z
    r, tan = P.polyval(1, dh) / P.polyval(1, h) / 4 - Lam, -P.polyval(1, dh) / P.polyval(1, h) / 4
    print(f"(b) N = {N}, n = {n}, eps = {eps:.3f}: min distance of the points {mind:.3f}, normal component of X on the circle {inv:.0e}, |X(s)| = {np.linalg.norm(field(s, A)):.0e},"
          f" second derivatives at s: formula {r:.4f}, {tan:.4f}, computed {w[1]:.4f}, {w[0]:.4f}; log10(amplification) = {amplification(N, eps):.1f}")
    return r > 0 and abs(r - w[1]) < 1e-3 and inv < 1e-10


def part_b_mp(N, eps, deltas, dps=40, seed=5):
    """Multiprecision: both descending separatrices of the saddle near -1 for perturbed configurations."""
    mp.mp.dps = dps
    n = (N - 1) // 2
    m0 = N - 1 - 2 * n
    # exact coefficients of p
    P0, P1 = [mp.mpf(1)], [mp.mpf(0), mp.mpf(1)]
    leg = [P0, P1]
    for j in range(1, n):
        a, b = leg[j], leg[j - 1]
        c = [mp.mpf(0)] * (j + 2)
        for i, x in enumerate(a):
            c[i + 1] += mp.mpf(2 * j + 1) / (j + 1) * x
        for i, x in enumerate(b):
            c[i] -= mp.mpf(j) / (j + 1) * x
        leg.append(c)
    p = [mp.mpf(0)] * (n + 1)
    for j in range(n % 2, n + 1, 2):
        for i, x in enumerate(leg[j]):
            p[i] += (2 * j + 1) * x
    sq = [mp.mpf(0)] * (2 * n + 1)
    for i, x in enumerate(p):
        for k, y in enumerate(p):
            sq[i + k] += x * y
    sq[0] += mp.mpf(eps)
    q = [sq[2 * i] / (2 * i + 1) for i in range(n + 1)]   # h(x)/x in powers of u = x^2
    us = mp.polyroots(q[::-1], maxsteps=500, extraprec=200)
    beta = []
    for u in us:
        t = 1 - 2 * u
        b = t - mp.sqrt(t - 1) * mp.sqrt(t + 1)
        beta.append(b if abs(b) < 1 else 1 / b)
    vs2 = mp.mpf(N) / (n + mp.mpf(1) / 2) - 1
    base = [mp.mpc(1)] + beta + [1 / mp.conj(b) for b in beta]
    rnd = np.random.default_rng(seed)
    res = []
    for d in deltas:
        a = [z + mp.mpf(d) * mp.mpc(rnd.normal(), rnd.normal()) * max(1, abs(z)) for z in base]

        def G(z):                                         # -grad U (Euclidean, in the variable z)
            return -mp.conj(sum(1 / (z - w) for w in a)) + N * z / (vs2 + abs(z) ** 2)

        def unit(z):
            g = G(z)
            return g / abs(g)
        z = mp.findroot(lambda x, y: (lambda g: (g.real, g.imag))(G(mp.mpc(x, y))), (mp.mpf(-1), mp.mpf(0)))
        s = mp.mpc(z[0], z[1])
        # unstable direction of the linear part of G at s: G(s+w) = alpha w + b conj(w)
        b = mp.conj(sum(1 / (s - w) ** 2 for w in a)) - N * s ** 2 / (vs2 + abs(s) ** 2) ** 2
        dirn = mp.sqrt(b / abs(b))
        ends = []
        for sg in (1, -1):
            z = s + sg * mp.mpf(10) ** (-dps // 2 + 2) * dirn
            step = mp.mpf(1) / 20
            length = 0
            out = None
            while length < 12:
                dist = [abs(z - w) for w in a]
                i = min(range(len(a)), key=lambda k: dist[k])
                if dist[i] < mp.mpf(1) / 100:
                    out = i
                    break
                near = abs(z - s)
                h = min(step, dist[i] / 6, near)
                # Gragg-Bulirsch-Stoer extrapolation of the midpoint rule, 9 levels (order 18)
                T = []
                for lev in range(1, 10):
                    m = 2 * lev
                    k = h / m
                    z0, z1 = z, z + k * unit(z)
                    for _ in range(m - 1):
                        z0, z1 = z1, z0 + 2 * k * unit(z1)
                    y = (z1 + z0 + k * unit(z1)) / 2
                    row = [y]
                    for q_, old in enumerate(T[-1] if T else []):
                        f = (mp.mpf(m) / (2 * (lev - 1 - q_))) ** 2
                        row.append(row[-1] + (row[-1] - old) / (f - 1))
                    T.append(row)
                z = T[-1][-1]
                length += h
            ends.append(out)
        res.append((d, float(abs(s + 1)), ends))
        print(f"(b) N = {N}, eps = {eps}, {dps} digits, perturbation {d:.0e}: |s' + 1| = {float(abs(s + 1)):.1e}, the descending separatrices of s' end at the points with indices {ends} (0 is the point close to 1)")
    return res


if __name__ == "__main__":
    ok = True
    for N in (4, 5, 6, 9):
        ok &= part_a(N, 0.02)
    for N in (4, 5, 7):
        ok &= part_a(N, 0.02, perturb=1e-6)
    print("part (a), maximum of degree two whose two saddles have a common pair of zeros, in all cases:", ok)
    ok = True
    exact_check(40)
    for N in (13, 14, 15, 16, 17, 18, 19, 20, 21, 22):
        ok &= part_b(N, 0.6 * largest_eps(N))
    print("part (b), s is a nondegenerate saddle and the circle is invariant, in all cases:", ok)
    print("eps_max for n = 5 (N = 11, 12), not claimed:", [round(largest_eps(N), 3) for N in (11, 12)])
    part_b_mp(13, 1.344, (0.0, 1e-15, 1e-6))

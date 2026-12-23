# Curated by Paata Ivanisvili
r"""Hostile audit A of constructor_A.md (N118): independent tests of single formulas.

1. Product formula (3.1), l = 3, for non-symmetric f_i, unequal and also COMPLEX exponents (these are used in Theorem 3, Part I):
   int_S T_{z1}f1 T_{z2}f2 T_{z3}f3 d sigma = int_S f1 (F2*F3) d sigma,   F_i = |x|^{-n+z_i} f_i(x/|x|),  z1+z2+z3 = n.
   Left side: spherical harmonics.  Right side: Monte Carlo with bounded weights.
2. Theorem 3: the closed bounds of Part I and Part II for all 1 <= k < n/2, n <= 3000.
3. Theorem 4, quaternionic class (n,k) = (8,3): via the Hopf map S^7 -> S^4 the operator T_3 has the multipliers of the
   HLS kernel |u-v|^{-3} on S^4 (composed with u -> -u), so the inequality is Lieb's inequality on S^4; numerical quotient.
4. (8.1) for cubes against balls of the same volume.
5. Theorem 3, Part I, Step 1: ||T_z f||_m <= lam(s) ||f||_{n/(n-s)}, s = n/m, z = s + i tau, m even, complex-valued even f.
6. Section 8, consequence of Proposition 5: (S)_{n,k} for n = 4 and real 0 < k < 1 (n/k not an integer).
"""
import numpy as np
from scipy.special import gammaln, loggamma, gamma, jv
from audit_star_bodies import Cls, lam

rng = np.random.default_rng(77)


def lamc(n, z, j):
    return (-1.0) ** j * np.exp((n / 2 - z) * np.log(np.pi) + loggamma(j + z / 2) - loggamma(j + (n - z) / 2))


def product_formula(n, zs, M=1_000_000, reps=6):
    S = Cls(n)
    idx = {e: i for i, e in enumerate(S.expo)}
    polys = [{(0, 0, 0): 1.0, (2, 0, 0): 0.9, (1, 1, 0): -0.8, (0, 3, 1): 1.1},
             {(0, 0, 0): 0.7, (0, 1, 1): 1.2, (2, 2, 0): 2.0, (0, 0, 2): 0.8},
             {(0, 0, 0): 1.2, (1, 0, 1): -1.0, (0, 4, 0): 0.9, (4, 0, 0): -0.5}]

    def ev(P, X):
        return sum(c * X[:, 0] ** a * X[:, 1] ** b * X[:, 2] ** d for (a, b, d), c in P.items())

    lhs = 1.0
    for P, z in zip(polys, zs):
        c = S.coef(ev(P, S.X))
        lhs = lhs * (S.B @ (lamc(n, z, S.deg) * c))
    lhs = S.w @ lhs
    a = [z.real for z in map(complex, zs)]
    om = 2 * np.pi ** (n / 2) / gamma(n / 2)

    def sph(m):
        g = rng.normal(size=(m, n))
        return g / np.linalg.norm(g, axis=1)[:, None]

    def dens(r2, al, be):      # density of v = r w with r^2/(1+r^2) ~ Beta(al/2, be/2)
        lb = gammaln(al / 2) + gammaln(be / 2) - gammaln((al + be) / 2)
        return 2 * np.exp(-lb) / om * r2 ** ((al - n) / 2) * (1 + r2) ** (-(al + be) / 2)

    out = []
    for _ in range(reps):
        th = sph(M)
        sw = rng.uniform(size=M) < 0.5
        s = np.where(sw, rng.beta(a[2] / 2, a[0] / 2, size=M), rng.beta(a[1] / 2, a[0] / 2, size=M))
        v = np.sqrt(s / (1 - s))[:, None] * sph(M)
        v[sw] = th[sw] - v[sw]
        u = th - v
        rv, ru = (v ** 2).sum(1), (u ** 2).sum(1)
        q = 0.5 * dens(rv, a[1], a[0]) + 0.5 * dens(ru, a[2], a[0])
        F2 = rv ** ((zs[1] - n) / 2) * ev(polys[1], v / np.sqrt(rv)[:, None])
        F3 = ru ** ((zs[2] - n) / 2) * ev(polys[2], u / np.sqrt(ru)[:, None])
        out.append((ev(polys[0], th) * F2 * F3 / q).mean())
    out = np.array(out)
    print("1. n=%d z=%s: left %s   right (MC) %s +- %.4f" % (n, zs, np.round(lhs, 4), np.round(out.mean(), 4),
                                                        np.abs(out - out.mean()).std() / np.sqrt(reps) + np.std(out) / np.sqrt(reps)))


def ll(n, s):
    return (n / 2 - s) * np.log(np.pi) + gammaln(s / 2) - gammaln((n - s) / 2)


def theorem3():
    worst1, worst2, worst = 0, 0, 0
    for n in list(range(3, 400)) + [500, 700, 1000, 1500, 2000, 3000]:
        k = np.arange(1, (n - 1) // 2 + 1)
        q = n / k
        m = 2 * np.floor(q / 2 + 1e-12)
        s0, s1 = n / m, n / (m + 2)
        t = (s0 - k) / (s0 - s1)
        r1 = ((1 - t) * ll(n, s0) + t * ll(n, s1) - ll(n, k)) / k
        assert r1.min() > -1e-10
        worst1 = max(worst1, (r1 / (3 * k ** 2 / n ** 2)).max())
        p, pp = n / (n - k), n / k
        # constant in (6.4): Marcinkiewicz for p <= 3/2, Riesz-Thorin between 3/2 and 2 above
        cm = lambda x: 2 ** x * x * (2 / (x - 1) + 1 / (2 - x))
        th = np.clip((1 / 1.5 - 1 / np.minimum(p, 1.999999)) / (1 / 1.5 - 1 / 2), 0, 1)
        with np.errstate(divide="ignore", invalid="ignore"):
            hl = np.where(p <= 1.5, cm(np.minimum(p, 1.5)) ** (1 / p), cm(1.5) ** ((1 - th) / 1.5))   # norm, i.e. constant^(1/p)
        la = 0.5 * (np.log(p) / p - np.log(pp) / pp)
        r2 = ((n - 1) * la + np.log(hl) + gammaln((n - k) / 2) - gammaln(k / 2) - (1 - 2 * k / n) * gammaln(n / 2)) / k
        worst2 = max(worst2, (r2 * k / np.log(n)).max())
        worst = max(worst, (np.minimum(r1, r2) * (n / np.log(n)) ** (2 / 3)).max())
    print("2. Part I : max of (1/k)log rho / (3k^2/n^2) = %.4f (claim <= 1)" % worst1)
    print("   Part II: max of (1/k)log rho * k/log n   = %.4f (claim: bounded)" % worst2)
    print("   min of both times (n/log n)^{2/3}: max   = %.4f (claim: bounded)" % worst)


class S4(Cls):
    """functions of three coordinates on S^4, all degrees 0..8 (even and odd)"""

    def __init__(self):
        super().__init__(5, D=2)
        self.expo = [(a, b, d - a - b) for d in range(9) for a in range(d + 1) for b in range(d + 1 - a)]
        self.deg = np.array([sum(e) for e in self.expo])
        Q, R = np.linalg.qr(self.mono(self.X) * np.sqrt(self.w)[:, None])
        self.R, self.B = R, Q / np.sqrt(self.w)[:, None]


def hopf():
    S = S4()
    n, k, N = 8, 3, 4
    j = S.deg
    lm = lam(n, k, j) / lam(n, k, 0)                                    # degree j on S^4 <-> degree 2j on S^7
    hls = np.exp(gammaln(j + k / 2) - gammaln(j + N - k / 2) - gammaln(k / 2) + gammaln(N - k / 2))   # kernel |u-v|^{-k} on S^N
    print("3. (8,3), Hopf class: max |lam_j - (-1)^j HLS_j| = %.1e" % np.abs(lm - (-1.0) ** j * hls).max())
    q, p = n / k, n / (n - k)
    Q = lambda c: S.norm(S.B @ (lm * c), q) / S.norm(S.B @ c, p)
    b = np.array([0.35, -0.2, 0.3])
    e = (1 + S.X @ b) ** (-(n - k) / 2)                                  # quaternion-Hermitian ellipsoid
    best = 0
    for t in range(1500):
        c = rng.normal(size=len(j)) / (1.0 + j) ** rng.uniform(0.5, 2.5) * (j <= rng.integers(1, 9))
        c[0] = 0
        g = S.B @ c
        c *= rng.uniform(0.1, 0.97) / np.abs(g).max()
        c[0] = 1
        best = max(best, Q(c))
    fin = []
    for t in range(6):
        f = np.exp(S.B @ (rng.normal(size=len(j)) / (1.0 + j) ** 1.5))
        for _ in range(200):
            h = S.B @ (lm * S.coef(f))
            v = S.B @ (lm * S.coef(np.sign(h) * np.abs(h) ** (q - 1)))
            f = np.sign(v) * (np.abs(v) / np.abs(v).max()) ** (1 / (p - 1))
        fin.append(Q(S.coef(f)))
    print("   ellipsoid %.6f; 1500 random positive f: max Q %.6f; power iteration: %s" % (Q(S.coef(e)), best, np.round(fin, 6)))


def cubes():
    for N, k in [(3, 1), (4, 2), (6, 2), (6, 3), (8, 2)]:
        l = N // k
        th = rng.normal(size=(3000, N))
        th /= np.linalg.norm(th, axis=1)[:, None]
        # geometric-linear grid in r; integrand r^{k-1} prod sinc^2(r th_i)
        r = np.concatenate([np.linspace(0, 40, 8001), np.linspace(40, 4000, 200001)[1:]])
        dr = np.diff(r)
        wr = np.concatenate([[dr[0] / 2], (dr[1:] + dr[:-1]) / 2, [dr[-1] / 2]])
        R = np.empty(len(th))
        for i, u in enumerate(th):
            mm = 8001 if np.sort(np.abs(u))[-(k + 2) // 2 if N > 3 else -2] > 0.05 else len(r)
            v = wr[:mm] * r[:mm] ** (k - 1)
            for x in u:
                v = v * np.sinc(r[:mm] * x) ** 2
            R[i] = v.sum()
        rho = (gamma(N / 2 + 1) / np.pi ** (N / 2)) ** (1 / N)
        nu, la = N / 2, N + 1 - k
        J = np.exp(gammaln(la) + gammaln(nu + (1 - la) / 2) - la * np.log(2) - 2 * gammaln((1 + la) / 2) - gammaln(nu + (1 + la) / 2))
        RB = rho ** N * (2 * np.pi * rho) ** (N - k) * J
        a = (R / RB) ** l
        print("4. N=%d k=%d l=%d: (8.1) cube/ball = %.4f +- %.4f" % (N, k, l, a.mean(), a.std() / np.sqrt(len(a))))


def complex_exponents():
    for n, m in [(6, 4), (5, 4), (9, 6), (7, 2)]:
        S = Cls(n)
        s = n / m
        worst = 0
        for t in range(300):
            tau = rng.uniform(-6, 6)
            top = rng.integers(0, 6)
            c = (rng.normal(size=len(S.deg)) + 1j * rng.normal(size=len(S.deg))) / (1.0 + S.deg) ** rng.uniform(0, 2) * (S.deg <= top)
            if t % 3 == 0:                                                # modulus of an extremal function, phase as in Step 2
                q = 1 + 0.4 * S.X[:, 0] ** 2 - 0.3 * S.X[:, 1] ** 2
                c = S.B.T @ (S.w * q ** (-(n - s - 1j * tau) / 2))
            num = S.norm(S.B @ (lamc(n, s + 1j * tau, S.deg) * c), m)
            worst = max(worst, num / (lam(n, s, 0) * S.norm(S.B @ c, n / (n - s))))
        print("5. n=%d m=%d: 300 random complex f and tau: max ||T_z f||_m/(lam(s)||f||) = %.8f" % (n, m, worst))


def small_k():
    from audit_star_bodies import part_B
    for n, k in [(4, 0.7), (4, 0.45), (8, 0.7)]:
        part_B(n, k, trials=150, asc=4, it=80)


if __name__ == "__main__":
    product_formula(6, (1, 2, 3))
    product_formula(6, (2 + 1j, 2 - 2j, 2 + 1j))
    product_formula(9, (3, 3, 3))
    product_formula(5, (2, 2, 1))
    theorem3()
    hopf()
    cubes()
    complex_exponents()
    small_k()

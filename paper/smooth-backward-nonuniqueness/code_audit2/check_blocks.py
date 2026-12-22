"""Curated by Paata Ivanisvili

Independent numerical test of Sections 2.3, 6 and 7 (sanity check, not a proof).

 A. Section 7 with toy parameters (c = 1/2; the algebra does not need c <= 1/32): A is a self-adjoint matrix with
    clusters of eigenvalues in J_k, phi_{k,j} are random unit vectors in the clusters (so r_{k,j} != 0).
    e, psi, R, f, P are built from (7.5)-(7.11), and we test
      A1  <e,psi> = 1;   A2  (Ae)' = -(I-P)e, with (Ae)' computed by differences of e;
      A3  the bounds (7.7) for D_k', and chi_k = 1 on supp p_k, eta_k = 1 on supp chi_k.
 B. Lemma 7.1(b): |Q_{k,i}(z)| <= e sqrt(i) (5/8)^i for |z-tau_k| <= 9 T_k/16, with the true c = 1/32 and large k.
 C. Lemma 6.2: min over x in [1,2] of sup_y ||(I-P_*-(x+iy)A)^{-1}|| for random and for structured P_*, ||P_*|| = 1/4.
 D. Section 2.3: the weak identity (A_0 e_0)' = -(I-P_0(t)) e_0 in H^1(T), tested against e^{inx}, by quadrature.
"""
import random
import mpmath as mp
import numpy as np

mp.mp.dps = 40
random.seed(3)


def step(r):
    if r <= 0:
        return mp.mpf(0)
    if r >= 1:
        return mp.mpf(1)
    f0, f1 = mp.exp(-1 / r), mp.exp(-1 / (1 - r))
    return f0 / (f0 + f1)


def hab(a, b, t):
    return step((t - a) / (b - a))


# ------------------------------------------------------------------ A
class Blocks:
    def __init__(self, c=mp.mpf(1) / 2, k0=20, nb=6, d=4, eps=mp.mpf("1e-3")):
        self.c, self.k0, self.ks, self.d = c, k0, list(range(k0, k0 + nb)), d
        self.rho = 1 + c / 8
        self.mu = {k: self.rho ** k for k in range(k0 - 1, k0 + nb + 1)}
        self.T = {k: mp.mpf(1) / k ** 2 for k in range(k0 - 1, k0 + nb + 2)}
        self.tau, self.sig = {k0: mp.mpf(0)}, {k0 - 1: -mp.mpf(3) / 8 * self.T[k0]}
        for k in self.ks:
            self.sig[k] = self.tau[k] + mp.mpf(3) / 8 * self.T[k]
            self.tau[k + 1] = self.sig[k] + mp.mpf(3) / 8 * self.T[k + 1]
        self.th = {k: self.T[k + 1] / 8 for k in range(k0 - 1, k0 + nb)}
        # A: for every (k,j) a cluster of 3 eigenvalues of length eps inside J_k; phi = random unit vector of its span
        self.dim = 3 * nb * d
        self.a, self.phi, self.alpha = [mp.mpf(0)] * self.dim, {}, {}
        pos = 0
        for k in self.ks:
            lo, hi = self.rho ** (-k - 1), self.rho ** (-k)
            for j in range(1, d + 1):
                centre = lo + (hi - lo) * (mp.mpf(j) - mp.mpf("0.4")) / d
                vec = [mp.mpf(0)] * self.dim
                w = [mp.mpf(random.gauss(0, 1)) for _ in range(3)]
                nrm = mp.sqrt(sum(x * x for x in w))
                for q in range(3):
                    self.a[pos] = centre + eps * (hi - lo) * (random.random() - mp.mpf("0.5"))
                    vec[pos] = w[q] / nrm
                    pos += 1
                self.phi[k, j], self.alpha[k, j] = vec, centre
        self.r = {kj: [(self.a[i] - self.alpha[kj]) * v[i] for i in range(self.dim)] for kj, v in self.phi.items()}
        self.ak = {k0: mp.mpf(1)}
        for k in self.ks[:-1]:
            self.ak[k + 1] = self.ak[k] * self.ell(k, self.sig[k]) / self.ell(k + 1, self.sig[k])

    def ell(self, k, t):
        s = t - self.tau[k]
        return mp.exp(-self.mu[k] * s - self.c * self.mu[k] / (2 * self.T[k]) * s * s)

    def Q(self, k, i, t):
        """g^{(i)}/((c mu)^i g) by the recursion g^{(i+1)} = -K s g^{(i)} - i K g^{(i-1)}, K = c mu/T."""
        s, K, m = t - self.tau[k], self.c * self.mu[k] / self.T[k], self.c * self.mu[k]
        q0, q1 = mp.mpf(1), -K * s / m
        if i == 0:
            return q0
        for n in range(1, i):
            q0, q1 = q1, (-K * s * q1) / m - n * K * q0 / m ** 2
        return q1

    def h_on(self, k, t):
        return mp.mpf(1) if k == self.k0 - 1 else hab(self.sig[k] - self.th[k] / 2, self.sig[k] - self.th[k] / 4, t)

    def h_0(self, k, t):
        return mp.mpf(1) if k == self.k0 - 1 else hab(self.sig[k] - self.th[k] / 8, self.sig[k] + self.th[k] / 8, t)

    def h_off(self, k, t):
        return hab(self.sig[k] + self.th[k] / 4, self.sig[k] + self.th[k] / 2, t)

    def chi(self, k, t):
        return self.h_on(k - 1, t) * (1 - self.h_off(k, t))

    def p(self, k, t):
        return self.h_0(k - 1, t) - self.h_0(k, t)

    def eta(self, k, t):
        s0, s1, u0, u1 = self.sig[k - 1], self.sig[k], self.th[k - 1], self.th[k]
        return hab(s0 - u0, s0 - u0 / 2, t) * (1 - hab(s1 + u1 / 2, s1 + u1, t))

    def coef(self, t):                                   # b_{k,j}
        out = {}
        for k in self.ks:
            x = self.chi(k, t)
            if x != 0:
                l = self.ak[k] * self.ell(k, t) * x
                for j in range(1, self.d + 1):
                    out[k, j] = l * self.Q(k, self.d - j, t)
        return out

    def test(self, t):
        d, h = self.d, mp.mpf(10) ** (-14)
        b = self.coef(t)
        c1 = {-3: -mp.mpf(1) / 60, -2: mp.mpf(3) / 20, -1: -mp.mpf(3) / 4, 1: mp.mpf(3) / 4, 2: -mp.mpf(3) / 20, 3: mp.mpf(1) / 60}
        db = {}
        for q, cc in c1.items():
            for kj, v in self.coef(t + q * h).items():
                db[kj] = db.get(kj, mp.mpf(0)) + cc * v / h
        psi = {(k, d): self.p(k, t) / (self.ak[k] * self.ell(k, t)) for k in self.ks if self.p(k, t) != 0}
        pairing = sum(v * b.get(kj, mp.mpf(0)) for kj, v in psi.items())
        # (Ae)' in the eigenbasis of A
        lhs = [mp.mpf(0)] * self.dim
        for kj, v in db.items():
            for i in range(self.dim):
                if self.phi[kj][i] != 0:
                    lhs[i] += v * self.a[i] * self.phi[kj][i]
        # P e = [I - B(I - cS - R)] e + (f x psi) e, with f from (7.10); chi_k' by differences
        in_phi, f_r = {}, [mp.mpf(0)] * self.dim
        for (k, j), v in b.items():
            B = self.alpha[k, j] * self.mu[k]
            Se = b.get((k, j - 1), mp.mpf(0))
            Re = self.c * self.eta(k, t) * self.Q(k, d, t) * b[k, d] if j == 1 else mp.mpf(0)
            in_phi[k, j] = v - B * (v - self.c * Se - Re)
        for k in self.ks:
            dchi = sum(cc * self.chi(k, t + q * h) for q, cc in c1.items()) / h
            if dchi != 0:
                for j in range(1, d + 1):
                    fk = self.alpha[k, j] * self.mu[k] * dchi / self.mu[k] * self.ak[k] * self.ell(k, t) * self.Q(k, d - j, t)
                    in_phi[k, j] = in_phi.get((k, j), mp.mpf(0)) + fk * pairing
        for kj, v in db.items():
            for i in range(self.dim):
                f_r[i] += v * self.r[kj][i] * pairing
        rhs = [f_r[i] for i in range(self.dim)]
        for kj in set(in_phi) | set(b):
            v = in_phi.get(kj, mp.mpf(0)) - b.get(kj, mp.mpf(0))
            for i in range(self.dim):
                if self.phi[kj][i] != 0:
                    rhs[i] += v * self.phi[kj][i]
        n = lambda z: mp.sqrt(sum(x * x for x in z))
        return abs(pairing - 1), n([lhs[i] - rhs[i] for i in range(self.dim)]) / n(lhs)


def part_A():
    S = Blocks()
    ts = [-S.T[S.k0] / 5 + (S.sig[S.ks[-2]] + S.T[S.k0] / 5) * mp.mpf(i) / 60 for i in range(61)]
    for k in S.ks[:-1]:
        ts += [S.sig[k] + S.th[k] * mp.mpf(q) / 16 for q in (-7, -5, -3, -1, 0, 1, 3, 5, 7)]
    res = [S.test(t) for t in ts]
    print(f"A   {len(ts)} times, {len(S.ks)} blocks of length {S.d}, dimension {S.dim}")
    print(f"A1  max |<e,psi> - 1| = {mp.nstr(max(r[0] for r in res), 3)}")
    print(f"A2  max |(Ae)' + (I-P)e| / |(Ae)'| = {mp.nstr(max(r[1] for r in res), 3)}")
    lo, hi, bad = mp.inf, -mp.inf, 0
    for k in S.ks[:-1]:
        for q in range(-16, 17):
            t = S.sig[k] + S.th[k] * mp.mpf(q) / 16
            D = lambda u: mp.log(S.ak[k + 1] * S.ell(k + 1, u)) - mp.log(S.ak[k] * S.ell(k, u))
            v = mp.diff(D, t) / (S.c * S.mu[k])
            lo, hi = min(lo, v), max(hi, v)
    for t in ts:
        for k in S.ks[:-1]:
            bad += (S.p(k, t) != 0 and S.chi(k, t) != 1) + (S.chi(k, t) != 0 and S.eta(k, t) != 1)
    print(f"A3  D_k'/(c mu_k) in [{mp.nstr(lo, 4)}, {mp.nstr(hi, 4)}] (claimed: [3/8, 1]);  violated support relations: {bad}")


# ------------------------------------------------------------------ B
def part_B():
    c, worst = mp.mpf(1) / 32, -mp.inf
    for k in (9000, 12000):
        mu, T = (1 + c / 8) ** k, mp.mpf(1) / k ** 2
        for ang in range(0, 24):
            z = mp.mpf(9) / 16 * T * mp.expjpi(mp.mpf(ang) / 12)
            K, m = c * mu / T, c * mu
            q0, q1 = mp.mpf(1), -K * z / m
            for i in range(1, 400):
                worst = max(worst, mp.log(abs(q1)) - (1 + mp.log(i) / 2 + i * mp.log(mp.mpf(5) / 8)))
                q0, q1 = q1, (-K * z * q1) / m - i * K * q0 / m ** 2
        print(f"B   k={k}: 8k/(5 c mu_k) = {mp.nstr(8 * k / (5 * c * mu), 3)} <= T_k/8 = {mp.nstr(T / 8, 3)};"
              f"  max of log(|Q_i|/(e sqrt(i)(5/8)^i)) over i < 400: {mp.nstr(worst, 4)} (<= 0)")


# ------------------------------------------------------------------ C
def part_C():
    rng = np.random.default_rng(5)
    ys = np.concatenate([np.linspace(-60, 60, 1201), [-1e3, 1e3, -1e6, 1e6]])
    xs = np.linspace(1, 2, 21)
    print("C   N   min_x sup_y ||(I-P-(x+iy)A)^{-1}||: worst of 30 random P_*, and P_* = shift/4 with equal eigenvalues")
    for N in (0, 1, 2, 4, 8, 12):
        worst = 0.0
        for trial in range(31):
            if trial < 30:
                inside = np.exp(rng.uniform(-np.log(11), np.log(11), N))
                outside = np.concatenate([rng.uniform(11, 100, 3), rng.uniform(0, 1 / 11, 3), -np.exp(rng.uniform(-5, 5, 4))])
                a = np.concatenate([inside, outside])
                P = rng.standard_normal((len(a), len(a)))
            else:
                a = np.concatenate([np.full(max(N, 1), 1 / 1.5), [-1.0, 50.0]])
                P = np.diag(np.ones(len(a) - 1), 1)
            P = P / np.linalg.norm(P, 2) / 4
            best = np.inf
            for x in xs:
                M = np.eye(len(a))[None] - P[None] - (x + 1j * ys)[:, None, None] * np.diag(a)[None]
                with np.errstate(divide="ignore"):                   # a singular matrix at this x counts as infinity
                    best = min(best, 1 / np.linalg.svd(M, compute_uv=False)[:, -1].min())
            if trial < 30:
                worst = max(worst, best)
        print(f"   {N:3d} {worst:20.3f} {best:20.3f}")


# ------------------------------------------------------------------ D
def part_D():
    kap, pi = mp.mpf("0.2"), mp.pi
    a = pi ** 2 / kap
    zeta = lambda x: 1 - step((abs(x) - 2 * pi / 3) / (pi / 6))
    wrap = lambda x: x - 2 * pi * mp.ceil((x - pi) / (2 * pi))
    Y = lambda x: x + 1j * kap * (1 - mp.cos(x))
    b = lambda x: 1 / (1 + 1j * kap * mp.sin(x))
    bp = lambda x: -1j * kap * mp.cos(x) * b(x) ** 2
    ts = mp.mpf("0.45")

    def U(t, x, n=0):
        """U and its x-derivative (exact except for zeta')."""
        x = wrap(x)
        tau = ts - t
        # the common factor exp(-a^2/(4 tau) + a^2/(4 tau0)) keeps the numbers of moderate size
        W = tau ** (-mp.mpf(1) / 2) * mp.exp((Y(x) + 1j * a) ** 2 / (4 * tau) + a ** 2 / (4 * TAU0))
        if n == 0:
            return zeta(x) * W
        return mp.diff(zeta, x) * W + zeta(x) * W * (Y(x) + 1j * a) / (2 * tau) / b(x)

    t0 = mp.mpf("0.15")
    TAU0 = ts - t0
    n_pts = 1600
    xs = [-pi + 2 * pi * mp.mpf(i) / n_pts for i in range(n_pts)]
    u = lambda t, x: U(t, x) + U(t, pi - x)
    ux = lambda t, x: U(t, x, 1) - U(t, pi - x, 1)
    ht = mp.mpf(10) ** (-10)
    worst = mp.mpf(0)
    vals = []
    for x in xs:
        u0 = u(t0, x)
        ut = (u(t0 + ht, x) - u(t0 - ht, x)) / (2 * ht)
        h = mp.mpf(10) ** (-10)
        uxx = (ux(t0, x + h) - ux(t0, x - h)) / (2 * h)
        q = (ut - (b(x) ** 2 * uxx + b(x) * bp(x) * ux(t0, x))) / u0
        vals.append((u0, ut, ux(t0, x), q))
    E = mp.exp(-t0)
    size = max(abs(v[1]) for v in vals)
    for n in range(0, 9):
        lhs = rhs = mp.mpc(0)
        for x, (u0, ut, u1, q) in zip(xs, vals):
            ph, dph = mp.expj(-n * x), -1j * n * mp.expj(-n * x)          # conjugate of e^{inx} and of its derivative
            lhs += E * (ut - u0) * ph
            rhs += -E * (u1 * dph + u0 * ph) + E * ((1 - b(x) ** 2) * u1 * dph - b(x) * bp(x) * u1 * ph + q * u0 * ph)
        worst = max(worst, abs(lhs - rhs) / n_pts / size)
    print(f"D   max over n <= 8 of |<(A_0 e_0)' + (I-P_0)e_0, e^(inx)>| / max|u_t| = {mp.nstr(worst, 3)}"
          f"   (kappa=0.2, tau={mp.nstr(TAU0, 3)}; sup|q| = {mp.nstr(max(abs(v[3]) for v in vals), 3)})")


if __name__ == "__main__":
    part_A()
    part_B()
    part_C()
    part_D()

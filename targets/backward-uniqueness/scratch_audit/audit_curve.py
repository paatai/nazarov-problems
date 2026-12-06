"""Hostile audit of constructor_A.md: the actual solution in REAL time t.

A. Epoch durations computed by quadrature of <AE,E> (vector form), compared with q^n T; t' = T/k.
B. g(t) := d/dt(Ax)(t) + x(t) by high-precision central differences IN REAL TIME, compared with
   eps e^{-Theta} Gamma(Theta) of (3.1); epochs up to n = 60.
C. Global Lipschitz ratio ||g(s)-g(t)|| / ||x(s)-x(t)|| over many random/structured pairs,
   including far-apart epochs and pairs with t >= t'; plus adversarial maximisation.
D. Derivative bound ||dg/dt|| <= 3k (-d||x||/dt) checked in real time.
E. Fully finite-difference-based ratio on random pairs (no closed forms at all).
Evidence only.
"""
import mpmath as mp
import numpy as np
from scipy.optimize import minimize

mp.mp.dps = 40
rng = np.random.default_rng(20261206)
# Jacobi-Anger: sin(z cos u) = 2 sum_m (-1)^m J_{2m+1}(z) cos((2m+1)u), z = pi/2
JA = [2 * (-1)**m * mp.besselj(2 * m + 1, mp.pi / 2) / (2 * m + 1) for m in range(45)]


class Spiral:
    def __init__(self, gamma0, eps=1):
        self.k = mp.mpf(gamma0) / 8
        self.q = 1 - self.k
        self.L = mp.pi**2 / (4 * self.k)
        self.T = self.L * (1 - self.k / 2)
        self.eps = mp.mpf(eps)
        self.tprime = self.T / self.k
        self._dur = {}
        self._base = {0: mp.mpf(0)}

    def I_closed(self, l):
        """int_0^l (cos^2 phi + q sin^2 phi) ds = l - k int_0^l sin^2 phi, sin^2 phi = (1 - sin((pi/2) cos u))/2."""
        U = mp.pi * l / self.L
        S = sum(c * mp.sin((2 * m + 1) * U) for m, c in enumerate(JA))
        return l - self.k * (l / 2 - self.L / (2 * mp.pi) * S)

    def base(self, n):
        """tau(nL) as a sum of quadrature-computed epoch durations (independent of Lemma T)."""
        if n not in self._base:
            self._base[n] = self.base(n - 1) + self.dur(n - 1)
        return self._base[n]

    def phi(self, l):
        return mp.pi / 4 * (1 - mp.cos(mp.pi * l / self.L))

    def E(self, Th):
        """Return (n, c0, c1): E = c0 e_n + c1 e_{n+1}."""
        n = int(mp.floor(Th / self.L))
        l = Th - n * self.L
        p = self.phi(l)
        return n, mp.cos(p), mp.sin(p)

    def AEE(self, Th):
        n, c0, c1 = self.E(Th)
        return self.q**n * c0**2 + self.q**(n + 1) * c1**2      # <AE,E> from the vector

    def dur(self, n):
        if n not in self._dur:
            self._dur[n] = mp.quad(lambda l: self.AEE(n * self.L + l), [0, self.L / 2, self.L])
        return self._dur[n]

    def tau(self, Th):
        n = int(mp.floor(Th / self.L))
        return self.base(n) + self.q**n * self.I_closed(Th - n * self.L)

    def Theta_of_t(self, t):
        assert t < self.tprime
        n = 0
        while self.base(n + 1) <= t:
            n += 1
        lo, hi = n * self.L, (n + 1) * self.L
        Th = (lo + hi) / 2
        for _ in range(300):            # safeguarded Newton on tau(Th) = t, tau' = <AE,E> > 0
            f = self.tau(Th) - t
            if abs(f) < mp.mpf(10)**(-mp.mp.dps + 8) * self.q**n:
                break
            if f > 0:
                hi = Th
            else:
                lo = Th
            nt = Th - f / self.AEE(Th)
            Th = nt if lo < nt < hi else (lo + hi) / 2
        return Th

    def x_vec(self, t, N):
        v = [mp.mpf(0)] * N
        if t >= self.tprime:
            return v
        Th = self.Theta_of_t(t)
        n, c0, c1 = self.E(Th)
        r = self.eps * mp.e**(-Th)
        v[n] = r * c0
        v[n + 1] = r * c1
        return v

    def Gamma_doc(self, Th):
        """(3.1) of the document."""
        n = int(mp.floor(Th / self.L))
        l = Th - n * self.L
        k, q, L = self.k, self.q, self.L
        p = self.phi(l)
        eta = mp.pi**2 / (4 * L) * mp.sin(mp.pi * l / L)
        s, c = mp.sin(p), mp.cos(p)
        sig = s * c
        a = 1 - k * s**2
        return n, -s * (k * sig + eta) / a, c * (k * sig + q * eta) / a


def vnorm(v):
    return mp.sqrt(sum(c**2 for c in v))


def vsub(u, v):
    return [a - b for a, b in zip(u, v)]


# ---------------------------------------------------------------- A
print("=== A. epoch durations (quadrature of <AE,E>) vs q^n T, and t' ===")
for gamma0 in [1, mp.mpf(1) / 2, mp.mpf(1) / 10]:
    S = Spiral(gamma0)
    errs = [abs(S.dur(n) / (S.q**n * S.T) - 1) for n in [0, 1, 5, 20, 60]]
    partial = S.base(61)                                    # sum of 61 quadrature durations
    resid = S.tprime - partial - S.q**61 * S.T / S.k        # remaining geometric tail
    ierr = max(abs(S.I_closed(l) - mp.quad(lambda s: S.AEE(s), [0, l])) for l in [S.L / 7, S.L / 2, S.L * 0.93])
    print(f"gamma0={float(gamma0):.3f}: max rel err dur_n/(q^n T)-1 = {float(max(errs)):.2e}; "
          f"t'={float(S.tprime):.6f} (doc {float(16*mp.pi**2/mp.mpf(gamma0)**2*(1-mp.mpf(gamma0)/16)):.6f}); "
          f"t' - sum_(n<=60) dur_n - q^61 T/k = {mp.nstr(resid, 3)}; closed-form vs quad = {mp.nstr(ierr, 3)}")

# ---------------------------------------------------------------- B
print("\n=== B. g = d/dt(Ax) + x by real-time central differences vs eps e^-Theta Gamma ===")


def g_fd(S, t, N, hrel=mp.mpf(10)**-12):
    Th = S.Theta_of_t(t)
    n = int(mp.floor(Th / S.L))
    h = S.q**n * S.T * hrel                         # h relative to the current epoch length
    xp, xm, x0 = S.x_vec(t + h, N), S.x_vec(t - h, N), S.x_vec(t, N)
    Ad = [S.q**j for j in range(N)]
    return [Ad[j] * (xp[j] - xm[j]) / (2 * h) + x0[j] for j in range(N)], x0, Th


for gamma0 in [1, mp.mpf(1) / 4]:
    S = Spiral(gamma0)
    worst = mp.mpf(0)
    eps_list = []
    for n in [0, 1, 2, 3, 7, 15, 30, 60]:
        for frac in [mp.mpf('0.013'), mp.mpf('0.31'), mp.mpf('0.5'), mp.mpf('0.77'), mp.mpf('0.999')]:
            Th = (n + frac) * S.L
            t = S.tau(Th)
            N = n + 3
            gv, x0, Th2 = g_fd(S, t, N)
            m, G0, G1 = S.Gamma_doc(Th2)
            r = S.eps * mp.e**(-Th2)
            gdoc = [mp.mpf(0)] * N
            gdoc[m] = r * G0
            gdoc[m + 1] = r * G1
            err = vnorm(vsub(gv, gdoc)) / vnorm(x0)
            worst = max(worst, err)
    print(f"gamma0={float(gamma0):.3f}: max_t ||g_fd - g_doc|| / ||x|| over epochs 0..60 = {mp.nstr(worst, 3)}")

# ---------------------------------------------------------------- C
print("\n=== C. global Lipschitz ratio (formula-based, scale-invariant), many pairs ===")


def prof_np(l, k, L):
    q = 1 - k
    p = np.pi / 4 * (1 - np.cos(np.pi * l / L))
    eta = np.pi**2 / (4 * L) * np.sin(np.pi * l / L)
    s, c = np.sin(p), np.cos(p)
    sig = s * c
    a = 1 - k * s**2
    return c, s, -s * (k * sig + eta) / a, c * (k * sig + q * eta) / a


def ratio_pairs(T1, T2, k, L):
    """ratio ||G(T1)-G(T2)|| / ||y(T1)-y(T2)||, T1 <= T2, computed after dividing by eps e^{-T1}."""
    n1 = np.floor(T1 / L).astype(int)
    n2 = np.floor(T2 / L).astype(int)
    c1, s1, P11, P12 = prof_np(T1 - n1 * L, k, L)
    c2, s2, P21, P22 = prof_np(T2 - n2 * L, k, L)
    lam = np.exp(-(T2 - T1))
    # vectors: u = (c1 at n1, s1 at n1+1) ; w = lam*(c2 at n2, s2 at n2+1)
    d = n2 - n1
    # coordinates n1, n1+1, n1+2, ... ; difference on overlap
    same = d == 0
    adj = d == 1
    far = d >= 2

    def diff_norm(a0, a1, b0, b1):
        out = np.empty_like(a0)
        out[same] = np.hypot(a0[same] - b0[same], a1[same] - b1[same])
        out[adj] = np.sqrt(a0[adj]**2 + (a1[adj] - b0[adj])**2 + b1[adj]**2)
        out[far] = np.sqrt(a0[far]**2 + a1[far]**2 + b0[far]**2 + b1[far]**2)
        return out

    num = diff_norm(P11, P12, lam * P21, lam * P22)
    den = diff_norm(c1, s1, lam * c2, lam * s2)
    return num / den


for gamma0 in [1.0, 0.5, 0.1, 0.01]:
    k = gamma0 / 8
    L = np.pi**2 / (4 * k)
    M = 400000
    res = {}
    T1 = rng.uniform(0, 40 * L, M)
    # same epoch, tiny/medium/large separations
    for name, gap in [("same/near (gap<=1e-4)", rng.uniform(0, 1e-4, M)),
                      ("same/medium (gap<=1)", rng.uniform(0, 1, M)),
                      ("any (gap<=L)", rng.uniform(0, L, M)),
                      ("adjacent/far (gap<=5L)", rng.uniform(0, 5 * L, M)),
                      ("very far (gap<=60L)", rng.uniform(0, 60 * L, M))]:
        T2 = T1 + gap
        ok = gap > 0
        rr = ratio_pairs(T1[ok], T2[ok], k, L)
        res[name] = rr.max()
    # straddling a node
    nodes = (rng.integers(1, 40, M)) * L
    T1n = nodes - rng.uniform(0, 2, M)
    T2n = nodes + rng.uniform(0, 2, M)
    res["straddle node"] = ratio_pairs(T1n, T2n, k, L).max()
    # pair with the origin (t >= t'): ratio = ||Gamma|| (since x(t)=g(t)=0)
    lgrid = np.linspace(0, L, 200001)
    c, s, P1, P2 = prof_np(lgrid, k, L)
    res["with 0 (t>=t')"] = np.hypot(P1, P2).max()
    print(f"gamma0={gamma0}: " + "; ".join(f"{kk}: {vv/k:.4f}k" for kk, vv in res.items()) + "   [bound 3k]")

# adversarial maximisation over (T1, T2)
print("\nadversarial local maximisation of the ratio (gamma0 = 1):")
k, L = 1 / 8, np.pi**2 / (4 / 8)
best = 0
for trial in range(300):
    z0 = np.array([rng.uniform(0, 6 * L), rng.uniform(1e-6, 3 * L)])
    f = lambda z: -ratio_pairs(np.array([z[0]]), np.array([z[0] + abs(z[1]) + 1e-12]), k, L)[0]
    r = minimize(f, z0, method="Nelder-Mead", options={"xatol": 1e-12, "fatol": 1e-14, "maxiter": 4000})
    best = max(best, -r.fun)
print(f"  best ratio found = {best/k:.5f} k   (bound 3k; infinitesimal sup from audit_profile: 1.57938k)")

# ---------------------------------------------------------------- D
print("\n=== D. ||dg/dt|| <= 3k * (-d||x||/dt) in real time (central differences of g_doc and ||x||) ===")
S = Spiral(1)
worst = mp.mpf(0)
for n in [0, 1, 4, 12, 40]:
    for frac in [mp.mpf('0.02'), mp.mpf('0.2'), mp.mpf('0.45'), mp.mpf('0.6'), mp.mpf('0.97')]:
        Th = (n + frac) * S.L
        t = S.tau(Th)
        h = S.q**n * S.T * mp.mpf(10)**-12
        N = n + 3

        def gdoc_t(tt):
            T_ = S.Theta_of_t(tt)
            m, G0, G1 = S.Gamma_doc(T_)
            r = S.eps * mp.e**(-T_)
            v = [mp.mpf(0)] * N
            v[m] = r * G0
            v[m + 1] = r * G1
            return v

        dg = vnorm(vsub(gdoc_t(t + h), gdoc_t(t - h))) / (2 * h)
        dnx = (vnorm(S.x_vec(t - h, N)) - vnorm(S.x_vec(t + h, N))) / (2 * h)
        worst = max(worst, dg / dnx)
print(f"  max ||dg/dt|| / (-d||x||/dt) = {mp.nstr(worst / S.k, 6)} k  (bound 3k)")

# ---------------------------------------------------------------- E
print("\n=== E. ratio from real-time finite differences only (no closed forms), random pairs ===")
S = Spiral(1)
worst = mp.mpf(0)
for _ in range(120):
    n1 = int(rng.integers(0, 6))
    n2 = n1 + int(rng.integers(0, 4))
    T1 = (n1 + mp.mpf(rng.uniform())) * S.L
    T2 = (n2 + mp.mpf(rng.uniform())) * S.L
    if T2 < T1:
        T1, T2 = T2, T1
    if T2 == T1:
        continue
    N = n2 + 3
    g1, x1, _ = g_fd(S, S.tau(T1), N)
    g2, x2, _ = g_fd(S, S.tau(T2), N)
    worst = max(worst, vnorm(vsub(g1, g2)) / vnorm(vsub(x1, x2)))
# close pairs in real time
for _ in range(60):
    n1 = int(rng.integers(0, 6))
    T1 = (n1 + mp.mpf(rng.uniform())) * S.L
    t1 = S.tau(T1)
    t2 = t1 + S.q**n1 * S.T * mp.mpf(rng.uniform()) * mp.mpf('1e-3')
    N = n1 + 4
    g1, x1, _ = g_fd(S, t1, N)
    g2, x2, _ = g_fd(S, t2, N)
    worst = max(worst, vnorm(vsub(g1, g2)) / vnorm(vsub(x1, x2)))
# pairs with t >= t'
for _ in range(40):
    T1 = mp.mpf(rng.uniform(0, 8)) * S.L
    N = int(mp.floor(T1 / S.L)) + 3
    g1, x1, _ = g_fd(S, S.tau(T1), N)
    worst = max(worst, vnorm(g1) / vnorm(x1))
print(f"  max ratio (pure FD) = {mp.nstr(worst / S.k, 6)} k  (bound 3k)")

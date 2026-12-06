"""Shared routines for the verification scripts (notation of the paper).

H(nu, x)      Hermite function H_nu(x) = e^{x^2/4} D_nu(x)  (= E Re(x+iY)^nu for x>0)
Mp(p)         the function M_p of Ivanisvili--Volberg, k = 1/(p-1):
              R = R_k, kappa = H_k'(R_k)^{1-p}, z_of_t, F, M(x, y), dual map.

All computations use mpmath; the working precision is set by the caller
(mp.mp.dps).  Run the scripts with  python3 -B script.py > script.txt
"""
import mpmath as mp


def H_kummer(nu, x):
    """H_nu(x) = 2^{nu/2} sqrt(pi) [ 1F1(-nu/2;1/2;x^2/2)/Gamma((1-nu)/2)
                   - sqrt(2) x 1F1((1-nu)/2;3/2;x^2/2)/Gamma(-nu/2) ],
    evaluated with extra digits to absorb the cancellation (~ e^{x^2/2})."""
    nu = mp.mpf(nu)
    x = mp.mpf(x)
    extra = int(x * x / 2 / mp.log(10)) + 15
    with mp.workdps(mp.mp.dps + extra):
        u = x * x / 2
        zp = mp.mp.prec + 60       # terminating series may vanish exactly
        v = mp.power(2, nu / 2) * mp.sqrt(mp.pi) * (
            mp.hyp1f1(-nu / 2, mp.mpf(1) / 2, u, zeroprec=zp) * mp.rgamma((1 - nu) / 2)
            - mp.sqrt(2) * x * mp.hyp1f1((1 - nu) / 2, mp.mpf(3) / 2, u, zeroprec=zp)
            * mp.rgamma(-nu / 2))
    return +v


def H_pcfd(nu, x):
    """H_nu(x) = e^{x^2/4} D_nu(x) (parabolic cylinder function D).
    The rounding of x^2/4 costs about 2 log10|x| digits in e^{x^2/4}; guard digits absorb it."""
    nu = mp.mpf(nu)
    x = mp.mpf(x)
    extra = 5 + (2 * int(mp.log10(abs(x))) if abs(x) > 1 else 0)
    with mp.workdps(mp.mp.dps + extra):
        v = mp.exp(x * x / 4) * mp.pcfd(nu, x)
    return +v


def H(nu, x):
    """Hermite function H_nu (Kummer formula for |x| <= 6, D_nu beyond)."""
    x = mp.mpf(x)
    if abs(x) <= 6:
        return H_kummer(nu, x)
    return H_pcfd(nu, x)


def H_integral(nu, x):
    """Direct quadrature of E Re(x+iY)^nu, Y standard Gaussian, x > 0."""
    nu = mp.mpf(nu)
    x = mp.mpf(x)
    f = lambda y: mp.re(mp.power(x + 1j * y, nu)) * mp.exp(-y * y / 2)
    pts = [-mp.inf, -8, -4, -2, -1, 0, 1, 2, 4, 8, mp.inf]
    return mp.quad(f, pts) / mp.sqrt(2 * mp.pi)


def H_tricomi(nu, x):
    """Independent formula H_nu(x) = 2^{nu/2} U(-nu/2, 1/2, x^2/2), x > 0."""
    nu = mp.mpf(nu)
    x = mp.mpf(x)
    return mp.power(2, nu / 2) * mp.hyperu(-nu / 2, mp.mpf(1) / 2, x * x / 2)


def rightmost_zero(nu, step=mp.mpf('0.01')):
    """Largest real zero of H_nu (bracketed by a downward scan, then bisection)."""
    nu = mp.mpf(nu)
    x = mp.sqrt(4 * abs(nu) + 2) + 4
    assert H(nu, x) > 0
    while H(nu, x - step) > 0:
        x -= step
    lo, hi = x - step, x               # H(lo) <= 0 < H(hi)
    tol = mp.mpf(10) ** (-mp.mp.dps + 2) * (1 + abs(x))
    while hi - lo > tol:
        mid = (lo + hi) / 2
        if H(nu, mid) > 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


class Mp:
    """The function M_p(x,y) = x^p F_k(y/x), k = 1/(p-1), and its dual U_k."""

    def __init__(self, p):
        self.p = mp.mpf(p)
        self.k = 1 / (self.p - 1)
        k = self.k
        self.R = rightmost_zero(k)
        self.Hk1R = k * H(k - 1, self.R)          # H_k'(R_k)
        self.kappa = mp.power(self.Hk1R, 1 - self.p)
        self.C = mp.power(k / (k + 1), k)          # C = (k/(k+1))^k
        self.c = self.C / (k + 1)                  # c = k^k/(k+1)^{k+1}

    # ----- the parametrisation z -> t(z) = k H_{k-1}(z)/H_k(z) on (R_k, oo)
    def t_of_z(self, z):
        return self.k * H(self.k - 1, z) / H(self.k, z)

    def z_of_t(self, t):
        """Unique z in (R_k, oo) with t(z) = t (safeguarded Newton on log t)."""
        k, R = self.k, self.R
        t = mp.mpf(t)
        lt = mp.log(t)
        lo = R
        hi = R + 1 / t + k / t + 1
        while self.t_of_z(hi) > t:
            hi = R + 2 * (hi - R)
        z = R + 1 / t if t > 1 else min(hi, max(R + 1 / t, k / t))
        if not (lo < z < hi):
            z = (lo + hi) / 2
        eps_phi = mp.mpf(10) ** (-mp.mp.dps + 6)
        eps_z = mp.mpf(10) ** (-mp.mp.dps + 3)
        for _ in range(300):
            hk = H(k, z)
            hk1 = H(k - 1, z)
            if hk <= 0:            # left of the admissible range: bisect
                lo = z
                z = (lo + hi) / 2
                continue
            phi = mp.log(k * hk1 / hk) - lt
            if abs(phi) < eps_phi:
                break
            if phi > 0:
                lo = z
            else:
                hi = z
            hkp1 = z * hk - k * hk1
            T = hk * hk - hk1 * hkp1
            dphi = -T / (hk * hk1)             # (log t)'(z)
            znew = z - phi / dphi
            if not (lo < znew < hi):
                znew = (lo + hi) / 2
            if abs(znew - z) <= eps_z * abs(z):
                z = znew
                break
            z = znew
        return z

    def F(self, t):
        t = mp.mpf(t)
        if t == 0:
            return mp.mpf(1)
        z = self.z_of_t(t)
        return H(self.k + 1, z) / mp.power(H(self.k, z), self.p)

    def M(self, x, y):
        x = mp.mpf(x)
        y = mp.mpf(abs(y))
        if x < 0:
            raise ValueError('M_p is defined for x >= 0 only')
        if x == 0:
            return -self.kappa * mp.power(y, self.p)
        if y == 0:
            return mp.power(x, self.p)
        return mp.power(x, self.p) * self.F(y / x)

    # ----- dual variables
    def U(self, P, s):
        k = self.k
        return -self.c * mp.power(s, k + 1) * H(k + 1, P / s)

    def Psi(self, P, s):
        """(x, y) = (-U_P, U_s) = (C s^k H_k(z), C k s^k H_{k-1}(z)), z = P/s."""
        k = self.k
        z = mp.mpf(P) / s
        return (self.C * mp.power(s, k) * H(k, z),
                self.C * k * mp.power(s, k) * H(k - 1, z))

    def dual_of(self, x, y):
        """(P, s) = Psi^{-1}(x, y) for x, y > 0."""
        k = self.k
        z = self.z_of_t(mp.mpf(y) / x)
        s = mp.power(mp.mpf(x) / (self.C * H(k, z)), 1 / k)
        return z * s, s

    def dual_hessian_data(self, P, s):
        """U_PP, U_Ps, U_ss and det J = U_Ps^2 - U_PP U_ss at (P, s)."""
        k, C = self.k, self.C
        z = mp.mpf(P) / s
        h1, h2 = H(k - 1, z), H(k - 2, z)
        Upp = -C * k * mp.power(s, k - 1) * h1
        Ups = C * k * (k - 1) * mp.power(s, k - 1) * h2
        Uss = C * k * mp.power(s, k - 1) * (k * h1 - (k - 1) * z * h2)
        return Upp, Ups, Uss, Ups * Ups - Upp * Uss


def M32(x, y):
    """Re (x + i y)^{3/2}, principal branch, x real, y >= 0."""
    w = mp.mpc(x, abs(y))
    if w == 0:
        return mp.mpf(0)
    return mp.re(mp.power(w, mp.mpf(3) / 2))

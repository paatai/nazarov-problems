"""Sanity checks for the blind reconstruction (evidence only, not proof).

Bodies are star bodies K = {x : |x| <= rho(arg x)} with smooth radial function rho; convexity is checked via
rho^2 + 2 rho'^2 - rho rho'' > 0.  For x(theta, s) = e^{i theta}(1 - i s) (= u(theta) + s v(theta)):
|x| = sqrt(1+s^2), arg x = theta - arctan s.  Hence r_K(theta) solves sqrt(1+s^2) = rho(theta - arctan s) and
r~_K(theta) solves sqrt(1+s^2) = rho(theta + arctan s).
"""
import numpy as np
from scipy.optimize import brentq

rng = np.random.default_rng(12345)


def make_rho(coef):
    """coef: list of (k, a_k, b_k) plus constant c0 stored as coef[0] = (0, c0, 0)."""
    def rho(psi, d=0):
        out = 0.0 * psi
        for k, a, b in coef:
            if d == 0:
                out = out + a * np.cos(k * psi) + b * np.sin(k * psi)
            elif d == 1:
                out = out - k * a * np.sin(k * psi) + k * b * np.cos(k * psi)
            elif d == 2:
                out = out - k * k * a * np.cos(k * psi) - k * k * b * np.sin(k * psi)
        return out
    return rho


def is_convex_containing_B(rho):
    psi = np.linspace(0, 2 * np.pi, 4001)
    r, r1, r2 = rho(psi), rho(psi, 1), rho(psi, 2)
    return bool(np.all(r ** 2 + 2 * r1 ** 2 - r * r2 > 0) and np.all(r > 1.0))


def r_of(rho, theta, sign):
    """sign=-1: r_K (clockwise end), sign=+1: r~_K (counterclockwise end)."""
    f = lambda s: np.sqrt(1 + s * s) - rho(theta + sign * np.arctan(s))
    return brentq(f, 0.0, 100.0, xtol=1e-15, rtol=1e-15, maxiter=500)


def rvec(rho, th, sign):
    return np.array([r_of(rho, t, sign) for t in th])


def random_body(base=1.6, amp=0.06, kmax=6):
    while True:
        coef = [(0, base, 0.0)] + [(k, amp * rng.normal() / k, amp * rng.normal() / k) for k in range(1, kmax + 1)]
        rho = make_rho(coef)
        if is_convex_containing_B(rho):
            return coef, rho


def check_identity_and_first_variation():
    coef0, rho0 = random_body()
    gcoef = [(k, 0.3 * rng.normal(), 0.3 * rng.normal()) for k in range(0, 5)]
    g = make_rho(gcoef)
    th = np.linspace(0, 2 * np.pi, 181, endpoint=False)
    r = rvec(rho0, th, -1)
    rt = rvec(rho0, th, +1)
    sig = th + 2 * np.arctan(rt)
    r_at_sig = rvec(rho0, sig, -1)
    err_id = np.max(np.abs(r_at_sig - rt))
    sig_inv = th - 2 * np.arctan(r)
    rt_at_siginv = rvec(rho0, sig_inv, +1)
    err_id2 = np.max(np.abs(rt_at_siginv - r))
    eps = 1e-5
    rho_p = lambda psi, d=0: rho0(psi, d) + eps * g(psi, d)
    rho_m = lambda psi, d=0: rho0(psi, d) - eps * g(psi, d)
    rp, rm = rvec(rho_p, th, -1), rvec(rho_m, th, -1)
    lp = rp + rvec(rho_p, th, +1)
    lm = rm + rvec(rho_m, th, +1)
    dl = (lp - lm) / (2 * eps)
    h = (rp - rm) / (2 * eps)
    h_sig = (rvec(rho_p, sig, -1) - rvec(rho_m, sig, -1)) / (2 * eps)
    dd = 1e-5
    sig_p = (th + dd) + 2 * np.arctan(rvec(rho0, th + dd, +1))
    sig_m = (th - dd) + 2 * np.arctan(rvec(rho0, th - dd, +1))
    sig_prime = (sig_p - sig_m) / (2 * dd)
    pred = h + h_sig * sig_prime
    print("identity r(sigma theta) = r~(theta): max err %.2e ; r~(sigma^-1 theta) = r(theta): %.2e" % (err_id, err_id2))
    print("first variation: max |d_t l - (h + (h o sigma) sigma')| = %.2e  (scale of d_t l: %.2e)"
          % (np.max(np.abs(dl - pred)), np.max(np.abs(dl))))
    print("min sigma' = %.3f, max sigma' = %.3f" % (sig_prime.min(), sig_prime.max()))


def check_sign_lemma(trials=40, npts=200):
    """Pointwise lemma: sgn(r1 - r2)(sigma_1 theta) = sgn(r~1 - r~2)(theta), for ANY two bodies of the class."""
    bad = 0
    tot = 0
    for _ in range(trials):
        _, rho1 = random_body(amp=0.15)
        _, rho2 = random_body(amp=0.15)
        th = rng.uniform(0, 2 * np.pi, npts)
        rt1, rt2 = rvec(rho1, th, +1), rvec(rho2, th, +1)
        s1 = th + 2 * np.arctan(rt1)
        s2 = th + 2 * np.arctan(rt2)
        a = np.sign(rvec(rho1, s1, -1) - rvec(rho2, s1, -1))
        b = np.sign(rt1 - rt2)
        c = np.sign(rvec(rho1, s2, -1) - rvec(rho2, s2, -1))
        mask = np.abs(rt1 - rt2) > 1e-9
        bad += int(np.sum((a != b)[mask]) + np.sum((c != b)[mask]))
        tot += 2 * int(np.sum(mask))
    print("sign lemma: %d violations out of %d tests" % (bad, tot))


def check_T_jacobian():
    """Chord map T(theta, r) = (theta + 2 arctan(l(theta) - r), l(theta) - r): det DT = -1 for any C^1 l."""
    _, rho = random_body()
    lfun = lambda t: r_of(rho, t, -1) + r_of(rho, t, +1)
    worst = 0.0
    for _ in range(30):
        t0 = rng.uniform(0, 2 * np.pi)
        L = lfun(t0)
        r0 = rng.uniform(0.05, 0.95) * L
        e = 1e-6
        def T(t, r):
            w = lfun(t) - r
            return np.array([t + 2 * np.arctan(w), w])
        J = np.column_stack([(T(t0 + e, r0) - T(t0 - e, r0)) / (2 * e), (T(t0, r0 + e) - T(t0, r0 - e)) / (2 * e)])
        worst = max(worst, abs(np.linalg.det(J) + 1))
    print("chord map: max |det DT + 1| = %.2e" % worst)


def check_area_identity(trials=10):
    """Single-body identity behind the area argument:
    int_{sigma a}^{sigma b} r = int_a^b r~ + log(1 + r~(b)^2) - log(1 + r~(a)^2)."""
    from scipy.integrate import quad
    worst = 0.0
    for _ in range(trials):
        _, rho = random_body(amp=0.15)
        a = rng.uniform(0, 2 * np.pi)
        b = a + rng.uniform(0.1, 2 * np.pi)
        sa = a + 2 * np.arctan(r_of(rho, a, +1))
        sb = b + 2 * np.arctan(r_of(rho, b, +1))
        lhs = quad(lambda y: r_of(rho, y, -1), sa, sb, limit=200, epsabs=1e-12)[0]
        rta, rtb = r_of(rho, a, +1), r_of(rho, b, +1)
        rhs = quad(lambda y: r_of(rho, y, +1), a, b, limit=200, epsabs=1e-12)[0] + np.log1p(rtb ** 2) - np.log1p(rta ** 2)
        worst = max(worst, abs(lhs - rhs))
    print("area identity (one body): max |lhs - rhs| = %.2e" % worst)


if __name__ == "__main__":
    check_identity_and_first_variation()
    check_sign_lemma()
    check_T_jacobian()
    check_area_identity()

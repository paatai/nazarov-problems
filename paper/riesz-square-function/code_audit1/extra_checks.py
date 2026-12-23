"""Two more checks (evidence, not used in proofs).

(A) Formula (1.5) at x = 0 for d mu = 1_{B(0,1)} dx: Q_0(mu) = 2 int_B |y|^{-s-1} [U(y) - y.grad U(y) - U(0)] dy, U = |.|^{1-s} * mu,
    computed by quadrature, against int b_0(tau) sigma(S) / ((d-s)^2 + tau^2) dtau.
(B) The formula of Section 10 (s = d-1) for the same measure: left side in closed form, right side by quadrature.
"""
import numpy as np
from scipy.special import gamma
from multipliers import b_norm, c0, panels


def sph(k):
    """surface measure of the unit sphere of R^k"""
    return 2 * np.pi ** (k / 2) / gamma(k / 2)


def graded(a, b, sing, n=26):
    """edges on [a, b], refined geometrically towards the point sing"""
    e = [a, b]
    if a < sing < b:
        e.append(sing)
    for k in range(n):
        h = 2.0 ** -k
        e += [sing + h * (b - sing), sing - h * (sing - a)]
    e = np.unique(np.array([x for x in e if a <= x <= b]))
    return e[np.concatenate([[True], np.diff(e) > 1e-15])]


def one_minus_y_grad_U(a, s, d):
    """(1 - y.grad)U at |y| = a: integrate (1 - y.grad_y)|y-z|^{1-s} over |z| < 1 in polar coordinates about y"""
    # z = y + t w, w.e = cos(th), |z| < 1  <=>  t < t*(th);   (1 - y.grad_y)|y-z|^{1-s} = t^{1-s} - (1-s) t^{-s} * (-(a cos th))
    th, w = panels(np.linspace(0, np.pi, 13))
    c = np.cos(th)
    ts = -a * c + np.sqrt(1 - a * a * np.sin(th) ** 2)
    # int_0^{t*} t^{d-1} [ t^{1-s} + (1-s) a cos(th) t^{-s} ] dt
    val = ts ** (d + 1 - s) / (d + 1 - s) + (1 - s) * a * c * ts ** (d - s) / (d - s)
    return sph(d - 1) * np.sum(w * np.sin(th) ** (d - 2) * val)


def check_A(s, d):
    U0 = sph(d) / (d + 1 - s)
    aa, wa = panels(np.concatenate([[1e-3], 2.0 ** np.arange(-9, 1)]))
    f = np.array([one_minus_y_grad_U(a, s, d) - U0 for a in aa])
    direct = 2 * sph(d) * np.sum(wa * aa ** (d - s - 2) * f)
    # for a < 1e-3 the bracket is const * a^2
    direct += 2 * sph(d) * (one_minus_y_grad_U(1e-2, s, d) - U0) * 1e4 * 1e-3 ** (d - s + 1) / (d - s + 1)
    tt, wt = panels(np.concatenate([[0], 2.0 ** np.arange(-8, 22)]))
    mult = 2 * np.sum(wt * c0(s, d) / np.pi * b_norm(0, tt, s, d) * sph(d) / ((d - s) ** 2 + tt ** 2))
    return direct, mult


def check_B(d):
    sig = sph(d)
    A, c = sig / 2, (d - 2) * sig / (2 * d)

    def U(r):
        return np.where(r <= 1, A - c * r * r, sig / d * np.maximum(r, 1e-300) ** (2.0 - d))

    def dU(r):
        return np.where(r <= 1, -2 * c * r, -(d - 2) * sig / d * np.maximum(r, 1e-300) ** (1.0 - d))

    def inner(a):
        th, w = panels(np.linspace(0, np.pi, 9))
        tot = 0.0
        for t0, w0 in zip(th, w):
            co = np.cos(t0)
            ts = -a * co + np.sqrt(1 - (a * np.sin(t0)) ** 2)
            v = c * c * ts * ts / 2                      # inside the ball the bracket is -c t^2
            t, wt = panels(ts + np.concatenate([[0], 2.0 ** np.arange(-4, 14)]))
            r = np.sqrt(a * a + 2 * a * t * co + t * t)
            br = t * dU(r) * (t + a * co) / r - U(r) + U(np.array(a))
            v += np.sum(wt * br * br / t ** 3)
            T = t[-1]
            v += float(U(np.array(a))) ** 2 / (2 * T * T)
            tot += w0 * np.sin(t0) ** (d - 2) * v
        return sph(d - 1) * tot
    aa, wa = panels(np.linspace(0, 1, 4))
    rhs = d / ((d - 2) ** 2 * sig) * sig * np.sum(wa * aa ** (d - 1) * np.array([inner(a) for a in aa]))
    return sig ** 3 / (d * d * (d + 2)), rhs


if __name__ == "__main__":
    print("(A) Q_0 of the unit ball: direct quadrature / formula (1.5)")
    for s, d in [(1.5, 3), (2.0, 3), (2.5, 5), (3.5, 6), (5.0, 11), (6.0, 12)]:
        u, v = check_A(s, d)
        print(f"  s={s} d={d}: {u:.8g}  {v:.8g}", flush=True)
    print("(B) Section 10, unit ball: int |K*mu|^2 dmu / right side")
    for d in (3, 4, 6):
        u, v = check_B(d)
        print(f"  d={d}: {u:.8g}  {v:.8g}", flush=True)

"""Numerical run of the construction in the report (sanity check, not part of the proof).

Upper family: s -> s + D(s), lower family: e*(d') = e*(d) + w(s), s' = s + d',
w(s) = e(D(s)) - e(D(g^{-1}(s))), e(x) = tan(pi/4+x/2), e*(x) = -e(-x).
State of the lower family at a reference point z: E(y) = Q*(d(y)) - Q(a), positions z + y d(y).
Checked: (1) the mean of E is conserved exactly; (2) a slow transition a -> a/2 creates a tiny defect;
(3) one correction removes the low modes of a defect up to a quadratic error.
"""
import numpy as np

e = lambda x: np.tan(np.pi / 4 + x / 2)
es = lambda x: np.tan(x / 2 - np.pi / 4)
einv = lambda v: 2 * np.arctan(v) - np.pi / 2
esinv = lambda v: 2 * np.arctan(v) + np.pi / 2
# Q(x) = int_0^x t/(1-sin t) dt = x tan(pi/4+x/2) + 2 log cos(pi/4+x/2) + log 2,  Q*(x) = Q-type with -x
Q = lambda x: x * e(x) + 2 * np.log(np.cos(np.pi / 4 + x / 2)) + np.log(2)
Qs = lambda x: Q(-x)


def inv(fun, val, lo, hi):
    lo, hi = np.full_like(val, lo), np.full_like(val, hi)
    for _ in range(80):
        mid = (lo + hi) / 2
        up = fun(mid) < val
        lo, hi = np.where(up, mid, lo), np.where(up, hi, mid)
    return (lo + hi) / 2


def bump_step(x):
    """C^infinity, 1 for x<=1/4, 0 for x>=3/4"""
    t = np.clip((x - 0.25) / 0.5, 1e-9, 1 - 1e-9)
    f = lambda u: np.exp(-1 / u)
    return f(1 - t) / (f(1 - t) + f(t))


def ginv(D, s, a):
    x = s - a
    for _ in range(60):
        x = s - D(x)
    return x


def run(D, a_in, a_out, E, z_out, steps):
    """push the lower family with state E (samples at y=j/n) from z=0 through D; new state at z_out"""
    n = len(E)
    y = np.arange(n) / n
    d = inv(Qs, Q(a_in) + E, 0.0, 1.0)
    s = y * d
    for _ in range(steps):
        w = e(D(s)) - e(D(ginv(D, s, a_in)))
        d = esinv(es(d) + w)
        s = s + d
    Y = (s - z_out) / d
    Eo = Qs(d) - Q(a_out)
    return Y, Eo


def resample(Y, Eo, n):
    o = np.argsort(Y % 1)
    x, v = (Y % 1)[o], Eo[o]
    return np.interp(np.arange(n) / n, np.r_[x[-1] - 1, x, x[0] + 1], np.r_[v[-1], v, v[0]])


def mean_in_label(Y, Eo):
    dY = (np.roll(Y, -1) - Y)
    dY[-1] += 1
    return np.sum((Eo + np.roll(Eo, -1)) / 2 * dY)


if __name__ == "__main__":
    n = 2048
    a = 0.02
    print("transition a -> a/2, incoming constant state")
    for W in (0.1, 0.2, 0.4, 0.8):
        D = lambda s: a / 2 + (a / 2) * bump_step(s / W)
        Y, Eo = run(D, a, a / 2, np.zeros(n), W, int(3 * W / a) + 10)
        print(f"  a/W={a/W:.3f}: max|E_out|/a^2={np.max(np.abs(Eo))/a**2:.2e}, "
              f"|mean|/a^2={abs(mean_in_label(Y, Eo))/a**2:.1e}")
    print("correction on a plateau")
    kern = lambda x: np.where((x > 2) & (x < 3), np.exp(-1 / np.clip((x - 2) * (3 - x), 1e-9, None)), 0)
    xs = np.linspace(0, 5, 50001)
    cum = np.concatenate([[0], np.cumsum((kern(xs)[1:] + kern(xs)[:-1]) / 2 * np.diff(xs))])
    cum /= cum[-1]
    C = lambda x: np.interp(x, xs, cum) - np.interp(x - 1, xs, cum)      # sum over shifts = 1
    b = float(inv(Qs, np.array([Q(a)]), 0.0, 1.0)[0])
    kap = (b - a) / b
    J = int(1 / (2 * kap))
    y = np.arange(n) / n
    for amp in (1e-3, 1e-4, 1e-5):
        E = amp * a ** 2 * (np.cos(2 * np.pi * y) + 0.3 * np.sin(6 * np.pi * y))
        j = np.array([1, 3])
        c = np.array([amp * a ** 2 * 0.5, amp * a ** 2 * 0.3 / 2j])
        nu_j = -c / (b * (1 - np.exp(2j * np.pi * j * kap)))
        nu = lambda x: 2 * np.real(sum(nu_j[i] * np.exp(2j * np.pi * j[i] * x) for i in range(2)))
        D = lambda s: einv(e(a) + C(s / b) * nu(s / b))
        Y, Eo = run(D, a, a, E, 0.0, 10)
        print(f"  amplitude {amp:.0e} a^2: before {np.max(np.abs(E))/a**2:.2e} a^2, after "
              f"{np.max(np.abs(Eo))/a**2:.2e} a^2, |mean| after {abs(mean_in_label(Y, Eo))/a**2:.1e} a^2"
              f"   (kappa={kap:.4f}, J={J})")

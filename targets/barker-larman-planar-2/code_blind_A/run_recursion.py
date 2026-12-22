"""Several stages of the construction of Section 7 (sanity check, not part of the proof).

Prints max|E_r|/a_r^2 for the defect E_r of the lower family at the start of stage r,
with the corrections of Lemma 7 switched on and off, and the mean value of E_r (should be 0).
(Here the transition zone starts 8b_r behind z_r, which allows moderate ratios a_r/W_r.)
"""
import numpy as np
from scipy.interpolate import CubicSpline
from check_landing import e, es, einv, esinv, Q, Qs, inv, bump_step

A0, W0, STAGES, n = 0.02, 0.6, 8, 2048
xs = np.linspace(0, 5, 200001)
kern = np.where((xs > 2) & (xs < 3), np.exp(-1 / np.clip((xs - 2) * (3 - xs), 1e-9, None)), 0)
cum = np.concatenate([[0], np.cumsum((kern[1:] + kern[:-1]) / 2 * np.diff(xs))])
cum /= cum[-1]
cumsp = CubicSpline(xs[::20], cum[::20])
step = lambda x: np.where(x <= 2, 0.0, np.where(x >= 3, 1.0, cumsp(np.clip(x, 0, 5))))
chi1 = lambda x: step(x) - step(x - 1)


def cutoff(t):
    t = np.abs(t)
    f = lambda u: np.exp(-1 / np.clip(u, 1e-12, None))
    return np.where(t <= 0.5, 1.0, np.where(t >= 1, 0.0, f(2 * (1 - t)) / (f(2 * (1 - t)) + f(2 * (t - 0.5)))))


def stage(E, a, W, correct):
    b = float(inv(Qs, np.array([Q(a)]), 0.0, 1.0)[0])
    kap = (b - a) / b
    Na = int(1 / (2 * kap))
    c = np.fft.fft(E) / n
    j = np.fft.fftfreq(n, 1 / n)
    sel = (np.abs(j) > 0) & (np.abs(j) < Na)
    nu_j = np.zeros(n, complex)
    if correct:
        nu_j[sel] = -cutoff(j[sel] / Na) * c[sel] / (b * (1 - np.exp(2j * np.pi * j[sel] * kap)))
    grid = np.arange(n + 1) / n
    vals = np.real(np.fft.ifft(nu_j) * n)
    nu = CubicSpline(grid, np.r_[vals, vals[0]], bc_type='periodic')
    off = 8 * b                 # the transition starts after the correction zone (2b, 6b)
    D = lambda s: np.where(s < off, einv(e(a) + chi1(s / b) * nu((s / b) % 1)),
                           a / 2 + (a / 2) * bump_step((s - off) / W))
    y = np.arange(n) / n
    d = inv(Qs, Q(a) + E, 0.0, 1.0)
    s = y * d
    for _ in range(int(3 * W / a) + 25):
        x = s - a
        for _ in range(25):
            x = s - D(x)
        d = esinv(es(d) + e(D(s)) - e(D(x)))
        s = s + d
    Y, Eo = (s - W - off) / d, Qs(d) - Q(a / 2)
    Y = Y - np.floor(Y[0])
    if np.any(np.diff(np.r_[Y, Y[0] + 1]) <= 0) or not np.all(np.isfinite(Y)):
        return None, 0.0
    sp = CubicSpline(np.r_[Y, Y[0] + 1], np.r_[Eo, Eo[0]], bc_type='periodic')
    dY = CubicSpline(np.r_[y, 1.0], np.r_[Y - y, Y[0]], bc_type='periodic').derivative()(y) + 1
    return sp(Y[0] + (y - Y[0]) % 1), float(np.mean(Eo * dY))


if __name__ == "__main__":
    for correct in (True, False):
        E, a = np.zeros(n), A0
        print("corrections", "on" if correct else "off")
        for r in range(STAGES):
            W = W0 / (r + 1) ** 2
            E, m = stage(E, a, W, correct)
            a /= 2
            if E is None:
                print(f"  r={r+1}: the lower orbits are no longer ordered / do not land")
                break
            print(f"  r={r+1}: a_r={a:.2e}  a/W={2*a/W:.3f}  max|E_r|/a_r^2={np.max(np.abs(E))/a**2:.2e}"
                  f"  |mean|/a_r^2={abs(m)/a**2:.1e}")

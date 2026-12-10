# Numerical test (evidence only) of the one-dimensional mixed inequality (7.1) of constructor_C.md:
#   R_p(a) = int (1+a'^2)^{p/2} dgamma / ( int phi_p(a) dgamma - |int a dgamma|^p ) >= 1,
#   phi_p(t) = (|1+t|^p + |1-t|^p)/2,
# i.e. Phi_p(x_1 + a(y)) >= 0 on {-1,1} x R.  a is piecewise linear on [-L, L], constant outside.
# For each scale r we minimise R over a = m + r * (b - mean b)/||b - mean b||_{L2(gamma)}, (b, m) free.
import numpy as np
from scipy.optimize import minimize
from scipy.special import ndtr

L, N = 6.0, 121
y = np.linspace(-L, L, N)
h = y[1] - y[0]
glx, glw = np.polynomial.legendre.leggauss(6)
mid = (y[:-1] + y[1:]) / 2
nodes = mid[:, None] + (h / 2) * glx[None, :]
wts = (h / 2) * glw[None, :] * np.exp(-nodes ** 2 / 2) / np.sqrt(2 * np.pi)
tail = ndtr(-L)
cellmass = ndtr(y[1:]) - ndtr(y[:-1])
tt = (nodes - y[:-1, None]) / h


def parts(a, p):
    slope = np.diff(a) / h
    num = np.sum(cellmass * (1 + slope ** 2) ** (p / 2)) + 2 * tail
    av = a[:-1, None] * (1 - tt) + a[1:, None] * tt
    E_phi = np.sum(wts * 0.5 * (np.abs(1 + av) ** p + np.abs(1 - av) ** p))
    E_phi += tail * 0.5 * (abs(1 + a[0]) ** p + abs(1 - a[0]) ** p + abs(1 + a[-1]) ** p + abs(1 - a[-1]) ** p)
    mean = np.sum(wts * av) + tail * (a[0] + a[-1])
    m2 = np.sum(wts * av ** 2) + tail * (a[0] ** 2 + a[-1] ** 2)
    return num, E_phi, mean, m2


def shape(z, r):
    b, m = z[:-1], z[-1]
    _, _, mb, m2b = parts(b, 2.0)
    sd = np.sqrt(max(m2b - mb ** 2, 1e-300))
    return m + r * (b - mb) / sd


def ratio(z, p, r):
    num, E_phi, mean, _ = parts(shape(z, r), p)
    den = E_phi - abs(mean) ** p
    return num / den if den > 0 else 10.0 + num


rng = np.random.default_rng(1)
print("p      r      best R      R-1       (R-1)/delta   mean m   slope a'(0)")
for p in [1.6, 1.9, 1.99]:
    for r in [0.1, 1.0, 10.0]:
        best = None
        starts = [np.append(y.copy(), 0.0), np.append(y.copy(), 0.5 * r)]
        for _ in range(2):
            c = rng.normal(size=4)
            starts.append(np.append(c[0] * y + c[1] * (y ** 2 - 1) + c[2] * np.tanh(2 * y) + c[3] * np.abs(y), rng.normal()))
        for z0 in starts:
            res = minimize(ratio, z0, args=(p, r), method="L-BFGS-B", options={"maxiter": 300})
            if best is None or res.fun < best.fun:
                best = res
        a = shape(best.x, r)
        _, _, mean, _ = parts(a, p)
        i0 = N // 2
        print("%.2f  %5.1f  %.8f  %.2e  %9.4f   %+.3f   %.3f" % (p, r, best.fun, best.fun - 1, (best.fun - 1) / (2 - p), mean,
                                                            (a[i0 + 1] - a[i0 - 1]) / (2 * h)), flush=True)

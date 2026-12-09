"""Constructor E, evidence only (float64): the arc dynamics of a near-solution body.

For a doubly symmetric body rho = sum c_k cos(k phi) (coefficient file of code_A), computes
  - rho(pi/4) - sqrt2 (membership of the G-class {rho(pi/4) = sqrt2}),
  - chi = R^{-1} sigma, psi = sigma R^{-1}, tau = psi chi = sigma^2 on I0 = [0, pi/2],
  - the multipliers of chi, psi, tau at the end points 0 and pi/2,
  - the Koenigs/Fatou coordinate t of chi (t(chi x) = t(x) + 1) and the drift a(t) = t(tau x) - t(x),
  - the normal-form prediction a ~ (2/3) w for comparison.
Usage: python dynamics_E.py coeffs.txt [coeffs2.txt ...]
"""
import sys
import numpy as np


def load(fn):
    ks, cs = [], []
    for line in open(fn):
        if line.startswith("#") or not line.strip():
            continue
        k, c = line.split()[:2]
        ks.append(int(k))
        cs.append(float(c))
    c = np.zeros(max(ks) + 1)
    c[ks] = cs
    return c


class Body:
    def __init__(self, c):
        self.c = c
        self.m = np.arange(len(c))

    def rho(self, p):
        return np.cos(np.multiply.outer(p, self.m)) @ self.c

    def drho(self, p):
        return -(np.sin(np.multiply.outer(p, self.m)) * self.m) @ self.c

    def r(self, th):
        th = np.atleast_1d(np.asarray(th, float))
        a = th - np.arccos(1 / self.c[0])
        for _ in range(60):
            g = self.rho(a) * np.cos(a - th) - 1
            gp = self.drho(a) * np.cos(a - th) - self.rho(a) * np.sin(a - th)
            st = g / gp
            a = a - st
            if np.max(np.abs(st)) < 1e-14:
                break
        return np.tan(th - a)

    def sigma(self, th):
        return th + 2 * np.arctan(self.r(-np.asarray(th, float)))

    def chi(self, x):
        return self.sigma(x) - np.pi / 2

    def psi(self, x):
        return self.sigma(np.asarray(x, float) - np.pi / 2)

    def tau(self, x):
        return self.psi(self.chi(x))


def deriv(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


def koenigs(B, p, lam, xs, tol=1e-5):
    """h(x) = lim (chi^n x - p)/lam^n with a quadratic correction; returns log|h| / log lam."""
    h2 = 1e-4
    c2 = (B.chi(np.array([p + h2]))[0] - 2 * B.chi(np.array([p]))[0] + B.chi(np.array([p - h2]))[0]) / (2 * h2 ** 2)
    b = c2 / (lam * (1 - lam))
    y = np.array(xs, float)
    n = np.zeros_like(y)
    for _ in range(4000):
        act = np.abs(y - p) > tol
        if not act.any():
            break
        y[act] = B.chi(y[act])
        n[act] += 1
    hy = (y - p) + b * (y - p) ** 2
    return (np.log(np.abs(hy)) - n * np.log(lam)) / np.log(lam)


def main(fn):
    c = load(fn)
    B = Body(c)
    delta = c[2]
    print(f"# {fn}")
    print(f"delta = c2 = {delta:.6g},  rho(pi/4) - sqrt2 = {B.rho(np.array([np.pi/4]))[0] - np.sqrt(2):.3e}")
    print(f"sigma(0) - pi/2 = {B.sigma(np.array([0.0]))[0] - np.pi/2:.3e},  sigma(pi/2) - pi = {B.sigma(np.array([np.pi/2]))[0] - np.pi:.3e}")
    e = np.array([0.0, np.pi / 2])
    lam = deriv(B.chi, e)
    mu = deriv(B.psi, e)
    ta = deriv(B.tau, e)
    print(f"chi'(0), chi'(pi/2)   = {lam[0]:.10f}  {lam[1]:.10f}   (product {lam[0]*lam[1]:.10f})")
    print(f"psi'(0), psi'(pi/2)   = {mu[0]:.10f}  {mu[1]:.10f}")
    print(f"tau'(0)-1, tau'(pi/2)-1 = {ta[0]-1:.3e}  {ta[1]-1:.3e}   (area identity: exact solutions give 0)")
    xm = np.array([np.pi / 4])
    print(f"chi(pi/4)-pi/4 = {B.chi(xm)[0]-np.pi/4:.6f},  psi(pi/4)-pi/4 = {B.psi(xm)[0]-np.pi/4:.6f},  tau(pi/4)-pi/4 = {B.tau(xm)[0]-np.pi/4:.3e}")
    p = 0.0 if lam[0] < 1 else np.pi / 2
    lp = lam[0] if lam[0] < 1 else lam[1]
    q = np.pi / 2 - p
    print(f"attractor of chi: {p:.4f} (multiplier {lp:.6f}); repeller {q:.4f}; tau moves toward {'0' if B.tau(xm)[0] < np.pi/4 else 'pi/2'}")
    xs = np.linspace(0, np.pi / 2, 2001)[1:-1]
    xs = xs[(np.abs(xs - p) > 1e-3) & (np.abs(xs - q) > 1e-3)]
    t = koenigs(B, p, lp, xs)
    tt = koenigs(B, p, lp, B.tau(xs))
    tc = koenigs(B, p, lp, B.chi(xs))
    print(f"check t(chi x) - t(x) - 1: max {np.max(np.abs(tc - t - 1)):.2e}")
    a = tt - t
    th = xs
    w = (B.r(th) - B.r(th + np.pi / 2)) / 2
    xi = xs - B.chi(xs)
    pred = (B.tau(xs) - xs) / (B.chi(xs) - xs)
    i = np.argmax(a)
    print(f"Fatou-time span of I0 at 1e-3 from the ends: t in [{t.min():.2f}, {t.max():.2f}]")
    print(f"drift a(t): min {a.min():.4e}, max {a.max():.6f} at x = {xs[i]:.4f};  a_max/delta = {a.max()/delta:.4f}")
    print(f"  ratio (tau-id)/(chi-id) max = {pred.max():.6f};  (2/3) max|w| = {2/3*np.max(np.abs(w)):.6f};  max|w|/delta = {np.max(np.abs(w))/delta:.5f}")
    print(f"  one-signed drift: {bool((a > 0).all() or (a < 0).all())}")
    o = np.argsort(t)
    ts, as_ = t[o], a[o]
    da = np.diff(as_) / np.diff(ts)
    half = ts[as_ > a.max() / 2]
    print(f"  sup|da/dt| = {np.max(np.abs(da)):.5f} = {np.max(np.abs(da))/delta**2:.4f} delta^2;"
          f"  Fatou width of {{a > a_max/2}} = {half.max()-half.min():.3f} = {(half.max()-half.min())*delta:.4f}/delta")
    for j in [1, 2]:
        print(f"  j={j}: 1/(2 sin(pi j a_max)) = {1/(2*np.sin(np.pi*j*a.max())):.4f} = {delta/(2*np.sin(np.pi*j*a.max())):.4f}/delta")
    for xx in [0.05, 0.2, 0.4, np.pi / 4, 1.0, 1.2, 1.4, 1.5]:
        j = np.argmin(np.abs(xs - xx))
        print(f"   x={xs[j]:.3f}  t={t[j]:8.3f}  a={a[j]:.6f}  (tau-id)/(chi-id)={pred[j]:.6f}  (2/3)|w|={2/3*abs(w[j]):.6f}")
    print()


if __name__ == "__main__":
    for fn in sys.argv[1:]:
        main(fn)

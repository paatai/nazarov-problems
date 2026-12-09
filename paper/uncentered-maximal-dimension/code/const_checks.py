"""Numerical sanity checks of constants in R4, R5(b), R7 (evidence only).  Output: const_checks.txt."""
import numpy as np
from scipy import integrate, special

out = []


def log(s):
    print(s, flush=True)
    out.append(s)


# ---------- R4: rho(1_[0,1]) = (p+3)/(p+1) ----------
def ms_norm(s, p, h=1e-3):
    y = np.arange(-s - 1, 2 + s + 1, h) + h / 2
    # m_s(y) = max over a in [y-s, y] of |[a, a+s] cap [0,1]| / s ; overlap is concave in a -> maximise on a grid
    a = y[:, None] - s * np.linspace(0, 1, 401)[None, :]
    ov = np.clip(np.minimum(a + s, 1) - np.maximum(a, 0), 0, None) / s
    return (ov.max(axis=1) ** p).sum() * h


for p in (1.2, 2.0, 5.0):
    ss = np.concatenate([np.linspace(0.05, 3, 60), [1.0]])
    vals = [ms_norm(s, p) for s in ss]
    j = int(np.argmax(vals))
    log(f"R4 p={p}: max_s ||m_s 1||_p^p ~ {max(vals):.4f} at s = {ss[j]:.3f};  (p+3)/(p+1) = {(p + 3) / (p + 1):.4f}")

# ---------- R5(b): ball of radius rho = sqrt((n+2)/2)/2 centred on the mid-plane has >= 1/2 of its volume in the slab ----------
worst = 1.0
for n in range(1, 201):
    rho = 0.5 * np.sqrt((n + 2) / 2)
    a = min(1.0, 1 / (2 * rho))
    # first coordinate Z of a uniform point of B^n has density c_n (1 - z^2)^{(n-1)/2}; P(|Z| <= a) = I_{a^2}(1/2, (n+1)/2)
    frac = special.betainc(0.5, (n + 1) / 2, a * a)
    worst = min(worst, frac)
log(f"R5(b): min over n = 1..200 of the slab fraction of the Chebyshev ball = {worst:.4f} (claim: >= 1/2)")


# ---------- R7: kappa_n(lambda), asymptotics, and a direct check of M_lambda f <= kappa f ----------
def kappa(n, lam, m=20001):
    v = np.linspace(lam, 1 + lam, m)
    h = 0.5 * v ** (n - 2) * (n - (n - 2) * (v - lam) ** 2)
    return max(h.max(), 0.5 * n * lam ** (n - 2))


worst_err = 0.0
for n in (3, 4, 5, 10, 20, 50):
    for lam in (1e-1 / n, 3e-2 / n, 1e-2 / n, 1e-3 / n):
        e = (kappa(n, lam) - 1 - (n - 2) * lam) / (n * n * lam * lam)
        worst_err = max(worst_err, abs(e))
log(f"R7: max over n in (3,4,5,10,20,50), lambda <= 0.1/n of |kappa - 1 - (n-2) lambda| / (n^2 lambda^2) = {worst_err:.4f}")
for n in (3, 5, 10):
    for lam in (0.0, 0.05, 0.2, 0.5, 1.0):
        log(f"   n={n} lambda={lam}: kappa_n = {kappa(n, lam):.6f}, (1+lambda)^(n-2) = {(1 + lam) ** (n - 2):.6f}, "
            f"second term n/2 lambda^(n-2) = {0.5 * n * lam ** (n - 2):.6f}")


def ball_avg_f(n, c, r):
    """average of f = min(1, |y|^{2-n}) over the ball B(c e_1, r), via spherical caps (independent of Newton's theorem)."""
    Sn2 = 2 * np.pi ** ((n - 1) / 2) / special.gamma((n - 1) / 2)    # |S^{n-2}|
    voln = np.pi ** (n / 2) / special.gamma(n / 2 + 1) * r ** n

    def cap(rho):   # (n-1)-measure of {|y| = rho} inside B(c e1, r)
        if c == 0:
            return Sn2 * rho ** (n - 1) * integrate.quad(lambda t: np.sin(t) ** (n - 2), 0, np.pi)[0] if rho <= r else 0.0
        if rho <= r - c:
            return Sn2 * rho ** (n - 1) * integrate.quad(lambda t: np.sin(t) ** (n - 2), 0, np.pi)[0]
        if rho >= r + c or rho <= c - r:
            return 0.0
        ct = (rho * rho + c * c - r * r) / (2 * rho * c)
        tm = np.arccos(np.clip(ct, -1, 1))
        return Sn2 * rho ** (n - 1) * integrate.quad(lambda t: np.sin(t) ** (n - 2), 0, tm)[0]

    f = lambda rho: min(1.0, rho ** (2 - n))
    lo, hi = max(0.0, c - r), c + r
    pts = [x for x in (1.0,) if lo < x < hi]
    val = integrate.quad(lambda rho: f(rho) * cap(rho), lo, hi, points=pts or None, limit=200)[0]
    return val / voln


for n in (3, 5):
    for lam in (0.0, 0.1, 0.5):
        best = 0.0
        for c in np.concatenate([np.linspace(0, 3, 25), [0.5, 1.0, 1.5]]):
            for r in np.geomspace(0.05, 6, 30):
                xnorm = c + lam * r      # farthest point of lambda B from the origin: worst case since f is radially decreasing
                fx = min(1.0, xnorm ** (2 - n)) if xnorm > 0 else 1.0
                best = max(best, ball_avg_f(n, c, r) / fx)
        log(f"R7 direct: n={n} lambda={lam}: sup over sampled balls of avg_B f / f(x) = {best:.5f} <= kappa_n = {kappa(n, lam):.5f}")

open("const_checks.txt", "w").write("\n".join(out) + "\n")

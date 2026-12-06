"""Check, in the ORIGINAL variables (H = L^2(0,1), A = mult by s), that
x(t)(s) = b0 s^{-1/2} (1-t/t')^{1/mu} psi( log(s/lam(t))/delta ),  lam(t) = lam0 (1 - t/t'),
satisfies s * d/dt x + x = g with
g(t)(s) = b0 s^{-1/2} (1-t/t')^{1/mu} [ (1 - s/lam) psi(w) + (mu/delta)(s/lam) psi'(w) ],  w = log(s/lam)/delta,
and check norms / Lipschitz ratios for random pairs of times (including far-apart pairs and t >= t').
"""
import numpy as np

gamma, eps = 0.25, 0.1
delta = gamma / 16
mu = delta ** 2
lam0 = np.exp(-1.0)
tp = lam0 / mu
b0 = eps / np.sqrt(delta)
print(f"delta={delta}, mu={mu}, t'={tp:.3f}, b0={b0:.4f}")

def psi(w):
    return np.where(np.abs(w) <= 1, np.cos(np.pi * w / 2) ** 2, 0.0)

def dpsi(w):
    return np.where(np.abs(w) <= 1, -(np.pi / 2) * np.sin(np.pi * w), 0.0)

def x_of(t, s):
    if t >= tp:
        return np.zeros_like(s)
    lam = lam0 * (1 - t / tp)
    w = np.log(s / lam) / delta
    return b0 * s ** -0.5 * (1 - t / tp) ** (1 / mu) * psi(w)

def g_of(t, s):
    if t >= tp:
        return np.zeros_like(s)
    lam = lam0 * (1 - t / tp)
    w = np.log(s / lam) / delta
    q = s / lam
    return b0 * s ** -0.5 * (1 - t / tp) ** (1 / mu) * ((1 - q) * psi(w) + (mu / delta) * q * dpsi(w))

def l2norm(f, s):
    # nonuniform grid in s: integrate with trapezoid
    return np.sqrt(np.trapezoid(f ** 2, s))

# s-grid: logarithmic so that the moving bump is resolved at all scales
u = np.linspace(-60, 0, 3_000_001)
s = np.exp(u)

# (1) residual of the equation at a few times, via centered finite differences in t
for t in [0.0, 0.3 * tp, 0.7 * tp, 0.95 * tp, 0.99 * tp]:
    lam = lam0 * (1 - t / tp)
    ht = 1e-6 * lam  # time step adapted to local time scale
    dxdt = (x_of(t + ht, s) - x_of(t - ht, s)) / (2 * ht) if t > 0 else (x_of(t + ht, s) - x_of(t, s)) / ht
    res = s * dxdt + x_of(t, s) - g_of(t, s)
    nx = l2norm(x_of(t, s), s)
    print(f"t/t'={t / tp:.2f}: |x|={nx:.3e}, |g|/|x|={l2norm(g_of(t, s), s) / nx:.4f}, rel residual={l2norm(res, s) / max(l2norm(g_of(t, s), s), 1e-300):.2e}")

# (2) Lipschitz ratio |g(t1)-g(t2)| / |x(t1)-x(t2)| for random pairs (incl. t2 >= t')
rng = np.random.default_rng(0)
worst = 0
for k in range(400):
    # sample in intrinsic time tau so that pairs near t' are well represented
    tau1 = rng.uniform(0, 12)
    tau2 = tau1 + 10 ** rng.uniform(-4, 1.2) if k % 5 else np.inf
    t1 = tp * (1 - np.exp(-mu * tau1))
    t2 = tp * (1 - np.exp(-mu * tau2)) if np.isfinite(tau2) else tp * 1.5
    dx = x_of(t1, s) - x_of(t2, s)
    dg = g_of(t1, s) - g_of(t2, s)
    r = l2norm(dg, s) / l2norm(dx, s)
    worst = max(worst, r)
print(f"max sampled Lipschitz ratio = {worst:.5f}  (gamma = {gamma})")
print("sup_t |x(t)| =", l2norm(x_of(0.0, s), s), " <= eps =", eps)

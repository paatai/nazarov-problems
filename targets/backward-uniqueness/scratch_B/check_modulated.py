"""Numerical checks for Proposition 5.5 (modulated wave, Hoelder coupling).

Log coordinates u = log s.  X(l)(u) = alpha(l) psi((u-l)/delta(l)), psi = cos^4(pi w/2),
delta(l) = delta0 exp(kappa (l+1)), mu = delta^2, alpha'/alpha = 1/mu, dt/dl = -e^l/mu.
g = e^u d_t X + X = alpha delta [p psi + e^{delta w}(1+kappa delta w) psi'],  p = (1-e^{delta w})/delta.
P(t) = <., x(t)> g(t)/|x(t)|^2  (rank one).  alpha cancels in everything checked here.
All functions are evaluated in coordinates relative to the bump centre (v = u - l), to avoid
floating-point collapse for very negative l.
"""
import numpy as np

kappa = 1.0 / 3.0
delta0 = 1.0 / 16.0
nu = 1.0 - 2.0 * kappa


def psi(w):
    return np.where(np.abs(w) <= 1, np.cos(np.pi * w / 2) ** 4, 0.0)


def dpsi(w):
    return np.where(np.abs(w) <= 1, -2 * np.pi * np.cos(np.pi * w / 2) ** 3 * np.sin(np.pi * w / 2), 0.0)


def log_delta(l):
    return np.log(delta0) + kappa * (l + 1)


def delta(l):
    return np.exp(log_delta(l))


def log_tprime_minus_t(l):
    return -2 * np.log(delta0) - 2 * kappa + nu * l - np.log(nu)


def x_rel(d, v):
    """x/alpha as a function of v = u - l (bump of log-width d)."""
    return psi(v / d)


def g_rel(d, v):
    w = v / d
    p = -np.expm1(v) / d
    return d * (p * psi(w) + np.exp(v) * (1 + kappa * v) * dpsi(w))


# 1. equation check: e^u d_t X + X = g, with d_t = -mu e^{-l} d_l and alpha'/alpha = 1/mu
def eq_residual(l):
    d = delta(l)
    mu = d * d
    h = 1e-4 * d
    v = np.linspace(-1.2 * d, 1.2 * d, 20001)  # v = u - l, u fixed while l varies
    # d_l psi((u-l)/delta(l)) at fixed u: u - (l+h) = v - h
    dl_x = (psi((v - h) / delta(l + h)) - psi((v + h) / delta(l - h))) / (2 * h)
    lhs = -mu * np.exp(v) * (x_rel(d, v) / mu + dl_x) + x_rel(d, v)
    rhs = g_rel(d, v)
    return np.sqrt(np.sum((lhs - rhs) ** 2) / np.sum(rhs ** 2))


print("equation relative residual (finite differences in l):")
for l in [-1.0, -3.0, -8.0, -15.0, -40.0]:
    print(f"  l={l:6.1f}  delta={delta(l):.3e}  rel.res={eq_residual(l):.2e}")


# 2. ratio |g|/|x| <= 2.8 delta
def ratio(l):
    d = delta(l)
    v = d * np.linspace(-1.0, 1.0, 40001)
    return np.sqrt(np.sum(g_rel(d, v) ** 2) / np.sum(x_rel(d, v) ** 2))


print("ratio |g|/|x| / delta(l):")
for l in [-1.0, -2.0, -5.0, -10.0, -20.0, -60.0]:
    print(f"  l={l:6.1f}  ratio/delta={ratio(l) / delta(l):.4f}")


# 3. Hoelder quotient of P along pairs l1 > l2 (t1 < t2); Delta = l1 - l2 > 0
def opnorm_diff(l1, Delta):
    d1, d2 = delta(l1), delta(l1 - Delta)
    if Delta > d1 + d2:  # disjoint supports: Gram matrices are diagonal
        gx = np.eye(2)
        gk = np.diag([ratio(l1) ** 2, ratio(l1 - Delta) ** 2])
    else:
        # coordinates v = u - l1; second bump centred at -Delta
        lo, hi = -Delta - d2, d1
        v = np.linspace(lo, hi, 60001)
        x1, x2 = x_rel(d1, v), x_rel(d2, v + Delta)
        g1, g2 = g_rel(d1, v), g_rel(d2, v + Delta)
        n1, n2 = np.sqrt(np.sum(x1 * x1)), np.sqrt(np.sum(x2 * x2))
        xh = [x1 / n1, x2 / n2]
        kk = [g1 / n1, g2 / n2]
        gx = np.array([[np.sum(xh[i] * xh[j]) for j in range(2)] for i in range(2)])
        gk = np.array([[np.sum(kk[i] * kk[j]) for j in range(2)] for i in range(2)])
    M = np.diag([1.0, -1.0])
    ev = np.linalg.eigvals(M @ gk @ M @ gx)
    return np.sqrt(max(ev.real.max(), 0.0))


def dt_pair(l1, Delta):
    # (t'-t(l1)) - (t'-t(l1-Delta)) = (t'-t(l1)) (1 - e^{-nu Delta})
    return np.exp(log_tprime_minus_t(l1)) * (-np.expm1(-nu * Delta))


beta_crit = kappa / (1 - kappa)
print(f"Hoelder quotients |P(t)-P(s)|/|t-s|^beta, beta_crit = kappa/(1-kappa) = {beta_crit:.3f}")
fracs = [0.01, 0.05, 0.2, 0.5, 1.0, 2.0, 5.0, 20.0, 1e2, 1e3, 1e4, 1e5, 1e7]
for beta in [beta_crit, 0.6]:
    print(f"  beta = {beta:.3f}")
    for l1 in [-2.0, -6.0, -10.0, -14.0, -18.0, -30.0, -45.0]:
        d1 = delta(l1)
        qs = []
        for frac in fracs:
            Delta = frac * d1
            if l1 - Delta < -600:  # delta(l) would underflow; the s >= t' term below covers this regime
                continue
            qs.append(opnorm_diff(l1, Delta) / dt_pair(l1, Delta) ** beta)
        qs.append(ratio(l1) / np.exp(log_tprime_minus_t(l1)) ** beta)  # s >= t'
        print(f"    l1={l1:6.1f}: max quotient {max(qs):.3e}  (argmax frac index {int(np.argmax(qs))})")

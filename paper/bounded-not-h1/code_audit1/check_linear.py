# Curated by Paata Ivanisvili
# Paper audit 1 of paper/bounded-not-h1.  Lemma 2.1, (2.1)-(2.3), Lemma 3.1(ii), Lemma 3.2.
# All quantities are closed forms for finite sums f(t) = sum c_i exp(-mu_i t), mu_i > 0, 1/2 < s < 1:
#   [f]_s^2                        = 2 sum c_i c_j/(mu_i+mu_j) * G(-2s) (S^{2s} - mu_i^{2s} - mu_j^{2s}),  S = mu_i+mu_j
#   int |f-f(0)|^2 t^{-2s} dt      = sum c_i c_j G(1-2s) (S^{2s-1} - mu_i^{2s-1} - mu_j^{2s-1})
# (G = Gamma).  S maps such sums to such sums.
import numpy as np
from scipy.special import gamma
from scipy.integrate import quad

rng = np.random.default_rng(1)


def Hs(s):
    return (1 - s) / (s - 0.5) ** 2


def cs(s):
    return np.sqrt(1 + Hs(s) / s)


def gram(mu, s):
    S = mu[:, None] + mu[None, :]
    P = lambda q: S ** q - mu[:, None] ** q - mu[None, :] ** q
    L2 = 1 / S
    semi = 2 / S * gamma(-2 * s) * P(2 * s)
    hardy = gamma(1 - 2 * s) * P(2 * s - 1)
    return L2, semi, hardy


def norms(c, mu, s):
    L2, semi, hardy = gram(mu, s)
    q = lambda M: float(c @ M @ c)
    return q(L2), q(semi), q(hardy)          # squares


def apply_S(c, mu, a):
    # solves a v' = -v + f; v(0) = f(0) if a > 0, decaying solution if a < 0
    if a > 0:
        d = c / (1 - a * mu)
        return np.append(d, np.sum(c - d)), np.append(mu, 1 / a)
    return c / (1 - a * mu), mu.copy()


# --- closed forms against quadrature
s = 0.7
c = np.array([1.0, -0.6, 0.3])
mu = np.array([1.0, 2.5, 7.0])
f = lambda t: np.sum(c * np.exp(-mu * t))
hq = quad(lambda t: (f(t) - f(0)) ** 2 * t ** (-2 * s), 0, 1, limit=400)[0] + \
     quad(lambda t: (f(t) - f(0)) ** 2 * t ** (-2 * s), 1, np.inf, limit=400)[0]


def dh2(h):
    e = c * (1 - np.exp(-mu * h))
    return float(e @ (1 / (mu[:, None] + mu[None, :])) @ e)


sq = 2 * (quad(lambda h: dh2(h) * h ** (-1 - 2 * s), 0, 1, limit=400)[0]
          + quad(lambda h: dh2(h) * h ** (-1 - 2 * s), 1, np.inf, limit=400)[0])
_, B, H = norms(c, mu, s)
print("closed forms / quadrature: seminorm^2 %.8f %.8f, Hardy %.8f %.8f" % (B, sq, H, hq))

# --- the integral in the proof of Lemma 2.1 against p^2/(1-s)
print("  s     2 int (1-th^p)^2 (1-th)^(-1-2s)   p^2/(1-s)   c_s")
for s in (0.55, 0.6, 0.7, 0.8, 0.9, 0.97, 0.995):
    p = s - 0.5
    # 1 - th = u = w^k, k = 1/(2-2s), and 1 - (1-u)^p = p u rho(u): the integral is p^2/(1-s) int_0^1 rho(w^k)^2 dw
    k = 1 / (2 - 2 * s)

    def rho(w):
        u = w ** k
        return 1.0 if u < 1e-14 else (1 / p if u >= 1 else -np.expm1(p * np.log1p(-u)) / (p * u))

    v = p * p / (1 - s) * quad(lambda w: rho(w) ** 2, 0, 1, limit=400)[0]
    print("%.3f   %12.6f   %12.6f   %9.4f" % (s, v, p * p / (1 - s), cs(s)))

# --- random tests
worst_hardy = 0
worst_pos = 0
worst_neg = 0
worst_neg_cs = 0
worst_l2 = 0
worst_h1 = 0
worst_f0 = 0
worst_sup = 0
for trial in range(6000):
    s = rng.uniform(0.52, 0.99)
    n = rng.integers(1, 6)
    mu = np.exp(rng.uniform(-4, 4, n))
    c = rng.standard_normal(n)
    l2, se, ha = norms(c, mu, s)
    if se < 1e-10 * np.sum(c ** 2):
        continue
    worst_hardy = max(worst_hardy, ha / (Hs(s) * se))
    fb2 = se + ha / s                                # |f|_s^2
    f0 = abs(np.sum(c))
    for ell in (0.1, 1.0, 10.0):
        worst_f0 = max(worst_f0, f0 / (ell ** -0.5 * np.sqrt(l2) + ell ** (s - 0.5) * np.sqrt(fb2)))
    tt = np.concatenate([[0], np.exp(np.linspace(-8, 6, 200))])
    sup = np.max(np.abs((c[:, None] * np.exp(-mu[:, None] * tt)).sum(0)))
    worst_sup = max(worst_sup, sup / (np.sqrt(l2) + cs(s) * np.sqrt(se)))
    for sign in (1, -1):
        a = sign * np.exp(rng.uniform(-4, 4))
        if np.min(np.abs(1 - a * mu)) < 1e-2:
            continue
        d, nu = apply_S(c, mu, a)
        L2, SE, HA = norms(d, nu, s)
        FB2 = SE + HA / s
        r = np.sqrt(FB2 / fb2)
        if sign > 0:
            worst_pos = max(worst_pos, r)
        else:
            worst_neg = max(worst_neg, r)
            worst_neg_cs = max(worst_neg_cs, r / cs(s))
        worst_l2 = max(worst_l2, np.sqrt(L2) / (np.sqrt(l2) + np.sqrt(abs(a) / 2) * f0))
        h1f = (c * mu) @ (1 / (mu[:, None] + mu[None, :])) @ (c * mu)
        h1v = (d * nu) @ (1 / (nu[:, None] + nu[None, :])) @ (d * nu)
        worst_h1 = max(worst_h1, np.sqrt(h1v / h1f))
print("max Hardy ratio int/(H_s [f]^2)          %.4f (<= 1)" % worst_hardy)
print("max |f(0)| / right side of (2.2)          %.4f (<= 1)" % worst_f0)
print("max sup|f| / (||f|| + c_s [f]_s)          %.4f (<= 1)" % worst_sup)
print("max |Sf|_s/|f|_s, a > 0                   %.6f (<= 1)" % worst_pos)
print("max |Sf|_s/|f|_s, a < 0                   %.6f; divided by c_s: %.4f (<= 1)" % (worst_neg, worst_neg_cs))
print("max ||Sf||/(||f|| + (|a|/2)^(1/2)|f(0)|)  %.4f (<= 1)" % worst_l2)
print("max ||(Sf)'||/||f'||                      %.6f (<= 1)" % worst_h1)

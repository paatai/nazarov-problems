"""N6: (a) Lemma 5.1 checks on random (theta0, theta1, tau): C^1, convexity, ratio Phi(t) t^{-theta1} non-increasing,
min(t^th0, tau^2 t^th1) <= Phi_tau <= (th1/th0) min(...). (b) Lemma 3.1 (localized Poincare-Wirtinger) on random data:
g = random smooth function supported in [ups-1, ups+1], Gamma random with gaps <= (1-eps)/(2t) near the support,
Phi random in a convex family (incl. Phi_tau with sharp transitions); check
Phi(t^2) int|g|^2 <= int Phi(xi^2)|ghat|^2 + C_eps t Phi'(t^2) sum |g(gamma)|^2.
"""
import numpy as np

rng = np.random.default_rng(1)


def phi_tau(t, th0, th1, tau):
    ts = tau ** (-2.0 / (th1 - th0))
    s = t / ts
    out = np.where(s <= 1, s ** th1, th1 / th0 * s ** th0 - th1 / th0 + 1)
    return ts ** th0 * out


def dphi_tau(t, th0, th1, tau):
    ts = tau ** (-2.0 / (th1 - th0))
    s = t / ts
    d = np.where(s <= 1, th1 * s ** (th1 - 1), th1 * s ** (th0 - 1))
    return ts ** (th0 - 1) * d


def log_phi_tau(logt, th0, th1, logtau):
    logts = -2.0 * logtau / (th1 - th0)
    s = np.exp(np.clip(logt - logts, -700, 700))
    psi = np.where(s <= 1, s ** th1, th1 / th0 * s ** th0 - th1 / th0 + 1)
    return th0 * logts + np.log(psi)


def log_dphi_tau(logt, th0, th1, logtau):
    logts = -2.0 * logtau / (th1 - th0)
    ls = logt - logts
    d = np.where(ls <= 0, np.log(th1) + (th1 - 1) * ls, np.log(th1) + (th0 - 1) * ls)
    return (th0 - 1) * logts + d


worst = dict(lower=np.inf, upper=-np.inf, convex=np.inf, ratio=-np.inf, c1=0.0)
for _ in range(2000):
    th0 = 1 + 4 * rng.random()
    th1 = th0 + 0.01 + 6 * rng.random()
    logtau = np.log(10) * rng.uniform(-8, 3)
    logts = -2.0 * logtau / (th1 - th0)
    logt = logts + np.log(10) * np.linspace(-6, 6, 4001)
    lf = log_phi_tau(logt, th0, th1, logtau)
    lm = np.minimum(th0 * logt, 2 * logtau + th1 * logt)
    worst["lower"] = min(worst["lower"], np.exp((lf - lm).min()))
    worst["upper"] = max(worst["upper"], np.exp((lf - lm).max()) / (th1 / th0))
    ld = log_dphi_tau(logt, th0, th1, logtau)
    worst["convex"] = min(worst["convex"], np.diff(ld).min())
    r = lf - th1 * logt
    worst["ratio"] = max(worst["ratio"], np.diff(r).max())
    e = 1e-7
    worst["c1"] = max(worst["c1"], abs(np.exp(log_dphi_tau(logts + np.log(1 - e), th0, th1, logtau)
                                              - log_dphi_tau(logts + np.log(1 + e), th0, th1, logtau)) - 1))
print("Lemma 5.1: min Phi/min-weight =", f"{worst['lower']:.6f}", "(>=1 expected);",
      "max Phi/((th1/th0) min-weight) =", f"{worst['upper']:.6f}", "(<=1 expected);",
      "min relative increment of Phi' =", f"{worst['convex']:.2e}", "(>=0 expected);",
      "max increment of log(Phi t^-th1) =", f"{worst['ratio']:.2e}", "(<=0 expected);",
      "derivative jump at t* =", f"{worst['c1']:.1e}")

# (b) Lemma 3.1
dx = 2e-4
x = np.arange(-1.0, 1.0, dx)
n = 2 ** 16
worst_b = np.inf
for trial in range(300):
    t = 10 ** rng.uniform(0, 1.3)
    eps = rng.uniform(0.05, 0.9)
    L = (1 - eps) / (2 * t)
    # random Gamma: start below -1, gaps in (0.2L, L]
    pts = [-1.0 - L * rng.random()]
    while pts[-1] < 1.0 + L:
        pts.append(pts[-1] + L * rng.uniform(0.2, 1.0))
    pts = np.array(pts)
    # random g: smooth bump times random trig polynomial with frequencies up to ~3t
    bump = np.exp(-1.0 / np.clip(1 - x ** 2, 1e-300, None)) * (np.abs(x) < 1)
    K = 12
    freqs = rng.uniform(0, 3 * t, K)
    coef = rng.normal(size=K) + 1j * rng.normal(size=K)
    g = bump * (coef[None, :] * np.exp(2j * np.pi * np.outer(x, freqs))).sum(1)
    gp = np.zeros(n, complex)
    gp[: x.size] = g
    G = np.fft.fft(gp) * dx  # |ghat| on frequency grid (phase irrelevant)
    xi = np.fft.fftfreq(n, d=dx)
    l2 = (np.abs(g) ** 2).sum() * dx
    samples = np.interp(pts, x, g.real, left=0, right=0) + 1j * np.interp(pts, x, g.imag, left=0, right=0)
    S = (np.abs(samples) ** 2).sum()
    th0 = 1 + 2 * rng.random()
    th1 = th0 + 0.5 + 4 * rng.random()
    tau = 10 ** rng.uniform(-6, 1)
    which = rng.integers(3)
    if which == 0:
        Phi = lambda s: phi_tau(s, th0, th1, tau)
        dPhi = lambda s: dphi_tau(s, th0, th1, tau)
    elif which == 1:
        th = 1 + 4 * rng.random()
        Phi = lambda s: s ** th
        dPhi = lambda s: th * s ** (th - 1)
    else:
        T = t * t * 10 ** rng.uniform(-1, 1)
        th = 1 + 4 * rng.random()
        Phi = lambda s: np.where(s <= T, s ** th, T ** th + th * T ** (th - 1) * (s - T))
        dPhi = lambda s: np.where(s <= T, th * s ** (th - 1), th * T ** (th - 1))
    lhs = Phi(t * t) * l2
    Ceps = (1 + 1 / eps) * (1 - eps)
    rhs = (Phi(xi ** 2) * np.abs(G) ** 2).sum() * (xi[1] - xi[0]) + Ceps * t * dPhi(t * t) * S
    worst_b = min(worst_b, rhs / lhs)
print("Lemma 3.1: min over 300 random trials of RHS/LHS =", f"{worst_b:.4f}", "(>=1 expected)")

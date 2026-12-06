"""Numerical sanity checks for constructor_A (evidence only, never proof).

Parameters: gamma0 = min(gamma,1), k = gamma0/8, q = 1-k, L = 2 pi^2/gamma0,
phi(ell) = (pi/4)(1 - cos(pi ell / L)), epochs n = 0,1,2,..., A = diag(q^n).
Curve in log-radius parameter Theta: y(Theta) = eps e^{-Theta} E(Theta).
"""
import numpy as np

rng = np.random.default_rng(12345)


def params(gamma):
    g0 = min(gamma, 1.0)
    k = g0 / 8
    L = 2 * np.pi**2 / g0
    return g0, k, 1 - k, L


def profile(ell, k, L):
    q = 1 - k
    phi = np.pi / 4 * (1 - np.cos(np.pi * ell / L))
    eta = np.pi**2 / (4 * L) * np.sin(np.pi * ell / L)
    etad = np.pi**3 / (4 * L**2) * np.cos(np.pi * ell / L)
    s, c = np.sin(phi), np.cos(phi)
    sig = s * c
    a = 1 - k * s**2
    G1 = -s * (k * sig + eta) / a
    G2 = c * (k * sig + q * eta) / a
    Gd1 = -(eta * c * (k * sig + eta) + s * (k * eta * np.cos(2 * phi) + etad)) / a \
        - 2 * k * sig * eta / a**2 * s * (k * sig + eta)
    Gd2 = (-eta * s * (k * sig + q * eta) + c * (k * eta * np.cos(2 * phi) + q * etad)) / a \
        + 2 * k * sig * eta / a**2 * c * (k * sig + q * eta)
    return phi, eta, etad, a, np.array([G1, G2]), np.array([Gd1, Gd2])


def lemma_bound(k, L):
    omega = np.pi**2 / (4 * L)
    omega2 = np.pi**3 / (4 * L**2)
    beta = (k / 2 + omega) / (1 - k)
    return beta + np.sqrt(2) * (omega * beta + k * omega + omega2) / (1 - k)


print("=== Profile constant Lambda = sup ||Gamma - dGamma|| vs. written bound ===")
for gamma in [1.0, 0.5, 0.25, 0.1, 0.01]:
    g0, k, q, L = params(gamma)
    ell = np.linspace(0, L, 200001)
    phi, eta, etad, a, G, Gd = profile(ell, k, L)
    lam = np.max(np.linalg.norm(G - Gd, axis=0))
    supG = np.max(np.linalg.norm(G, axis=0))
    print(f"gamma0={g0:6.3f}: sup||Gamma-dGamma||/gamma0={lam/g0:.4f}, "
          f"sup||Gamma||/gamma0={supG/g0:.4f}, written bound/gamma0={lemma_bound(k, L)/g0:.4f}, "
          f"e^-L={np.exp(-L):.3e}, q={q:.4f}, t'={L*(1-k/2)/k:.2f}")


# ---------- full curve in a truncated l^2 (coordinates 0..N-1) --------------
def curve_point(Theta, k, L, N, eps=1.0):
    """Return y(Theta), G(Theta) as vectors in R^N, and t(Theta)."""
    q = 1 - k
    n = int(np.floor(Theta / L))
    ell = Theta - n * L
    phi, eta, etad, a, G, Gd = profile(np.array([ell]), k, L)
    y = np.zeros(N)
    g = np.zeros(N)
    y[n] = eps * np.exp(-Theta) * np.cos(phi[0])
    y[n + 1] = eps * np.exp(-Theta) * np.sin(phi[0])
    g[n] = eps * np.exp(-Theta) * G[0, 0]
    g[n + 1] = eps * np.exp(-Theta) * G[1, 0]
    return y, g


def t_of_Theta(Theta, k, L):
    q = 1 - k
    T = L * (1 - k / 2)
    n = int(np.floor(Theta / L))
    ell = Theta - n * L
    # int_0^ell a(phi) = ell - k int_0^ell sin^2 phi  (numerical quadrature)
    xs = np.linspace(0, ell, 4001)
    phi = np.pi / 4 * (1 - np.cos(np.pi * xs / L))
    part = np.trapezoid(1 - k * np.sin(phi)**2, xs) if ell > 0 else 0.0
    return T * (1 - q**n) / k + q**n * part


print("\n=== Check g = (Ax)' + x by finite differences in real time t ===")
for gamma in [1.0, 0.25]:
    g0, k, q, L = params(gamma)
    N = 8
    alphas = q ** np.arange(N)
    worst = 0
    for Theta in rng.uniform(0, 2.9 * L, 20):
        h = 1e-6
        y1, _ = curve_point(Theta - h, k, L, N)
        y2, _ = curve_point(Theta + h, k, L, N)
        y0, g0v = curve_point(Theta, k, L, N)
        dt = t_of_Theta(Theta + h, k, L) - t_of_Theta(Theta - h, k, L)
        Axdot = alphas * (y2 - y1) / dt
        gfd = Axdot + y0
        worst = max(worst, np.linalg.norm(gfd - g0v) / np.linalg.norm(y0))
    print(f"gamma0={g0}: max relative discrepancy |g_fd - g_formula|/|x| = {worst:.2e}")

print("\n=== Global Lipschitz ratio ||G1-G2||/||y1-y2|| over sampled pairs ===")
for gamma in [1.0, 0.5, 0.25]:
    g0, k, q, L = params(gamma)
    N = 8
    best = 0
    cases = {"same epoch": 0, "adjacent epochs": 0, "far epochs": 0, "with zero": 0}
    for _ in range(40000):
        T1 = rng.uniform(0, 2 * L)
        typ = rng.integers(0, 3)
        if typ == 0:
            T2 = T1 + rng.uniform(0, 1) * rng.choice([1e-3, 1e-1, 1, L / 2])
            key = "same epoch" if int(T2 // L) == int(T1 // L) else "adjacent epochs"
        elif typ == 1:
            T2 = (np.floor(T1 / L) + 1) * L + rng.uniform(0, L)
            key = "adjacent epochs"
        else:
            T2 = (np.floor(T1 / L) + 2) * L + rng.uniform(0, 3 * L)
            if T2 > 6.5 * L:
                T2 = 6.5 * L
            key = "far epochs"
        y1, G1 = curve_point(T1, k, L, N)
        y2, G2 = curve_point(T2, k, L, N)
        d = np.linalg.norm(y1 - y2)
        if d == 0:
            continue
        r = np.linalg.norm(G1 - G2) / d
        cases[key] = max(cases[key], r)
        best = max(best, r)
    for T1 in np.linspace(0, 2 * L, 5001):
        y1, G1 = curve_point(T1, k, L, N)
        cases["with zero"] = max(cases["with zero"], np.linalg.norm(G1) / np.linalg.norm(y1))
    print(f"gamma0={g0}: max ratio / gamma0 by case: " +
          ", ".join(f"{kk}={vv/g0:.4f}" for kk, vv in cases.items()))

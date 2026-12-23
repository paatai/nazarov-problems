r"""Test of (ev9): for a state F with rho >= 1 and bounded m_2, the production
P_N = (1/rho) * (1/2) \iint F F_* g I[Theta_N] dv dv_*  against  L_N = int |v| Lambda_N(|v|^2) F dv.
(ev9) claims P_N >= c_* L_N - C/N with absolute c_*, C (for m_2 <= C). Monte Carlo over (v,v_*), exact mean over sigma.
F = mixtures of Maxwellians, some with a small fast component (heavy tails). For each N the smallest C with P_N >= L_N/24 - C/N is printed (1/24 = c_* of the proof).
For Maxwellians P_N = 0 exactly, and L_N = O(1/N). Evidence only."""
import numpy as np
rng = np.random.default_rng(3)
n = 400000


def sample(comps):
    w = np.array([c[0] for c in comps], float)
    k = rng.choice(len(comps), n, p=w / w.sum())
    u = np.array([[c[1], 0, 0] for c in comps])[k]
    T = np.array([c[2] for c in comps])[k]
    return u + np.sqrt(T)[:, None] * rng.normal(size=(n, 3)), w.sum()


def prod(v, vs, N):
    z, zs = (v * v).sum(1), (vs * vs).sum(1)
    S, d = z + zs, v - vs
    g = np.linalg.norm(d, axis=1)
    a = np.maximum(g * np.linalg.norm(v + vs, axis=1) / 2, 1e-12)
    F = lambda t: N * t - N * N * np.log(N + t)
    E = (F(S / 2 + a) - F(np.maximum(S / 2 - a, 0))) / a
    I = E - N * z / (N + z) - N * zs / (N + zs)
    return g * I


cases = {
    "Maxwellian (rho=2,T=1)": [(2, 0.5, 1.0)],
    "shock-like: M- + M+ mixture": [(1, 0.8, 0.2), (1, 0.3, 0.25)],
    "cold dense + 1% fast (T=80)": [(20, 0.05, 0.01), (0.2, 0.0, 80.0)],
    "beam: 1e-3 at speed 40": [(1, 0.5, 0.2), (1e-3, 40.0, 1.0)],
    "very heavy: 1e-5 at T=1e5": [(1, 0.5, 0.2), (1e-5, 0.0, 1e5)],
}
for name, comps in cases.items():
    v, rho = sample(comps)
    vs, _ = sample(comps)
    m2 = rho * (v * v).sum(1).mean()
    out = []
    for N in (30, 100, 1e3, 1e4, 1e5):
        P = 0.5 * rho * prod(v, vs, N).mean()
        z = (v * v).sum(1)
        L = rho * (np.sqrt(z) * N * z * z / (N + z) ** 2).mean()
        out.append(f"N={N:.0e}: P/L={P/L:.3f}, C>={N*max(L/24-P,0):.2f}")
    print(f"{name}: m2={m2:.2f}; " + ", ".join(out), flush=True)
